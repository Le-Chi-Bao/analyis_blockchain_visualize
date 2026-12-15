"""Verify research semantics, filtering, input failures and UI callbacks."""
import sys
import json
from pathlib import Path
import shutil

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from dashboard_data import Snapshot, ROOT
from dashboard_charts import transactions, sectors, tvl_history, tvl_comparison
from dashboard import build_app, export_csv, render_document


@pytest.fixture(scope='module')
def snapshot():
    return Snapshot(ROOT)


def test_filter_empty_is_empty(snapshot):
    assert snapshot.select('network-monthly', [], []).empty
    assert not transactions(snapshot.select('network-monthly', [], [])).data
    assert not sectors(snapshot.select('project-summary', [])).data


def test_network_values_and_shared_scale(snapshot):
    frame = snapshot.select('network-monthly', [2024], ['Bitcoin', 'Ethereum'])
    fig = transactions(frame)
    for trace in fig.data:
        expected = frame[(frame.network == trace.name) & (frame.metric == 'N01')].sort_values('period_end')
        assert list(trace.y) == list(expected.value / 1e6)
    assert fig.layout.yaxis.range == fig.layout.yaxis2.range
    year = snapshot.select('network-yearly', [2024])
    assert set(year.expected_days) == {366}
    assert year[year.metric == 'N02'].value.isna().all()


def test_tvl_missing_not_connected(snapshot):
    frame = snapshot.select('tvl-monthly', [2021], ['Solana'])
    trace = tvl_history(frame).data[0]
    assert pd.isna(trace.y[0]) and pd.isna(trace.y[1])
    assert not trace.connectgaps
    assert len(trace.x) == 12


def test_disjoint_years_do_not_bridge(snapshot):
    network = transactions(snapshot.select('network-monthly', [2021, 2023], ['Bitcoin'])).data[0]
    assert len(network.x) == 36
    assert all(pd.isna(value) for value in network.y[12:24])
    tvl = tvl_history(snapshot.select('tvl-monthly', [2021, 2023], ['Ethereum'])).data[0]
    assert all(pd.isna(value) for value in tvl.y[12:24])


def test_tvl_share_requires_four(snapshot):
    frame = snapshot.tables['tvl-year-end']
    _, data = tvl_comparison(frame, 2025)
    assert data.share_selected_pct.sum() == pytest.approx(100)
    assert list(data.share_selected_pct) == pytest.approx(list(data.value / data.value.sum() * 100))
    _, incomplete = tvl_comparison(frame[frame.network != 'Solana'], 2025)
    assert incomplete.share_selected_pct.isna().all()


def test_project_samples_separated(snapshot):
    fig = sectors(snapshot.tables['project-summary'])
    assert len(fig.data) == 3
    assert 'YTD' in fig.layout.annotations[0].text
    frame = snapshot.tables['project-summary']
    assert frame[(frame.year == 2022) & (frame.metric == 'P02_total_ytd')].value.iloc[0] == 7127


def test_survey_missing_and_context_preserved(snapshot):
    frame = snapshot.tables['adoption-summary']
    assert frame[frame.comparison_status == 'missing_sector_year'].percentage.isna().all()
    assert len(frame[frame.comparison_status == 'context_only_not_sector_rate']) == 4


def test_export_round_trip(snapshot):
    frame = snapshot.select('network-yearly', [2024])
    exported = pd.read_csv(export_csv(frame))
    pd.testing.assert_frame_equal(frame.reset_index(drop=True), exported)
    assert exported[exported.metric == 'N02'].value.isna().all()


def test_report_links_allowlist(snapshot, tmp_path):
    report = render_document(snapshot, 'final-report.md')
    assert 'data:image/png;base64,' in report
    assert '](../' not in report
    assert snapshot.document('../.env') is None
    assert snapshot.figure('../.env') is None
    assert 'Chưa có tài liệu' in render_document(Snapshot.__new__(Snapshot), '../.env')


@pytest.mark.parametrize('corruption', ['missing_file', 'missing_column', 'bad_number', 'unknown_source', 'duplicate', 'bad_coverage'])
def test_bad_snapshot_rejected(tmp_path, corruption):
    target = tmp_path / 'data/processed'
    shutil.copytree(ROOT / 'data/processed', target)
    path = target / 'network-monthly.csv'
    frame = pd.read_csv(path)
    if corruption == 'missing_file':
        path.unlink()
    else:
        if corruption == 'missing_column':
            frame = frame.drop(columns=['value'])
        elif corruption == 'bad_number':
            frame.loc[0, 'value'] = -1
        elif corruption == 'unknown_source':
            frame.loc[0, 'source_id'] = 'unknown'
        elif corruption == 'duplicate':
            frame = pd.concat([frame, frame.iloc[[0]]])
        else:
            frame.loc[0, 'observed_days'] = 0
        frame.to_csv(path, index=False)
    with pytest.raises(ValueError):
        Snapshot(tmp_path)


def test_optional_reports_and_figures(snapshot, tmp_path):
    shutil.copytree(ROOT / 'data/processed', tmp_path / 'data/processed')
    other = Snapshot(tmp_path)
    assert other.figure('C01-project-evidence.png') is None
    assert 'Chưa có tài liệu' in render_document(other, 'final-report.md')
    app = build_app(other)
    assert 'Chưa có tài liệu' in json.dumps(app.config, ensure_ascii=False)


def test_ui_builds(snapshot):
    app = build_app(snapshot)
    assert app.config['title'] == 'Blockchain và tài sản số · 2021–2025'
