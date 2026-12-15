"""Trích số công bố từ HTML đã lưu; giữ nguyên nghĩa, chưa tổng hợp."""
import hashlib
from datetime import datetime, timezone
import pandas as pd
from bs4 import BeautifulSoup
from collect import ROOT, REGISTRY, register


def main():
    registry = pd.read_csv(REGISTRY, keep_default_na=False)
    rows = []
    for year in [2022,2023,2024]:
        source = registry[registry.source_id.str.startswith(f'dappradar_{year}_')].iloc[-1]
        soup = BeautifulSoup((ROOT/source.raw_path).read_bytes(),'html.parser')
        text = (soup.find('article') or soup).get_text(' ',strip=True)
        end = '2022-12-21' if year==2022 else f'{year}-12-31'
        base = dict(year=year,period_start=f'{year}-01-01',period_end=end,
                    scope='DappRadar approved dapps; source taxonomy; no project IDs supplied',
                    source_id=source.source_id,publication_date={2022:'2022-12-21',2023:'2024-01-11',2024:'2025-01-14'}[year],
                    revised_date='2026-04-08',comparability='Source category/scope may change; do not assume constant panel')
        specs = {
            2022:[('P02_manual',5604,'dapps','all','manually approved 5,604',None),
                  ('P02_machine',1523,'dapps','all','accepted 1,523',None),
                  ('P04_approved',30.5,'percent','DeFi','30.5%',None),
                  ('P04_approved',18.9,'percent','Games','18.9%',None)],
            2023:[('P02',2985,'dapps','all','2,985 new dapps',None),
                  ('P04_approved',25,'percent','NFT collections','NFT collections (25%)',2985),
                  ('P04_approved',21,'percent','Games','blockchain games (21%)',2985)],
            2024:[('P02',5138,'dapps','all','5,138 new dapps',None),
                  ('P04_approved',31.1,'percent','Games','Games accounted for 31.1%',5138),
                  ('P04_approved',18.7,'percent','DeFi','DeFi at 18.7%',5138)]}
        for metric,value,unit,category,needle,denom in specs[year]:
            if needle not in text:
                raise ValueError(f'Source text changed: {year} {needle}')
            rows.append(dict(base,metric=metric,value=value,unit=unit,category_original=category,
                denominator=denom,qualifier='reported',locator='Key takeaways / Industry overview; approved dapps paragraph',
                evidence_fragment=needle))
        if year==2022:
            assert 'almost 13,000 dapps' in text
            rows.append(dict(base,metric='P01',value=None,unit='dapps',category_original='all',denominator=None,
                qualifier='almost 13000; approximate report-time total, not exact year-end',
                locator='Introduction',evidence_fragment='almost 13,000 dapps'))
    now = datetime.now(timezone.utc)
    sid = 'project_extract_'+now.strftime('%Y%m%dT%H%M%S%fZ')
    path = ROOT/'data/raw/project_extract'/f'{sid}.csv'
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x',encoding='utf-8',newline='') as out:
        pd.DataFrame(rows).to_csv(out,index=False)
    register(dict(source_id=sid,url='Local extraction; parent source_id per row',raw_path=path.relative_to(ROOT).as_posix(),
        retrieved_at=now.isoformat(),period_start='2022-01-01',period_end='2024-12-31',metrics='P01;P02;P04_approved',
        unit='dapps;percent',method='Exact text validation by src/extract_projects.py; no inferred annual counts',
        terms='DappRadar attribution; local research extraction',locator='Per-row locator',access_status='extracted',
        sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    print(f'PASS: {len(rows)} project observations checked against saved HTML: {path.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
