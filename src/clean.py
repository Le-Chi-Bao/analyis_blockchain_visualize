"""Chuẩn hóa đầu vào đã chốt, giữ thiếu và nguồn; không tổng hợp hoặc vẽ."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
import pandas as pd
import numpy as np
from config import ROOT

OUT = ROOT/'data/processed'
SELECTION = ROOT/'reports/input-selection.json'
DAYS = pd.date_range('2021-01-01','2025-12-31',freq='D',tz='UTC')
TVL_CONFIG = 'historicalChainTvl default; excludes liquid staking and double counted TVL per API docs'
PREFIXES = ['coinmetrics_btc','coinmetrics_eth','tvl_Ethereum','tvl_BSC','tvl_Solana','tvl_Polygon',
            'project_extract','adoption_extract','smart_contract_extract','survey_screening']


def verify_raw(registry):
    if not registry.source_id.is_unique:
        raise ValueError('Duplicate source IDs in registry')
    for _, r in registry.iterrows():
        if hashlib.sha256((ROOT/r.raw_path).read_bytes()).hexdigest() != r.sha256:
            raise ValueError(f'Raw hash mismatch: {r.source_id}')


def numeric(series, name):
    result = pd.to_numeric(series,errors='coerce')
    invalid = series.notna() & series.astype(str).str.strip().ne('') & result.isna()
    if invalid.any():
        raise ValueError(f'{name}: {int(invalid.sum())} invalid numbers; nothing silently coerced')
    if (result.dropna() < 0).any() or not np.isfinite(result.dropna()).all():
        raise ValueError(f'{name}: negative/infinite values require source review')
    return result


def unique_dates(frame, value_columns):
    in_count = len(frame)
    dedup = frame.drop_duplicates()
    if dedup.date.duplicated().any():
        raise ValueError('Conflicting duplicate dates; source review required')
    return dedup, in_count-len(dedup)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh-inputs',action='store_true',help='Explicitly select latest raw snapshots again')
    args=parser.parse_args()
    registry=pd.read_csv(OUT/'source-registry.csv',keep_default_na=False)
    verify_raw(registry)
    if SELECTION.exists() and not args.refresh_inputs:
        selection=json.loads(SELECTION.read_text(encoding='utf-8'))
    else:
        selection={}
        for prefix in PREFIXES:
            candidates=registry[registry.source_id.str.startswith(prefix+'_') & registry.access_status.isin(['downloaded','extracted'])]
            if candidates.empty:
                raise ValueError(f'Missing usable source: {prefix}')
            selection[prefix]=candidates.sort_values('retrieved_at').iloc[-1].source_id
        SELECTION.write_text(json.dumps(selection,indent=2),encoding='utf-8')
    if set(selection) != set(PREFIXES):
        raise ValueError('Input selection incomplete')
    sources=registry.set_index('source_id')
    if not set(selection.values()) <= set(sources.index):
        raise ValueError('Selected source ID not registered')
    def row(prefix): return sources.loc[selection[prefix]]
    def csv(prefix): return pd.read_csv(ROOT/row(prefix).raw_path)
    stats=[]
    network=[]
    for asset,name in [('btc','Bitcoin'),('eth','Ethereum')]:
        prefix='coinmetrics_'+asset
        raw=csv(prefix)
        dates=pd.to_datetime(raw.time,utc=True,errors='raise')
        columns=['TxCnt','PriceUSD','CapMrktCurUSD']
        if not set(columns) <= set(raw.columns):
            raise ValueError(f'{asset}: required columns absent')
        frame=raw[columns].copy()
        frame['date']=dates
        before=len(frame)
        frame=frame[frame.date.between(DAYS.min(),DAYS.max())]
        frame,dropped=unique_dates(frame,columns)
        for col in columns:
            frame[col]=numeric(frame[col],asset+' '+col)
        if (frame.TxCnt.dropna()%1 != 0).any():
            raise ValueError('Transaction counts are not integers')
        frame=frame.set_index('date').reindex(DAYS)
        for metric,col,unit in [('N01','TxCnt','transactions'),('PriceUSD','PriceUSD','USD/coin'),
                                ('CapMrktCurUSD','CapMrktCurUSD','USD'),('N02','TxTfrValAdjUSD','USD')]:
            if col in frame:
                values=frame[col]
            else:
                values=pd.Series(np.nan,index=DAYS)
            probe_ids=';'.join(registry.loc[registry.source_id.str.startswith(f'cm_probe_{asset}_'),'source_id']) if metric=='N02' else ''
            network.append(pd.DataFrame(dict(date=DAYS,network=name,metric=metric,value=values.to_numpy(),
                unit=unit,source_id=selection[prefix],source_metric=col,
                method='source_direct' if metric!='N02' else 'unavailable_in_selected_community_source',
                status=np.where(values.notna(),'observed','missing'),
                missing_reason=np.where(values.notna(),'','Community CSV lacks transfer value; public metric access unavailable' if metric=='N02' else 'No source observation'),
                access_evidence_source_ids=probe_ids)))
        stats.append(dict(table=prefix,raw_rows=before,period_rows=len(raw[dates.between(DAYS.min(),DAYS.max())]),
                          identical_duplicates_removed=dropped,output_rows=len(DAYS)*4))
    network=pd.concat(network,ignore_index=True)
    tvl=[]
    for slug,name in [('Ethereum','Ethereum'),('BSC','BNB Smart Chain'),('Solana','Solana'),('Polygon','Polygon PoS')]:
        prefix='tvl_'+slug
        raw=pd.DataFrame(json.loads((ROOT/row(prefix).raw_path).read_text()))
        frame=pd.DataFrame(dict(date=pd.to_datetime(raw.date,unit='s',utc=True,errors='raise'),
                                tvl_usd=numeric(raw.tvl,slug+' TVL')))
        if not frame.date.eq(frame.date.dt.normalize()).all():
            raise ValueError('Unexpected intraday TVL timestamps; review daily snapshot convention')
        before=len(frame)
        frame=frame[frame.date.between(DAYS.min(),DAYS.max())]
        period_rows=len(frame)
        frame,dropped=unique_dates(frame,['tvl_usd'])
        frame=frame.set_index('date').reindex(DAYS)
        present=frame.tvl_usd.notna()
        tvl.append(pd.DataFrame(dict(date=DAYS,observed_at=[d.isoformat() if p else '' for d,p in zip(DAYS,present)],
            network=name,source_chain=slug,tvl_usd=frame.tvl_usd.to_numpy(),unit='USD',source_id=selection[prefix],
            tvl_config=TVL_CONFIG,status=np.where(present,'observed','missing'),
            missing_reason=np.where(present,'','No daily snapshot supplied by source; not zero'))))
        stats.append(dict(table=prefix,raw_rows=before,period_rows=period_rows,
                          identical_duplicates_removed=dropped,output_rows=len(frame)))
    tvl=pd.concat(tvl,ignore_index=True)
    project=csv('project_extract')
    project['value']=numeric(project.value,'project values')
    project['denominator']=numeric(project.denominator,'project denominators')
    project['category_normalized']=project.category_original.map({'all':'all','Games':'gaming','DeFi':'defi','NFT collections':'nft_collections'})
    if project.category_normalized.isna().any():
        raise ValueError('Unmapped project category')
    project['extraction_source_id']=selection['project_extract']
    project['status']=np.where(project.value.notna(),'observed','not_comparable')
    project['missing_reason']=np.where(project.value.notna(),'','Approximate text only; not an exact snapshot count')
    project['denominator_definition']='Source-approved dapps during stated period; not total projects or companies'
    project['classification_multilabel']='unknown_from_aggregate_report'
    stats.append(dict(table='project_extract',raw_rows=len(project),period_rows=len(project),
                      identical_duplicates_removed=0,output_rows=len(project)))
    adoption=csv('adoption_extract')
    adoption['percentage']=numeric(adoption.percentage,'adoption percentage')
    if not adoption.percentage.between(0,100).all():
        raise ValueError('Adoption percentage outside 0-100')
    adoption['extraction_source_id']=selection['adoption_extract']
    adoption['status']='not_comparable'
    adoption['eligible_for_sector_comparison']=False
    adoption['missing_reason']='Multiindustry sample; not a rate for one of the three target sectors'
    gaps=[]
    for sector in ['financial_services','logistics','supply_chain']:
        for year in range(2021,2026):
            gaps.append(dict(survey='No eligible sector-year survey found in documented search',publication_year=None,
                data_year=year,sector=sector,state_original='',state_normalized='not_available',percentage=np.nan,
                sample_n=np.nan,question_sample_n=np.nan,sector_sample_n=np.nan,geography='',fieldwork_start='',fieldwork_end='',
                question='',technology='Blockchain',source_id=selection['survey_screening'],
                locator='Screening notes and reports/data-coverage.md; not an observed survey rate',
                comparison_status='missing_sector_year',limitation='Search scope only; not proof no adoption exists',
                extraction_source_id=selection['survey_screening'],status='missing',eligible_for_sector_comparison=False,
                missing_reason='No comparable sector-year deployment percentage with required sample/question in collected evidence'))
    adoption=pd.concat([adoption,pd.DataFrame(gaps)],ignore_index=True)
    adoption['unit']='percent'
    stats.append(dict(table='adoption_extract',raw_rows=len(adoption)-len(gaps),period_rows=len(adoption)-len(gaps),
                      identical_duplicates_removed=0,output_rows=len(adoption)))
    cases=csv('smart_contract_extract')
    cases['evidence_date']=pd.to_datetime(cases.evidence_date,utc=True,errors='raise')
    if not cases.evidence_date.between(DAYS.min(),DAYS.max()).all():
        raise ValueError('Case outside research period')
    cases['extraction_source_id']=selection['smart_contract_extract']
    stats.append(dict(table='smart_contract_extract',raw_rows=len(cases),period_rows=len(cases),
                      identical_duplicates_removed=0,output_rows=len(cases)))
    tables={'network-daily':network,'tvl-daily':tvl,'project-observations':project,
            'adoption-evidence':adoption,'smart-contract-cases':cases}
    keys={'network-daily':['date','network','metric','source_id'], 'tvl-daily':['date','network','source_id'],
          'project-observations':['year','metric','category_original','source_id'],
          'adoption-evidence':['data_year','sector','state_original','source_id'],
          'smart-contract-cases':['project','function_group','evidence_date','source_id']}
    for name,frame in tables.items():
        if frame.duplicated(keys[name]).any():
            raise ValueError('Unresolved duplicate output keys: '+name)
        for col in ['source_id','extraction_source_id','companion_source_id']:
            if col in frame:
                ids=set(frame[col].dropna().astype(str))-{''}
                if not ids <= set(sources.index):
                    raise ValueError(f'Unknown {col} in {name}')
        if name=='project-observations' and (frame.loc[frame.unit=='percent','value']>100).any():
            raise ValueError('Project percentage >100')
    # Flag large daily movements for review, retain all values; do not auto-correct real shocks.
    anomalies=[]
    for data,value,groups,threshold in [(network,'value',['network','metric','source_id'],1.0),
                                       (tvl,'tvl_usd',['network','source_id'],0.5)]:
        for key,part in data.groupby(groups):
            part=part.sort_values('date')
            change=part[value].pct_change(fill_method=None)
            flags=part.loc[change.abs()>threshold,['date',value,'source_id']].copy()
            flags['series']=' / '.join(key)
            flags['relative_change']=change[change.abs()>threshold]
            anomalies.append(flags.rename(columns={value:'value'}))
    anomaly_table=pd.concat(anomalies,ignore_index=True)
    anomaly_table.to_csv(OUT/'anomaly-flags.csv',index=False)
    for name,frame in tables.items():
        frame.to_csv(OUT/f'{name}.csv',index=False)
    verify_raw(registry)
    audit=dict(checked_at=datetime.now(timezone.utc).isoformat(),raw_files_verified=len(registry),
        input_stats=stats,outputs={k:dict(rows=len(v),
            missing=int(v['value'].isna().sum()) if 'value' in v else int(v['tvl_usd'].isna().sum()) if 'tvl_usd' in v else int(v['percentage'].isna().sum()) if 'percentage' in v else 0,
            not_comparable=int(v.status.eq('not_comparable').sum()) if 'status' in v else 0,
            duplicate_keys=0) for k,v in tables.items()},
        invalid_numeric=0,conflicting_keys=0,corrected_values=0,dropped_anomalies=0,anomaly_flags=len(anomaly_table),
        input_selection=selection)
    (ROOT/'reports/cleaning-checks.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['# Nhật ký làm sạch T07','', 'Sinh bởi `src/clean.py`; kỳ 2021–2025, UTC, đơn vị USD chưa rút gọn.',
           '', '## Đầu vào và biến đổi','',
           'Đầu vào cố định tại `reports/input-selection.json`; chạy lại dùng đúng source_id. Muốn chọn snapshot mới dùng `--refresh-inputs`.',
           'Không sửa raw; kiểm tra SHA256 trước/sau. Lọc kỳ, chuẩn hóa kiểu/tên mạng, giữ nguồn và phương pháp.',
           'Reindex lịch ngày để biểu diễn thiếu; không nội suy, điền 0, thay snapshot hoặc suy giá trị chuyển từ flow sàn.',
           '', '| Đầu vào | Dòng raw | Dòng trong kỳ | Trùng hệt loại | Dòng đầu ra |', '|---|---|---|---|---|']
    for s in stats:
        lines.append(f'| {s["table"]} | {s["raw_rows"]} | {s["period_rows"]} | {s["identical_duplicates_removed"]} | {s["output_rows"]} |')
    lines += ['', '## Kết quả','', '| Bảng | Dòng | Giá trị số trống | Trùng khóa chưa xử lý |', '|---|---|---|---|']
    for name,entry in audit['outputs'].items():
        lines.append(f'| {name} | {entry["rows"]} | {entry["missing"]} | 0 |')
    lines += ['',f'Kiểm tra {len(registry)} raw hash: đạt. Số không đổi được kiểu: 0; xung đột khóa: 0; sửa giá trị: 0.',
              f'Gắn {len(anomaly_table)} cờ biến động lớn; giữ nguyên mọi điểm, không loại hoặc làm mượt. Cờ không chứng minh lỗi nguồn.',
              'N01 ETH giữ tổng giao dịch; N02 trống vì thiếu trường và entitlement Community đã kiểm tra. Không có USD xấp xỉ.',
              'TVL Solana thiếu 75 ngày đầu, không coi là 0; snapshot 00:00 UTC giữ timestamp thực.',
              'Dự án: 11 quan sát tổng hợp, giữ nhãn gốc/chuẩn hóa và mẫu approved dapps; P01 xấp xỉ không chuyển thành số chính xác.',
              'Không có dữ liệu ID nên không tạo projects.csv hoặc bảng triển khai đa mạng giả.',
              'Khảo sát: 4 dòng bối cảnh đa ngành không đủ so sánh ngành, 15 ô thiếu ba ngành × năm giữ số trống và lý do.',
              'Ví dụ Smart Contract: 4 dòng có ngày trong kỳ, nguồn và giới hạn; không biến số ví dụ thành mức phổ biến.',
              '', '## Kiểm tra và giới hạn','',
              'Các source_id và companion/extraction source đều có trong registry; số không âm/hữu hạn và tỷ lệ 0–100 được kiểm tra.',
              'Phương pháp chọn cờ: biến động tuyệt đối >100% ngày với chuỗi mạng, >50% với TVL; không dùng cờ để sửa số.',
              'Bằng chứng đối chiếu đầu/giữa/cuối và tái chạy nằm trong `reports/validation-checks.json` sau khi chạy `src/validate_clean.py`.',
              'Chi tiết phạm vi tìm kiếm và thiếu chỉ tiêu: [độ phủ](data-coverage.md). Chưa tổng hợp tháng/năm hoặc vẽ biểu đồ.']
    (ROOT/'reports/cleaning-log.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(audit['outputs'],indent=2))
    print(f'PASS: raw unchanged ({len(registry)} files); {len(anomaly_table)} anomaly flags retained')


if __name__=='__main__':
    main()
