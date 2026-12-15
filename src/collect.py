"""Tải nguyên bản, không ghi đè; danh mục nguồn truy xuất bằng SHA256."""
import argparse
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config import ROOT, load_config

REGISTRY = ROOT / 'data/processed/source-registry.csv'
FIELDS = ['source_id','url','raw_path','retrieved_at','period_start','period_end',
          'metrics','unit','method','terms','locator','access_status','sha256']


def session():
    s = requests.Session()
    s.mount('https://', HTTPAdapter(max_retries=Retry(total=2, backoff_factor=1,
        status_forcelist=[429,500,502,503,504], allowed_methods=['GET'])))
    return s


def register(row):
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    old = pd.read_csv(REGISTRY, keep_default_na=False) if REGISTRY.exists() else pd.DataFrame(columns=FIELDS)
    if row['source_id'] in set(old.source_id):
        raise ValueError('Source ID already registered')
    combined = pd.concat([old, pd.DataFrame([row], columns=FIELDS)], ignore_index=True)
    temporary = REGISTRY.with_suffix('.tmp')
    combined.to_csv(temporary, index=False)
    temporary.replace(REGISTRY)


def fetch(name, url, extension, metrics, unit, method, terms, locator='', headers=None):
    response = session().get(url, headers=headers, timeout=(15,120))
    if response.status_code != 200:
        raise RuntimeError(f'{name}: HTTP {response.status_code}; no response/header details logged')
    body = response.content
    if not body:
        raise ValueError(f'{name}: empty response')
    challenge = extension == 'html' and (b'Client Challenge' in body or b'Just a moment...' in body)
    if extension == 'pdf' and not body.lstrip().startswith(b'%PDF'):
        raise ValueError(f'{name}: response is not a PDF')
    if extension == 'csv':
        frame = pd.read_csv(io.BytesIO(body))
        if frame.empty or 'time' not in frame:
            raise ValueError(f'{name}: invalid CSV schema')
    if extension == 'json':
        obj = response.json()
        if not isinstance(obj, list) or not obj:
            raise ValueError(f'{name}: invalid JSON array')
        if name.startswith('tvl_') and not {'date','tvl'} <= set(obj[0]):
            raise ValueError(f'{name}: missing TVL columns')
    now = datetime.now(timezone.utc)
    stamp = now.strftime('%Y%m%dT%H%M%S%fZ')
    sid = f'{name}_{stamp}'
    path = ROOT / 'data/raw' / name / f'{sid}.{extension}'
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as out:
        out.write(body)
    row = dict(source_id=sid,url=url,raw_path=path.relative_to(ROOT).as_posix(),
        retrieved_at=now.isoformat(),period_start='',period_end='',metrics=metrics,
        unit=unit,method=method,terms=terms,locator=locator,access_status='HTTP 200 challenge; not article content' if challenge else 'downloaded',
        sha256=hashlib.sha256(body).hexdigest())
    if extension == 'csv':
        row.update(period_start=str(frame.time.min()), period_end=str(frame.time.max()))
    elif extension == 'json' and name.startswith('tvl_'):
        dates = pd.to_datetime([x['date'] for x in obj], unit='s', utc=True)
        row.update(period_start=str(dates.min()), period_end=str(dates.max()))
    register(row)
    if challenge:
        raise RuntimeError(f'{name}: challenge page saved as access evidence, not article data')
    print(f'Saved {name}: {len(body)} bytes; {row["raw_path"]}')
    return row


def llama_config():
    key = load_config()['defillama_api_key']
    return ('https://pro-api.llama.fi/api', {'x-api-key': key}) if key else ('https://api.llama.fi', {})


def probe_transfer_access():
    """Lưu phản hồi công khai về quyền metric, không dùng credential."""
    for asset in ['btc', 'eth']:
        for metric in ['TxTfrValAdjUSD', 'TxTfrValAdjNtv', 'TxTfrValUSD', 'TxTfrValNtv']:
            url = ('https://community-api.coinmetrics.io/v4/timeseries/asset-metrics'
                   f'?assets={asset}&metrics={metric}&frequency=1d&start_time=2025-12-31&end_time=2025-12-31&page_size=10')
            response = session().get(url, timeout=(15,60))
            if response.status_code not in [200,403]:
                raise RuntimeError(f'Transfer probe: unexpected HTTP {response.status_code}')
            now = datetime.now(timezone.utc)
            sid = f'cm_probe_{asset}_{metric}_{now.strftime("%Y%m%dT%H%M%S%fZ")}'
            path = ROOT / 'data/raw/access_checks' / f'{sid}.json'
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as out:
                out.write(response.content)
            register(dict(source_id=sid,url=url,raw_path=path.relative_to(ROOT).as_posix(),
                retrieved_at=now.isoformat(),period_start='2025-12-31',period_end='2025-12-31',
                metrics=metric,unit='access response',method='Public Community API entitlement probe; not an observation',
                terms='Coin Metrics API',locator='error.message' if response.status_code==403 else 'data',
                access_status=f'HTTP {response.status_code}',sha256=hashlib.sha256(response.content).hexdigest()))
            print(f'{asset} {metric}: HTTP {response.status_code}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, choices=['network','tvl','projects','evidence'])
    parser.add_argument('--resume', action='store_true', help='Skip successfully saved manifest URLs')
    args = parser.parse_args()
    if args.source == 'network':
        for asset in ['btc','eth']:
            fetch(f'coinmetrics_{asset}',f'https://raw.githubusercontent.com/coinmetrics/data/master/csv/{asset}.csv',
                  'csv','N01;N02;PriceUSD;CapMrktCurUSD','transactions;USD',
                  'Community CSV; source metric definitions recorded in coverage report',
                  'Repository license; see downloaded coinmetrics_license')
        for name, url in [
            ('coinmetrics_readme','https://raw.githubusercontent.com/coinmetrics/data/master/README.md'),
            ('coinmetrics_license','https://raw.githubusercontent.com/coinmetrics/data/master/LICENSE')]:
            fetch(name,url,'txt','metadata','text','Source documentation','Retain attribution')
        for metric in ['txcnt','txtfrvaladjusd','txtfrvaladjntv']:
            fetch('cm_definition_'+metric,
                  'https://raw.githubusercontent.com/coinmetrics/docs-website/master/asset-metrics/transactions/'+metric+'.md',
                  'txt','methodology','text','Official Coin Metrics metric definition','Coin Metrics documentation; retain attribution')
        probe_transfer_access()
    elif args.source == 'tvl':
        base, headers = llama_config()
        fetch('llama_chains',base+'/v2/chains','json','chain IDs','metadata','Current chain names; not historical observations','DefiLlama terms',headers=headers)
        for chain in ['Ethereum','BSC','Solana','Polygon']:
            fetch(f'tvl_{chain}',base+f'/v2/historicalChainTvl/{chain}','json','D01','USD',
                  'historicalChainTvl default; excludes liquid staking and double-counted TVL per API docs',
                  'DefiLlama; retain attribution; no redistribution license inferred',headers=headers)
        fetch('llama_api_docs','https://api-docs.defillama.com/llms-free.txt','txt','D01 methodology','text','Official API documentation','DefiLlama documentation')
    else:
        manifest = ROOT / f'src/{args.source}-sources.json'
        for spec in json.loads(manifest.read_text(encoding='utf-8')):
            if args.resume and REGISTRY.exists():
                registry = pd.read_csv(REGISTRY, keep_default_na=False)
                done = registry[(registry.url == spec['url']) & (registry.access_status == 'downloaded')]
                if not done.empty:
                    if any(hashlib.sha256((ROOT/r.raw_path).read_bytes()).hexdigest() != r.sha256 for _,r in done.iterrows()):
                        raise ValueError('Raw hash mismatch while resuming')
                    print(f'Skip verified saved URL: {spec["name"]}')
                    continue
            fetch(**spec)


if __name__ == '__main__':
    try:
        main()
    except requests.RequestException:
        print('ERROR: network request failed after bounded retries; no secrets logged.', file=sys.stderr)
        sys.exit(1)
    except (ValueError, RuntimeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
