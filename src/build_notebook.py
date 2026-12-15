"""Tạo notebook phân tích; chạy bằng execute_notebook.py để có bằng chứng kernel mới."""
import nbformat as nbf
from config import ROOT


def main():
    md=nbf.v4.new_markdown_cell;code=nbf.v4.new_code_cell
    cells=[md('''# Blockchain và tài sản số, 2021–2025

Notebook phân tích tiếng Việt theo Q01–Q07, C01–C08. Dữ liệu lịch sử truy xuất 15/12/2026;
chỉ đại diện các mạng/danh mục/mẫu đã chọn, không phải toàn bộ thị trường.
[Báo cáo theo bảy bước](../reports/final-report.md) · [Độ phủ](../reports/data-coverage.md) ·
[Nguồn và bảng bằng chứng](../reports/evidence-tables.md).

Chạy từ kernel mới với `.venv`. Notebook tái tạo bảng/hình từ CSV sạch cục bộ, không tải mạng,
không đọc `.env`. Bộ dữ liệu gốc chỉ cần khi muốn kiểm tra lại bước làm sạch.'''),
    code('''from pathlib import Path
import sys, socket, json
import pandas as pd
from IPython.display import display, Markdown, Image
ROOT = Path.cwd()
if not (ROOT / 'src').is_dir():
    ROOT = ROOT.parent
assert (ROOT / 'src' / 'prepare.py').is_file()
assert sys.prefix != sys.base_prefix, 'Run the notebook with the project virtual environment'
sys.path.insert(0, str(ROOT / 'src'))
# Chặn kết nối ngoài máy trong chính kernel phân tích; loopback giữ kênh Jupyter hoạt động.
network_attempts = []
original_connect = socket.socket.connect
original_connect_ex = socket.socket.connect_ex
def offline_connect(self, address):
    host = address[0] if isinstance(address, tuple) else ''
    if host not in ('127.0.0.1', '::1', 'localhost'):
        network_attempts.append(str(host))
        raise RuntimeError('External network disabled during analysis')
    return original_connect(self, address)
def offline_connect_ex(self, address):
    host = address[0] if isinstance(address, tuple) else ''
    if host not in ('127.0.0.1', '::1', 'localhost'):
        network_attempts.append(str(host))
        raise RuntimeError('External network disabled during analysis')
    return original_connect_ex(self, address)
socket.socket.connect = offline_connect
socket.socket.connect_ex = offline_connect_ex
from prepare import main as prepare_data
from validate_preparation import main as validate_preparation
from visualize import main as visualize, number
from build_report import main as write_report
print('Python:', sys.version.split()[0])
print('Interpreter:', sys.executable)
'''),
    md('''## Phương pháp và tái tạo cục bộ

Tổng lưu lượng chỉ công bố khi đủ ngày; giữ tổng phần quan sát riêng. Snapshot TVL/vốn hóa
dùng đúng ngày cuối kỳ (ngày nguồn, 00:00 UTC). Năm nhuận giữ đủ 366 ngày.
Các trường hợp thiếu ngày, thiếu cả kỳ, 0 thật, mẫu số 0 và dự án đa mạng được kiểm tra riêng trong bộ nhớ.'''),
    code('''prepare_data()
validate_preparation()
visualize()
write_report()
DATA = ROOT / 'data' / 'processed'
def read(name):
    return pd.read_csv(DATA / (name + '.csv'))
def show_figure(code):
    paths = list((ROOT / 'outputs' / 'figures').glob(code + '-*.png'))
    assert len(paths) == 1
    display(Image(filename=str(paths[0]), width=1050))
project = read('project-summary')
network = read('network-yearly')
tvl = read('tvl-year-end')
adoption = read('adoption-summary')
'''),
    md('''## 1 — Quy mô dự án và lĩnh vực (Q01–Q02)

C01 tách số mới duyệt, tổng đang theo dõi xấp xỉ và kỳ thiếu. C02 chỉ cơ cấu mẫu mới duyệt,
khác cơ cấu tổng danh mục và tỷ lệ doanh nghiệp áp dụng. Năm 2022 là YTD, không tính tăng trưởng
so với năm đầy đủ; không suy ngược danh mục 2026 thành lịch sử.'''),
    code('''display(project[['year','metric','category_original','value','unit','denominator','qualifier','source_id']])
show_figure('C01')
show_figure('C02')'''),
    md('''## 2 — Hoạt động giao dịch (Q03–Q04)

BTC/ETH là hai mạng đại diện trong phân tích này. TxCnt BTC loại coinbase; TxCnt ETH chưa tách
giao dịch lỗi. Số giao dịch khác số người dùng, số thanh toán hoặc số lần gọi Smart Contract.'''),
    code('''transactions = network[network.metric.eq('N01')]
display(transactions[['network','year','value','growth_yoy_pct','observed_days','expected_days','is_complete','source_id']])
for entity in ['Bitcoin','Ethereum']:
    row = transactions[transactions.network.eq(entity) & transactions.year.eq(2025)].iloc[0]
    display(Markdown(f"**{entity} 2025:** {number(row.value/1e6,3)} triệu giao dịch; thay đổi {number(row.growth_yoy_pct,1)}% so với 2024."))
show_figure('C03')'''),
    md('''### Giá trị chuyển tài sản gốc vẫn thiếu

Không có trường giá trị chuyển trong CSV Community, probe metric công khai cho thấy thiếu quyền.
Không dùng TVL, giá USD, dòng vào sàn hoặc volume sàn thay thế. Toàn kỳ thiếu phải giữ NaN.'''),
    code('''transfer = network[network.metric.eq('N02')]
assert transfer.value.isna().all() and transfer.observed_total.isna().all()
display(transfer[['network','year','value','observed_days','expected_days','missing_reason']])
show_figure('C04')'''),
    md('''## 3 — Quy mô DeFi của bốn mạng (Q05)

Snapshot TVL là giá trị tài sản khóa, không phải tổng giá trị chuyển trong kỳ. C05 giữ hai mốc
tháng Solana đầu 2021 thiếu; C06 chỉ tỷ trọng trong Ethereum, BNB Smart Chain, Solana và Polygon PoS.
Endpoint loại liquid staking/double counted theo tài liệu nguồn; không suy thành thị phần toàn cầu.'''),
    code('''latest = tvl[tvl.year.eq(2025)].sort_values('value', ascending=False)
display(latest[['network','snapshot_date','observed_at','value','share_selected_pct','growth_yoy_pct','source_id']])
assert abs(latest.share_selected_pct.sum()-100) < 1e-8
show_figure('C05')
show_figure('C06')'''),
    md('''## 4 — Chức năng Smart Contract (Q06)

Bốn ví dụ có ngày trong kỳ minh họa hoán đổi, cho vay, stablecoin và quản trị. Không đếm số ví dụ
thành mức phổ biến. Changelog mô tả mốc lịch sử, chưa chứng minh trạng thái hiện tại; mạng GHO
giữ chưa xác định theo entry dẫn. Hai nhóm NFT/chuỗi cung ứng chưa có ví dụ đủ bằng chứng trong mẫu.'''),
    code('''cases = read('smart-contract-cases')
display(cases[['project','function_group','network','evidence_date','mechanism','source_id','companion_source_id']])
show_figure('C07')'''),
    md('''## 5 — Doanh nghiệp áp dụng (Q07)

Ba ngành chưa đủ dữ liệu để xác định tỷ lệ so sánh. Bằng chứng Economist là mẫu trade operations
đa ngành, N toàn khảo sát 3.500, không phải mẫu số riêng logistics. Không biến dự định thành đang vận hành.'''),
    code('''context = adoption[adoption.comparison_status.eq('context_only_not_sector_rate')]
display(context[['survey','publication_year','data_year','sector','state_original','percentage','sample_n','question_sample_n','source_id']])
gaps = adoption[adoption.status.eq('missing')]
assert len(gaps) == 15 and gaps.percentage.isna().all()
assert not adoption.eligible_for_sector_comparison.any()
show_figure('C08')'''),
    md('''## Giới hạn và truy xuất

Chưa xác định được xu hướng toàn bộ dự án toàn cầu, giá trị chuyển USD hay xếp hạng tỷ lệ
doanh nghiệp của ba ngành. Không kết luận nguyên nhân từ tương quan hoặc đưa số 0 vào phần thiếu.
Nguồn, câu hỏi, mẫu số và phương pháp theo từng chỉ tiêu tại [từ điển](../reports/metric-dictionary.md).

Phần báo cáo Markdown dùng sổ con số `reports/report-claims.json`, có source_id và bộ lọc bảng để
kiểm tra nhận xét. Bộ hình đã mở rà trực quan tại [figure-review](../reports/figure-review.md).'''),
    code('''assert not network_attempts, network_attempts
assert json.loads((ROOT/'reports/preparation-validation.json').read_text())['result'] == 'PASS'
manifest = json.loads((ROOT/'reports/figure-manifest.json').read_text())
assert {row['code'] for row in manifest['figures']} == {f'C{i:02}' for i in range(1,9)}
print('PASS: fresh kernel, local data only, no external network attempts; C01–C08 complete.')''')]
    notebook=nbf.v4.new_notebook(cells=cells,metadata=dict(kernelspec=dict(display_name='Python (project .venv)',language='python',name='python3'),
        language_info=dict(name='python',version='3.12.5')))
    path=ROOT/'notebooks/blockchain-analysis.ipynb';path.parent.mkdir(parents=True,exist_ok=True)
    nbf.write(notebook,path)
    print(f'Created notebook with {len(cells)} cells; not yet executed.')


if __name__=='__main__': main()
