"""Đối chiếu toàn bộ chuỗi với raw, khoảng thiếu và tái chạy xác định."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from clean import ROOT, OUT, DAYS, numeric, unique_dates, verify_raw


def main():
    registry=pd.read_csv(OUT/'source-registry.csv',keep_default_na=False)
    sources=registry.set_index('source_id')
    selection=json.loads((ROOT/'reports/input-selection.json').read_text())
    network=pd.read_csv(OUT/'network-daily.csv')
    network['date']=pd.to_datetime(network.date,utc=True)
    tvl=pd.read_csv(OUT/'tvl-daily.csv')
    tvl['date']=pd.to_datetime(tvl.date,utc=True)
    samples=[]
    compared=0
    for asset,name in [('btc','Bitcoin'),('eth','Ethereum')]:
        sid=selection['coinmetrics_'+asset]
        raw=pd.read_csv(ROOT/sources.loc[sid].raw_path)
        raw.index=pd.to_datetime(raw.time,utc=True)
        for metric,col in [('N01','TxCnt'),('PriceUSD','PriceUSD'),('CapMrktCurUSD','CapMrktCurUSD')]:
            expected=raw[col].reindex(DAYS)
            actual=network[(network.network==name)&(network.metric==metric)].set_index('date').reindex(DAYS)
            np.testing.assert_allclose(actual.value,expected,rtol=1e-12,atol=0,equal_nan=True)
            assert actual.source_id.eq(sid).all()
            assert actual.status.eq('observed').all()
            compared+=len(DAYS)
            for i in [0,len(DAYS)//2,-1]:
                samples.append(dict(table='network-daily',network=name,metric=metric,date=DAYS[i].isoformat(),
                    raw_value=float(expected.iloc[i]),clean_value=float(actual.value.iloc[i]),source_id=sid))
        missing=network[(network.network==name)&(network.metric=='N02')]
        assert len(missing)==1826 and missing.value.isna().all() and missing.status.eq('missing').all()
        assert missing.missing_reason.notna().all() and missing.access_evidence_source_ids.notna().all()
        for ids in missing.access_evidence_source_ids.unique():
            assert set(ids.split(';')) <= set(sources.index)
    for slug,name in [('Ethereum','Ethereum'),('BSC','BNB Smart Chain'),('Solana','Solana'),('Polygon','Polygon PoS')]:
        sid=selection['tvl_'+slug]
        raw=pd.DataFrame(json.loads((ROOT/sources.loc[sid].raw_path).read_text()))
        raw.index=pd.to_datetime(raw.date,unit='s',utc=True)
        expected=raw.tvl.reindex(DAYS)
        actual=tvl[tvl.network==name].set_index('date').reindex(DAYS)
        np.testing.assert_allclose(actual.tvl_usd,expected,rtol=1e-12,atol=0,equal_nan=True)
        assert actual.source_id.eq(sid).all()
        assert actual.tvl_usd.isna().equals(expected.isna())
        assert actual.status.eq('missing').equals(expected.isna())
        valid=expected.dropna()
        for d in [valid.index[0],valid.index[len(valid)//2],valid.index[-1]]:
            samples.append(dict(table='tvl-daily',network=name,metric='TVL',date=d.isoformat(),
                raw_value=float(expected.loc[d]),clean_value=float(actual.loc[d,'tvl_usd']),source_id=sid))
        compared+=len(DAYS)
    assert tvl[tvl.network=='Solana'].tvl_usd.isna().sum()==75
    assert tvl[tvl.date.eq(pd.Timestamp('2025-12-31',tz='UTC'))].tvl_usd.notna().sum()==4
    for name,prefix,columns in [
        ('project-observations','project_extract',['year','metric','value','category_original','denominator','source_id']),
        ('smart-contract-cases','smart_contract_extract',['project','function_group','network','source_id']),
        ('adoption-evidence','adoption_extract',['survey','percentage','state_original','sample_n','source_id'])]:
        raw=pd.read_csv(ROOT/sources.loc[selection[prefix]].raw_path)
        actual=pd.read_csv(OUT/(name+'.csv'))
        pd.testing.assert_frame_equal(actual[columns].iloc[:len(raw)].reset_index(drop=True),raw[columns],check_dtype=False)
    adoption=pd.read_csv(OUT/'adoption-evidence.csv')
    assert adoption.loc[adoption.status.eq('missing'),'percentage'].isna().all()
    assert adoption.loc[adoption.status.eq('missing')].shape[0]==15
    assert not adoption.eligible_for_sector_comparison.any()
    assert len(network)==14608 and len(tvl)==7304
    # Adversarial checks of guards, only in memory; no test values enter research outputs.
    for values in [['not a number'],[-1],[float('inf')]]:
        try: numeric(pd.Series(values),'validation guard')
        except ValueError: pass
        else: raise AssertionError('Numeric guard failed')
    try: unique_dates(pd.DataFrame({'date':['2021-01-01']*2,'value':[1,2]}),['value'])
    except ValueError: pass
    else: raise AssertionError('Conflicting duplicate guard failed')
    result,removed=unique_dates(pd.DataFrame({'date':['2021-01-01']*2,'value':[1,1]}),['value'])
    assert removed==1 and len(result)==1
    files=[OUT/f'{n}.csv' for n in ['network-daily','tvl-daily','project-observations','adoption-evidence','smart-contract-cases','anomaly-flags']]
    before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    result=subprocess.run([sys.executable,str(ROOT/'src/clean.py')],cwd=ROOT,capture_output=True,text=True)
    if result.returncode:
        raise RuntimeError('Clean rerun failed: '+result.stderr)
    after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    assert before==after, 'Outputs changed on rerun with same input selection'
    verify_raw(registry)
    report=dict(checked_at=datetime.now(timezone.utc).isoformat(),result='PASS',
        full_daily_values_compared=compared,sample_checks=samples,raw_hashes_verified=len(registry),
        output_sha256=after,rerun_identical=True,numeric_and_duplicate_guards='PASS',
        project_rows_checked=11,context_survey_rows_checked=4,missing_sector_year_cells=15,smart_contract_rows_checked=4)
    (ROOT/'reports/validation-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'PASS: {compared} daily cells compared; {len(samples)} first/middle/last samples; all raw hashes unchanged; rerun identical.')


if __name__=='__main__':
    main()
