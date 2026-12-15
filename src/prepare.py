"""Bảng phân tích theo kỳ; giữ độ phủ, phép tính và nguồn."""
import calendar
import hashlib
import json
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from config import ROOT

DATA = ROOT/'data/processed'
START, END = '2021-01-01', '2025-12-31'
FLOW_KEYS = ['network','metric','unit','method','source_id','source_metric']


def safe_share(numerator, denominator):
    return 100*numerator/denominator if pd.notna(numerator) and pd.notna(denominator) and denominator>0 else np.nan


def unique_project_counts(frame):
    """Không đếm một ID thành nhiều dự án do triển khai đa mạng; giữ từng nguồn riêng."""
    if not {'source_id','project_id'} <= set(frame.columns) or frame.project_id.isna().any():
        raise ValueError('Need source project IDs; aggregate reports/tokens cannot stand in for project rows')
    return frame.drop_duplicates(['source_id','project_id']).groupby('source_id').size()


def summarize_flow(frame, frequency):
    data=frame.copy()
    data['date']=pd.to_datetime(data.date,utc=True)
    if data.duplicated(['date']+FLOW_KEYS).any():
        raise ValueError('Duplicate daily flow observations')
    data['period']=data.date.dt.tz_localize(None).dt.to_period(frequency)
    rows=[]
    for key,part in data.groupby(FLOW_KEYS+['period'],sort=True,dropna=False):
        period=key[-1]
        observed=int(part.loc[part.value.notna(),'date'].nunique())
        expected=(period.end_time.normalize()-period.start_time.normalize()).days+1
        subtotal=part.value.sum(min_count=1)
        complete=observed==expected
        rows.append(dict(zip(FLOW_KEYS,key[:-1])) | dict(
            period_start=period.start_time.date().isoformat(),period_end=period.end_time.date().isoformat(),
            year=period.year,observed_days=observed,expected_days=expected,coverage=observed/expected,
            is_complete=complete,observed_total=subtotal,value=subtotal if complete else np.nan,
            aggregation='sum of daily values; published period total only with full coverage',
            missing_reason='' if complete else 'No values in period' if observed==0 else 'Incomplete daily coverage'))
    return pd.DataFrame(rows)


def add_growth(frame, group_columns, value_column='value', valid_column='is_complete'):
    out=frame.sort_values(group_columns+['year']).copy()
    groups=out.groupby(group_columns,dropna=False)
    previous=groups[value_column].shift(1)
    previous_year=groups.year.shift(1)
    previous_valid=groups[valid_column].shift(1).fillna(False).astype(bool)
    eligible=out[valid_column].astype(bool)&previous_valid&(out.year-previous_year==1)&(previous>0)&out[value_column].notna()
    out['growth_yoy_pct']=np.where(eligible,(out[value_column]/previous-1)*100,np.nan)
    out['growth_reason']=np.where(eligible,'Adjacent comparable complete periods; positive baseline',
        'Unavailable: first/nonadjacent/incomplete period or nonpositive baseline')
    return out


def snapshots(frame, frequency, value_column, group_columns):
    data=frame.copy()
    data['date']=pd.to_datetime(data.date,utc=True)
    periods=pd.period_range(START,END,freq=frequency)
    rows=[]
    for key,part in data.groupby(group_columns,dropna=False,sort=True):
        key=key if isinstance(key,tuple) else (key,)
        if part.date.duplicated().any(): raise ValueError('Duplicate snapshot dates')
        daily=part.set_index('date')
        for period in periods:
            date=pd.Timestamp(period.end_time.date(),tz='UTC')
            value=daily.loc[date,value_column] if date in daily.index else np.nan
            observed_at=daily.loc[date,'observed_at'] if date in daily.index and 'observed_at' in daily and pd.notna(value) else date.isoformat() if pd.notna(value) else ''
            rows.append(dict(zip(group_columns,key)) | dict(
                period_start=period.start_time.date().isoformat(),period_end=date.date().isoformat(),year=period.year,
                snapshot_date=date.date().isoformat(),observed_at=observed_at,value=value,
                is_complete=bool(pd.notna(value)),unit='USD',aggregation='Exact source-labelled last calendar day snapshot, not sum',
                missing_reason='' if pd.notna(value) else 'No observation on last calendar day; no nearest-day substitute'))
    return pd.DataFrame(rows)


def add_tvl_shares(frame):
    out=frame.copy();out['group_total_usd']=np.nan;out['share_selected_pct']=np.nan
    required={'Ethereum','BNB Smart Chain','Solana','Polygon PoS'}
    for period,part in out.groupby('period_end'):
        if len(part)==4 and set(part.network)==required and part.value.notna().all():
            total=part.value.sum()
            if total>0:
                out.loc[part.index,'group_total_usd']=total
                out.loc[part.index,'share_selected_pct']=[safe_share(x,total) for x in part.value]
    return out


def project_summary(frame, registry):
    out=frame.copy()
    out['source_ids']=out.source_id
    out['aggregation']='As reported; no longitudinal constant-panel assumption'
    out['denominator_method']=np.where(out.denominator.notna(),'reported','unknown / not applicable')
    approval=out[(out.year==2022)&out.metric.isin(['P02_manual','P02_machine'])]
    if len(approval)==2 and approval.source_id.nunique()==1 and approval.value.notna().all():
        total=approval.value.sum()
        addition=approval.iloc[0].copy()
        addition['metric']='P02_total_ytd';addition['value']=total
        addition['aggregation']='Derived: manual approvals + machine acceptances in same 2022 report'
        addition['qualifier']='YTD, report published 2022-12-21; not a full calendar-year total'
        out=pd.concat([out,pd.DataFrame([addition])],ignore_index=True)
        mask=(out.year==2022)&(out.metric=='P04_approved')
        out.loc[mask,'denominator']=total
        out.loc[mask,'denominator_method']='Derived manual + machine approvals, same report'
    for year,prefix in [(2021,'dappradar_2021_'),(2025,'dappradar_reports_')]:
        source=registry[registry.source_id.str.startswith(prefix)].iloc[-1]
        missing={c:'' for c in out.columns}
        missing.update(year=year,period_start=f'{year}-01-01',period_end=f'{year}-12-31',metric='P02',value=np.nan,
            unit='dapps',category_original='all',category_normalized='all',denominator=np.nan,
            scope='DappRadar search scope, not global universe',source_id=source.source_id,source_ids=source.source_id,
            status='missing',missing_reason='No comparable approved-dapp annual count identified in collected evidence',
            qualifier='Missing; not zero',aggregation='No imputation',denominator_method='not applicable')
        out=pd.concat([out,pd.DataFrame([missing])],ignore_index=True)
    return out.sort_values(['year','metric','category_original']).reset_index(drop=True)


def main():
    names=['network-daily','tvl-daily','project-observations','adoption-evidence','smart-contract-cases','source-registry']
    input_hash={n:hashlib.sha256((DATA/f'{n}.csv').read_bytes()).hexdigest() for n in names}
    network=pd.read_csv(DATA/'network-daily.csv')
    tvl=pd.read_csv(DATA/'tvl-daily.csv')
    project=pd.read_csv(DATA/'project-observations.csv')
    adoption=pd.read_csv(DATA/'adoption-evidence.csv')
    registry=pd.read_csv(DATA/'source-registry.csv',keep_default_na=False)
    flows=network[network.metric.isin(['N01','N02'])]
    monthly=summarize_flow(flows,'M')
    yearly=add_growth(summarize_flow(flows,'Y'),FLOW_KEYS)
    tvl_groups=['network','source_id','tvl_config']
    tvl_monthly=add_tvl_shares(snapshots(tvl,'M','tvl_usd',tvl_groups))
    tvl_yearly=add_tvl_shares(add_growth(snapshots(tvl,'Y','tvl_usd',tvl_groups),tvl_groups))
    marketcap=network[network.metric=='CapMrktCurUSD']
    cap_yearly=add_growth(snapshots(marketcap,'Y','value',['network','metric','source_id','method']),['network','metric','source_id','method'])
    adoption['source_ids']=adoption.source_id
    adoption['aggregation']='As published per survey/state; no pooled industry percentage'
    tables={'network-monthly':monthly,'network-yearly':yearly,'tvl-monthly':tvl_monthly,
        'tvl-year-end':tvl_yearly,'marketcap-year-end':cap_yearly,
        'project-summary':project_summary(project,registry),'adoption-summary':adoption}
    for name,frame in tables.items():
        for col in ['source_id']:
            if col in frame and not set(frame[col].dropna())<=set(registry.source_id):
                raise ValueError(f'Unknown source in {name}')
        frame.to_csv(DATA/f'{name}.csv',index=False)
    assert all(hashlib.sha256((DATA/f'{n}.csv').read_bytes()).hexdigest()==digest for n,digest in input_hash.items())
    record=dict(created_at=datetime.now(timezone.utc).isoformat(),input_sha256=input_hash,
        outputs={n:dict(rows=len(df),sha256=hashlib.sha256((DATA/f'{n}.csv').read_bytes()).hexdigest()) for n,df in tables.items()})
    (ROOT/'reports/preparation-manifest.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    print(json.dumps({n:len(df) for n,df in tables.items()},indent=2))


if __name__=='__main__': main()
