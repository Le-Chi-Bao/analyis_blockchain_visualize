"""Read-only snapshot loading and validation for the dashboard."""
import os
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    'project-summary': {'year', 'metric', 'value', 'denominator', 'category_normalized', 'qualifier', 'source_id', 'missing_reason'},
    'network-monthly': {'year', 'network', 'metric', 'period_end', 'value', 'is_complete', 'observed_days', 'expected_days', 'source_id'},
    'network-yearly': {'year', 'network', 'metric', 'period_end', 'value', 'is_complete', 'observed_days', 'expected_days', 'source_id'},
    'tvl-monthly': {'year', 'network', 'period_end', 'value', 'is_complete', 'source_id'},
    'tvl-year-end': {'year', 'network', 'period_end', 'value', 'is_complete', 'share_selected_pct', 'source_id'},
    'adoption-summary': {'data_year', 'sector', 'percentage', 'comparison_status', 'state_original', 'source_id'},
    'smart-contract-cases': {'project', 'function_group', 'network', 'evidence_date', 'source_id'},
    'source-registry': {'source_id', 'url', 'retrieved_at', 'locator', 'terms'},
}
DOCUMENTS = ('final-report.md', 'research-brief.md', 'metric-dictionary.md', 'chart-spec.md',
             'data-coverage.md', 'evidence-tables.md', 'cleaning-log.md',
             'preparation-checks.md', 'final-validation.md', 'reproduction.md')
FIGURES = ('C01-project-evidence.png', 'C02-approved-dapp-sectors.png',
           'C03-network-transactions.png', 'C04-transfer-evidence.png', 'C05-tvl-monthly.png',
           'C06-tvl-comparison.png', 'C07-smart-contract-evidence.png', 'C08-adoption-evidence.png')


class Snapshot:
    def __init__(self, root=None):
        self.root = Path(root or os.getenv('DASHBOARD_DATA_ROOT', ROOT)).resolve()
        self.tables = {}
        for name, columns in SCHEMAS.items():
            path = self.root / 'data/processed' / f'{name}.csv'
            if not path.is_file():
                raise ValueError(f'Thiếu {path}. Hãy mount data/processed vào DASHBOARD_DATA_ROOT.')
            try:
                frame = pd.read_csv(path, keep_default_na=True)
            except (ValueError, OSError) as exc:
                raise ValueError(f'Không đọc được {name}.csv: {exc}') from exc
            missing = columns - set(frame.columns)
            if missing:
                raise ValueError(f'{name}.csv thiếu cột: {", ".join(sorted(missing))}')
            self.validate(name, frame)
            self.tables[name] = frame
        registry = self.tables['source-registry']
        if registry.source_id.isna().any() or registry.source_id.duplicated().any():
            raise ValueError('source-registry.csv: source_id trống hoặc trùng')
        ids = set(registry.source_id)
        for name, frame in self.tables.items():
            if name != 'source-registry':
                if frame.source_id.isna().any() or not set(frame.source_id) <= ids:
                    raise ValueError(f'{name}.csv có source_id trống hoặc không có trong registry')
        optional = self.root / 'data/processed/marketcap-year-end.csv'
        if optional.is_file():
            frame = pd.read_csv(optional)
            required = {'network', 'year', 'value', 'source_id', 'period_end', 'is_complete'}
            if not required <= set(frame):
                raise ValueError('marketcap-year-end.csv thiếu cột bắt buộc')
            self.validate('marketcap-year-end', frame)
            if frame.source_id.isna().any() or not set(frame.source_id) <= ids:
                raise ValueError('marketcap-year-end.csv có nguồn không hợp lệ')
            self.tables['marketcap-year-end'] = frame

    @staticmethod
    def validate(name, frame):
        # A source may cover a longer interval than the selected research window.
        if name == 'source-registry':
            return
        for column in ('year', 'data_year', 'value', 'percentage', 'denominator', 'share_selected_pct', 'observed_days', 'expected_days'):
            if column not in frame:
                continue
            frame[column] = pd.to_numeric(frame[column], errors='raise')
            values = frame[column].dropna()
            if not np.isfinite(values).all() or (values < 0).any():
                raise ValueError(f'{name}: {column} chứa số âm/vô hạn')
            if column in ('year', 'data_year') and (not values.between(2021, 2025).all() or (values % 1 != 0).any()):
                raise ValueError(f'{name}: kỳ dữ liệu ngoài 2021–2025')
        for column in ('period_end', 'evidence_date'):
            if column in frame:
                dates = pd.to_datetime(frame[column], utc=True, format='ISO8601', errors='raise')
                if dates.isna().any() or not dates.dt.year.between(2021, 2025).all():
                    raise ValueError(f'{name}: ngày ngoài kỳ nghiên cứu')
        if 'is_complete' in frame:
            if not frame.is_complete.isin([True, False]).all():
                raise ValueError(f'{name}: is_complete phải là boolean')
            if (frame.is_complete & frame.value.isna()).any() or (~frame.is_complete & frame.value.notna()).any():
                raise ValueError(f'{name}: value không nhất quán với is_complete')
        if 'observed_days' in frame:
            if (frame.observed_days > frame.expected_days).any():
                raise ValueError(f'{name}: observed_days vượt expected_days')
            if ((frame.observed_days == frame.expected_days) != frame.is_complete).any():
                raise ValueError(f'{name}: độ phủ không nhất quán')
        if name.startswith(('network-', 'tvl-')) or name == 'marketcap-year-end':
            keys = ['network', 'period_end'] + (['metric'] if 'metric' in frame else [])
            if frame.duplicated(keys).any():
                raise ValueError(f'{name}: trùng khóa kỳ/mạng/chỉ tiêu')

    def select(self, name, years=None, networks=None):
        frame = self.tables[name].copy()
        year = 'year' if 'year' in frame else 'data_year' if 'data_year' in frame else None
        if year and years is not None:
            frame = frame[frame[year].isin(years)]
        if 'network' in frame and networks is not None:
            frame = frame[frame.network.isin(networks)]
        return frame

    def document(self, name):
        if name not in DOCUMENTS:
            return None
        path = self.root / 'reports' / name
        return path if path.is_file() else None

    def figure(self, name):
        if name not in FIGURES:
            return None
        path = self.root / 'outputs/figures' / name
        return path if path.is_file() else None
