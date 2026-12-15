"""Đối soát độc lập bằng math.fsum và thử các trường hợp biên trong bộ nhớ."""
import hashlib
import json
import math
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from prepare import DATA, ROOT, summarize_flow, snapshots, add_growth, add_tvl_shares, unique_project_counts, safe_share


def main():
    daily=pd.read_csv(DATA/'network-daily.csv')
    flow_checks=0
    for name in ['network-monthly','network-yearly']:
        table=pd.read_csv(DATA/f'{name}.csv')
        assert not table.duplicated(['network','metric','method','source_id','period_end']).any()
        for _,r in table.iterrows():
            subset=daily[(daily.network==r.network)&(daily.metric==r.metric)&(daily.source_id==r.source_id)
                &(daily.date.str[:10]>=r.period_start)&(daily.date.str[:10]<=r.period_end)]
            values=[float(x) for x in subset.value if pd.notna(x)]
            expected_days=(datetime.fromisoformat(r.period_end)-datetime.fromisoformat(r.period_start)).days+1
            assert len(values)==r.observed_days and r.expected_days==expected_days
            if values:
                assert math.isclose(math.fsum(values),r.observed_total,rel_tol=1e-12)
            else: assert pd.isna(r.observed_total) and pd.isna(r.value)
            if len(values)==expected_days:
                assert r.is_complete and math.isclose(r.value,math.fsum(values),rel_tol=1e-12)
            else: assert not r.is_complete and pd.isna(r.value)
            flow_checks+=1
    snap_checks=0
    for name,value,daily_name in [('tvl-monthly','tvl_usd','tvl-daily'),('tvl-year-end','tvl_usd','tvl-daily'),
                                  ('marketcap-year-end','value','network-daily')]:
        source=pd.read_csv(DATA/f'{daily_name}.csv')
        if name.startswith('marketcap'): source=source[source.metric=='CapMrktCurUSD']
        for _,r in pd.read_csv(DATA/f'{name}.csv').iterrows():
            original=source[(source.network==r.network)&(source.source_id==r.source_id)&(source.date.str[:10]==r.snapshot_date)]
            expected=original.iloc[0][value] if len(original) else np.nan
            np.testing.assert_allclose(r.value,expected,rtol=1e-12,atol=0,equal_nan=True)
            snap_checks+=1
    for name,group in [('network-yearly',['network','metric','method','source_id']),
                       ('tvl-year-end',['network','tvl_config','source_id']),('marketcap-year-end',['network','metric','source_id','method'])]:
        for _,part in pd.read_csv(DATA/f'{name}.csv').groupby(group):
            part=part.sort_values('year').reset_index(drop=True)
            for i,row in part.iterrows():
                prev=part.iloc[i-1] if i else None
                valid=prev is not None and row.year-prev.year==1 and row.is_complete and prev.is_complete and prev.value>0 and pd.notna(row.value)
                if valid: assert math.isclose(row.growth_yoy_pct,(row.value/prev.value-1)*100,rel_tol=1e-10,abs_tol=1e-10)
                else: assert pd.isna(row.growth_yoy_pct)
    for name in ['tvl-monthly','tvl-year-end']:
        for _,part in pd.read_csv(DATA/f'{name}.csv').groupby('period_end'):
            if part.value.notna().all() and len(part)==4 and part.value.sum()>0:
                assert math.isclose(math.fsum(part.share_selected_pct),100,abs_tol=1e-9)
                np.testing.assert_allclose(part.share_selected_pct,part.value/part.value.sum()*100,rtol=1e-12)
            else: assert part.share_selected_pct.isna().all()
    raw_projects=pd.read_csv(DATA/'project-observations.csv')
    projects=pd.read_csv(DATA/'project-summary.csv')
    for _,r in raw_projects.iterrows():
        match=projects[(projects.year==r.year)&(projects.metric==r.metric)&(projects.category_original==r.category_original)&(projects.source_id==r.source_id)]
        assert len(match)==1
        np.testing.assert_allclose(match.iloc[0].value,r.value,equal_nan=True)
    manual=raw_projects[(raw_projects.year==2022)&raw_projects.metric.isin(['P02_manual','P02_machine'])]
    assert projects[projects.metric=='P02_total_ytd'].iloc[0].value==math.fsum(manual.value)
    original=pd.read_csv(DATA/'adoption-evidence.csv')
    adopted=pd.read_csv(DATA/'adoption-summary.csv')
    pd.testing.assert_frame_equal(original,adopted[original.columns])
    # Required boundary cases are synthetic, in memory only, never exported as research observations.
    def fixture(dates,values):
        return pd.DataFrame(dict(date=dates,value=values,network='test',metric='N01',unit='transactions',
            method='test_only',source_id='test_only',source_metric='test_only'))
    january=pd.date_range('2024-01-01','2024-01-31',tz='UTC')
    test=summarize_flow(fixture(january[:-1],[1]*30),'M').iloc[0]
    assert test.observed_days==30 and test.expected_days==31 and pd.isna(test.value) and test.observed_total==30
    test=summarize_flow(fixture(january,[np.nan]*31),'M').iloc[0]
    assert test.observed_days==0 and pd.isna(test.value) and pd.isna(test.observed_total)
    test=summarize_flow(fixture(january,[0]*31),'M').iloc[0]
    assert test.is_complete and test.value==0
    feb=pd.date_range('2024-02-01','2024-02-29',tz='UTC')
    assert summarize_flow(fixture(feb,[1]*29),'M').iloc[0].expected_days==29
    leapyear=pd.date_range('2024-01-01','2024-12-31',tz='UTC')
    assert summarize_flow(fixture(leapyear,[1]*366),'Y').iloc[0].expected_days==366
    missing_last=fixture(pd.to_datetime(['2025-12-30'],utc=True),[50])
    test=snapshots(missing_last,'Y','value',['network','source_id'])
    assert pd.isna(test[test.year==2025].iloc[0].value)
    growth=pd.DataFrame(dict(network=['x']*4,year=[2021,2023,2024,2025],value=[1,0,1,2],is_complete=[True]*4))
    test=add_growth(growth,['network'])
    assert test.growth_yoy_pct.iloc[:3].isna().all() and test.growth_yoy_pct.iloc[3]==100
    assert math.isnan(safe_share(1,0)) and math.isnan(safe_share(1,np.nan))
    shares=pd.DataFrame(dict(network=['Ethereum','BNB Smart Chain','Solana','Polygon PoS'],
                            period_end=['2025-12-31']*4,value=[1,2,np.nan,4]))
    assert add_tvl_shares(shares).share_selected_pct.isna().all()
    shares['value']=0
    assert add_tvl_shares(shares).share_selected_pct.isna().all()
    multi=pd.DataFrame(dict(source_id=['one']*3,project_id=['A','A','B'],network=['x','y','x']))
    assert unique_project_counts(multi).loc['one']==2
    try: unique_project_counts(pd.DataFrame({'token':['x','y']}))
    except ValueError: pass
    else: raise AssertionError('Tokens cannot be counted as project IDs')
    boundary_names=['one missing day','all missing period','true zero','leap month','leap year',
        'missing last day','nonadjacent years','zero growth baseline','zero/missing share denominator',
        'incomplete four-chain share','multichain project deduplication','reject token-only input']
    manifest=json.loads((ROOT/'reports/preparation-manifest.json').read_text())
    for name,entry in manifest['outputs'].items():
        assert hashlib.sha256((DATA/f'{name}.csv').read_bytes()).hexdigest()==entry['sha256']
    for name,digest in manifest['input_sha256'].items():
        assert hashlib.sha256((DATA/f'{name}.csv').read_bytes()).hexdigest()==digest
    report=dict(checked_at=datetime.now(timezone.utc).isoformat(),result='PASS',flow_periods=flow_checks,
                exact_snapshots=snap_checks,boundary_cases=boundary_names,outputs=manifest['outputs'])
    (ROOT/'reports/preparation-validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    lines=['# Kiểm tra chuẩn bị dữ liệu — T09','',
        f'Đã đối soát độc lập {flow_checks} tổng tháng/năm bằng `math.fsum` và {snap_checks} snapshot đúng ngày cuối kỳ: **PASS**.',
        'Đã kiểm tra tăng trưởng theo năm liền nhau, kỳ đầy đủ, cùng nhóm phương pháp/nguồn và mẫu số dương.',
        'Tỷ trọng TVL chỉ có khi đủ bốn mạng, tổng dương; tổng tỷ trọng xấp xỉ 100% trong sai số dấu phẩy động.',
        'Giá trị N02 thiếu cả kỳ vẫn là NaN; 0 có quan sát vẫn là 0. Không gộp nhiều nguồn cho cùng một ngày.',
        '', '## Trường hợp biên đã thử','']
    lines += ['- '+x+': PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).' for x in boundary_names]
    lines += ['', '## Đầu ra và nguồn','', '| Bảng | Dòng |', '|---|---|']
    lines += [f'| `{name}.csv` | {entry["rows"]} |' for name,entry in manifest['outputs'].items()]
    lines += ['', 'Input/output SHA256 và số kiểm tra ở `preparation-manifest.json`, `preparation-validation.json`.',
        'C01/C02 giữ riêng các mẫu/kỳ: 2022 chỉ YTD, số duyệt tay + máy được đánh dấu dẫn xuất, không tính tăng trưởng năm.',
        'P04_approved dùng tỷ lệ công bố, không nhân ngược ra số dự án. P01 xấp xỉ giữ số trống, không giả lập ID.',
        'Bảng adoption-summary giữ nguyên bốn trạng thái đa ngành và 15 ô ngành–năm thiếu; không có tỷ lệ gộp toàn cầu.',
        'TVL là snapshot ngày nguồn 00:00 UTC. Hai mốc tháng Solana 01–02/2021 thiếu, không thay bằng tháng gần nhất.',
        'Dữ liệu sạch đầu vào không thay đổi. Chi tiết giới hạn tại [độ phủ](data-coverage.md).']
    (ROOT/'reports/preparation-checks.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'PASS: {flow_checks} flow periods, {snap_checks} exact snapshots, {len(boundary_names)} boundary cases; source/evidence/growth checks passed.')


if __name__=='__main__': main()
