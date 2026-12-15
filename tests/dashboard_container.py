"""Docker integration: read-only volume, missing input, optional assets and reload."""
import json
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def docker(*args, check=True):
    return subprocess.run(['docker', *args], cwd=ROOT, check=check, capture_output=True, text=True, encoding='utf-8')


def config():
    for _ in range(45):
        try:
            with urllib.request.urlopen('http://127.0.0.1:7862/config', timeout=2) as response:
                return json.load(response)
        except (OSError, ValueError):
            time.sleep(1)
    raise AssertionError('Container did not become ready on port 7862')


def choices(configuration):
    return next(component['props']['choices'] for component in configuration['components']
                if component['props'].get('label') == 'Bảng phân tích')


def main():
    missing = docker('run', '--rm', 'blockchain-dashboard:local', check=False)
    assert missing.returncode != 0 and 'DASHBOARD_DATA_ROOT' in missing.stderr
    folder = ROOT / 'tmp/dashboard-reload'
    folder.mkdir(parents=True, exist_ok=True)
    optional = folder / 'marketcap-year-end.csv'
    if optional.exists():
        optional.unlink()
    for name in ('project-summary', 'network-monthly', 'network-yearly', 'tvl-monthly',
                 'tvl-year-end', 'adoption-summary', 'smart-contract-cases', 'source-registry'):
        shutil.copy2(ROOT / f'data/processed/{name}.csv', folder / f'{name}.csv')
    container = 'blockchain-dashboard-reload-test'
    docker('run', '-d', '--name', container, '-p', '127.0.0.1:7862:7860',
           '--mount', f'type=bind,source={folder},target=/dataset/data/processed,readonly',
           'blockchain-dashboard:local')
    try:
        initial = config()
        assert len(choices(initial)) == 8
        result = docker('exec', container, 'python', '-c',
                        "from pathlib import Path; Path('/dataset/data/processed/readonly-test').write_text('test')", check=False)
        assert result.returncode != 0 and 'Read-only file system' in result.stderr
        shutil.copy2(ROOT / 'data/processed/marketcap-year-end.csv', optional)
        assert len(choices(config())) == 8  # current app keeps the startup snapshot
        docker('restart', container)
        assert len(choices(config())) == 9
        result = {'result': 'PASS', 'missing_mount_rejected': True, 'readonly_enforced': True,
                  'optional_reports_figures': 'app starts without them', 'tables_before_restart': 8,
                  'tables_after_restart': 9}
        (ROOT / 'tmp/dashboard-container.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
        print(json.dumps(result))
    finally:
        docker('rm', '-f', container)


if __name__ == '__main__':
    main()
