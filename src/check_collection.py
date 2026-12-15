"""Kiểm kê raw; không chuẩn hóa hoặc thay đổi dữ liệu."""
import hashlib
import json
import pandas as pd
from config import ROOT


def inventory():
    registry = pd.read_csv(ROOT/'data/processed/source-registry.csv', keep_default_na=False)
    assert registry.source_id.is_unique
    records = []
    for _, source in registry.iterrows():
        path = ROOT/source.raw_path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == source.sha256, source.source_id
        if source.source_id.startswith(('coinmetrics_btc_','coinmetrics_eth_')):
            df = pd.read_csv(path)
            dates = pd.to_datetime(df.time, utc=True)
            mask = dates.between('2021-01-01','2025-12-31')
            for metric in ['TxCnt','TxTfrValAdjUSD','TxTfrValAdjNtv','PriceUSD','CapMrktCurUSD']:
                values = pd.to_numeric(df[metric], errors='raise') if metric in df else pd.Series(float('nan'), index=df.index)
                x = pd.DataFrame({'date': dates[mask], 'value': values[mask]})
                records.append(dict(source_id=source.source_id,series=metric,entity=source.source_id.split('_')[1],
                    rows=int(mask.sum()),valid=int(x.value.notna().sum()),first=str(x.date.min()),last=str(x.date.max()),
                    missing=1826-int(x.value.notna().sum()),duplicates=int(x.date.duplicated().sum()),
                    samples=x.iloc[[0,len(x)//2,-1]].astype(str).to_dict('records')))
        if source.source_id.startswith('tvl_'):
            df = pd.DataFrame(json.loads(path.read_text()))
            dates = pd.to_datetime(df.date, unit='s', utc=True)
            mask = dates.between('2021-01-01','2025-12-31T23:59:59Z')
            x = pd.DataFrame({'date':dates[mask], 'value':pd.to_numeric(df.tvl[mask],errors='raise')})
            assert not x.empty
            records.append(dict(source_id=source.source_id,series='TVL',entity=source.source_id.split('_')[1],
                rows=len(x),valid=int(x.value.notna().sum()),first=str(x.date.min()),last=str(x.date.max()),
                missing=1826-x.date.dt.normalize().nunique(),duplicates=int(x.date.dt.normalize().duplicated().sum()),
                samples=x.iloc[[0,len(x)//2,-1]].astype(str).to_dict('records')))
    # Mỗi lần tải đều có nguồn riêng; downstream chọn rõ snapshot mới nhất theo prefix.
    (ROOT/'reports/collection-checks.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
    lines = ['# Kiểm kê dữ liệu gốc', '', 'Sinh bởi `src/check_collection.py`; kỳ kiểm tra 2021–2025 (1.826 ngày).', '',
             '| Nguồn | Chuỗi | Mạng | Số dòng kỳ | Có giá trị | Thiếu ngày/giá trị | Trùng ngày |',
             '|---|---|---|---|---|---|---|']
    for r in records:
        lines.append(f'| {r["source_id"]} | {r["series"]} | {r["entity"]} | {r["rows"]} | {r["valid"]} | {r["missing"]} | {r["duplicates"]} |')
    lines += ['', f'Đã đối chiếu SHA256 toàn bộ {len(registry)} bản gốc với danh mục nguồn: đạt.',
              'Mẫu đầu/giữa/cuối và thời gian thực nằm trong `reports/collection-checks.json`.']
    (ROOT/'reports/collection-inventory.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'PASS: {len(registry)} raw hashes; {len(records)} series inspected.')


if __name__ == '__main__':
    inventory()
