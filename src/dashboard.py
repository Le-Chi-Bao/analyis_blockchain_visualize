"""Vietnamese Gradio dashboard. Run: python src/dashboard.py."""
import base64
import hashlib
import os
import re
import tempfile
from pathlib import Path

os.environ.setdefault('GRADIO_ANALYTICS_ENABLED', 'False')
import gradio as gr
import pandas as pd

from dashboard_data import Snapshot, DOCUMENTS, FIGURES
from dashboard_charts import NETWORKS, DEFI, sectors, transactions, tvl_history, tvl_comparison

YEARS = [2021, 2022, 2023, 2024, 2025]
EXPORTS = Path(tempfile.gettempdir()) / 'blockchain-dashboard-exports'
NOTICE = ('Dữ liệu thiếu được giữ trống; “chưa đủ dữ liệu” không có nghĩa là 0. '
          'BTC/ETH và bốn mạng DeFi chỉ đại diện mẫu được chọn. Ngày theo UTC, tiền tệ USD.')
CSS = '.gradio-container {max-width: 1440px !important} .hero {padding:24px;border-radius:16px;background:#16324f;color:white} .hero h1,.hero p {color:white!important} footer {display:none!important}'


def export_csv(frame):
    EXPORTS.mkdir(parents=True, exist_ok=True)
    payload = frame.to_csv(index=False).encode('utf-8-sig')
    path = EXPORTS / (hashlib.sha256(payload).hexdigest() + '.csv')
    if not path.exists():
        path.write_bytes(payload)
    return str(path)


def display(frame):
    priority = ['year', 'data_year', 'period_end', 'network', 'metric', 'value', 'unit',
                'share_selected_pct', 'percentage', 'category_normalized', 'denominator',
                'project', 'function_group', 'evidence_date', 'sector', 'state_original',
                'observed_days', 'expected_days', 'qualifier', 'missing_reason',
                'comparison_status', 'source_id', 'url', 'retrieved_at']
    columns = [name for name in priority if name in frame]
    columns += [name for name in frame if name not in columns]
    ordered = frame[columns]
    return ordered.astype(object).where(ordered.notna(), 'Chưa đủ dữ liệu')


def render_document(snapshot, name):
    path = snapshot.document(name)
    if path is None:
        return 'Chưa có tài liệu này. Hãy mount thư mục reports để đọc báo cáo.'
    text = path.read_text(encoding='utf-8-sig')

    def image(match):
        label, target = match.groups()
        filename = target.removeprefix('../outputs/figures/')
        asset = snapshot.figure(filename) if target.startswith('../outputs/figures/') else None
        if asset is None:
            return f'**{label}** — Chưa có hình trong volume outputs/figures.'
        encoded = base64.b64encode(asset.read_bytes()).decode('ascii')
        return f'![{label}](data:image/png;base64,{encoded})'

    text = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', image, text)

    def link(match):
        label, target = match.groups()
        if target.startswith(('https://', 'http://', '#')):
            return match.group(0)
        if target in DOCUMENTS:
            return f'{label} (chọn `{target}` trong danh sách tài liệu bên trên)'
        if target == '../data/processed/source-registry.csv':
            return f'{label} (xem mục Tra cứu dữ liệu và nguồn)'
        return f'{label} (`{target}`; xem trong repo nghiên cứu)'

    return re.sub(r'(?<!!)\[([^\]]*)\]\(([^)]+)\)', link, text)


def table_download(frame, label='Dữ liệu và bằng chứng'):
    table = gr.Dataframe(display(frame), label=label, interactive=False, wrap=True)
    download = gr.DownloadButton('Tải CSV đang xem', value=export_csv(frame))
    return table, download


def build_app(snapshot=None):
    snapshot = snapshot or Snapshot()
    with gr.Blocks(title='Blockchain và tài sản số · 2021–2025', analytics_enabled=False) as app:
        gr.HTML('<div class="hero"><h1>Blockchain &amp; tài sản số</h1><p>Khám phá bằng chứng toàn cầu · 2021–2025 · Báo cáo Trực quan hóa dữ liệu</p></div>')
        gr.Markdown(NOTICE)
        with gr.Tab('Tổng quan'):
            gr.Markdown('## Từ quy mô dự án đến ứng dụng doanh nghiệp\n'
                        'Khám phá tám hình/bảng C01–C08 qua các tab. Biểu đồ có thể rê chuột, phóng to và bật/tắt chuỗi. '
                        'Bảng giữ nguyên tên cột và mã nguồn để đối soát với nghiên cứu.\n\n'
                        '**Các khoảng thiếu đã biết:** giá trị chuyển tài sản N02; TVL Solana đầu 2021; '
                        'chuỗi số dự án; tỷ lệ áp dụng riêng của tài chính, logistics và chuỗi cung ứng.\n\n'
                        '**Nguồn:** Coin Metrics, DefiLlama, DappRadar, Economist Impact/DP World, Uniswap và Aave. '
                        'Xem URL, thời điểm truy xuất và điều kiện sử dụng tại tab nguồn.\n\n'
                        'Dữ liệu được đọc một lần khi khởi động. Sau khi thay snapshot qua volume, khởi động lại container. '
                        'Báo cáo/hình gốc mô tả snapshot nghiên cứu, không thay đổi theo bộ lọc dashboard.')
            status = pd.DataFrame({'Bảng': list(snapshot.tables), 'Số dòng': [len(x) for x in snapshot.tables.values()]})
            gr.Dataframe(status, interactive=False, label='Bộ dữ liệu đã nạp')
        with gr.Tab('Dự án'):
            gr.Markdown('## C01 · Quy mô dự án và C02 · Lĩnh vực\n'
                        'Số dApp mới duyệt khác tổng đang theo dõi. 2022 là YTD đến 21/12; '
                        'mẫu và phân loại có thể đổi theo năm. P01 chỉ là bằng chứng văn bản gần 13.000. '
                        'C02 không phải tỷ lệ doanh nghiệp áp dụng và không cộng phần còn lại thành 100%.')
            years = gr.CheckboxGroup(YEARS, value=YEARS, label='Năm dự án')
            frame = snapshot.tables['project-summary']
            plot = gr.Plot(sectors(frame), label='C02')
            table, download = table_download(frame, 'C01/C02 · Quan sát và giới hạn của nguồn')

            def projects_update(selected):
                part = snapshot.select('project-summary', years=selected)
                return sectors(part), display(part), export_csv(part)

            years.change(projects_update, years, [plot, table, download], api_name='projects')
        with gr.Tab('Hoạt động mạng'):
            gr.Markdown('## C03 · Số giao dịch và C04 · Giá trị chuyển tài sản\n'
                        'Nguồn Coin Metrics. BTC loại coinbase; TxCnt ETH chưa tách giao dịch lỗi; không gồm L2. '
                        'Chỉ công bố tổng kỳ đủ ngày. N02 thiếu quyền/trường dữ liệu; không thay bằng giá, TVL hay volume sàn.')
            with gr.Row():
                ny = gr.CheckboxGroup(YEARS, value=YEARS, label='Năm giao dịch')
                nn = gr.CheckboxGroup(NETWORKS, value=NETWORKS, label='Mạng giao dịch')
                freq = gr.Radio(['Tháng', 'Năm'], value='Tháng', label='Tổng theo kỳ')
            frame = snapshot.tables['network-monthly']
            plot = gr.Plot(transactions(frame))
            table, download = table_download(frame[frame.metric == 'N01'], 'C03 · Tổng giao dịch, độ phủ và nguồn')
            gr.Markdown('### C04 · Bằng chứng thiếu giá trị chuyển (USD)\nCác ô trống dưới đây không phải 0 USD.')
            missing_table, missing_download = table_download(frame[frame.metric == 'N02'], 'C04 · Giá trị chuyển tài sản')

            def network_update(selected_years, names, frequency):
                part = snapshot.select('network-monthly' if frequency == 'Tháng' else 'network-yearly', selected_years, names)
                n01, n02 = part[part.metric == 'N01'], part[part.metric == 'N02']
                return transactions(part), display(n01), export_csv(n01), display(n02), export_csv(n02)

            for control in (ny, nn, freq):
                control.change(network_update, [ny, nn, freq], [plot, table, download, missing_table, missing_download],
                               api_name='network' if control is freq else False)
        with gr.Tab('DeFi'):
            gr.Markdown('## C05 · Lịch sử TVL và C06 · So sánh cuối năm\n'
                        'Nguồn DefiLlama historicalChainTvl; snapshot gắn ngày cuối kỳ lúc 00:00 UTC. '
                        'Loại liquid staking/double counted theo endpoint. TVL là giá trị khóa tại thời điểm, không phải dòng tiền. '
                        'Solana thiếu mốc cuối tháng 01–02/2021. Tỷ trọng C06 luôn trong đủ bốn mạng, độc lập lựa chọn C05.')
            dy = gr.CheckboxGroup(YEARS, value=YEARS, label='Năm lịch sử TVL')
            dn = gr.CheckboxGroup(DEFI, value=DEFI, label='Mạng lịch sử TVL')
            frame = snapshot.tables['tvl-monthly']
            plot = gr.Plot(tvl_history(frame))
            table, download = table_download(frame, 'C05 · Snapshot TVL cuối tháng')

            def defi_update(selected_years, names):
                part = snapshot.select('tvl-monthly', selected_years, names)
                return tvl_history(part), display(part), export_csv(part)

            for control in (dy, dn):
                control.change(defi_update, [dy, dn], [plot, table, download], api_name='defi' if control is dn else False)
            end_year = gr.Dropdown(YEARS, value=2025, label='C06 · Năm so sánh (đủ bốn mạng)')
            figure, comparison = tvl_comparison(snapshot.tables['tvl-year-end'], 2025)
            end_plot = gr.Plot(figure)
            end_table, end_download = table_download(comparison, 'C06 · TVL và tỷ trọng trong nhóm')

            def comparison_update(year):
                figure, part = tvl_comparison(snapshot.tables['tvl-year-end'], year)
                return figure, display(part), export_csv(part)

            end_year.change(comparison_update, end_year, [end_plot, end_table, end_download], api_name='comparison')
        with gr.Tab('Smart Contract'):
            gr.Markdown('## C07 · Chức năng và bằng chứng triển khai\n'
                        'Bốn ví dụ lịch sử trong kỳ; không khẳng định trạng thái vận hành hiện tại hoặc đo mức phổ biến. '
                        'Nhóm tài sản số/NFT và truy xuất chuỗi cung ứng chưa có ví dụ đủ bằng chứng trong mẫu. '
                        'Mạng của GHO chưa được xác minh theo entry dẫn. Hoán đổi, cho vay, stablecoin và quản trị DAO là các nhóm đã có ví dụ.')
            table_download(snapshot.tables['smart-contract-cases'], 'C07 · Ví dụ, cơ chế và nguồn')
        with gr.Tab('Doanh nghiệp'):
            gr.Markdown('## C08 · Bằng chứng áp dụng Blockchain\n'
                        '**Tài chính, logistics, chuỗi cung ứng:** chưa đủ dữ liệu để xác định tỷ lệ hoặc xếp hạng. '
                        'Bốn trạng thái khảo sát Economist Impact/DP World chỉ là bối cảnh đa ngành. '
                        'N toàn khảo sát = 3.500; N câu hỏi/ngành và thời gian thực địa chưa rõ. '
                        'Không cộng dự định dùng thành đang dùng, không suy toàn bộ doanh nghiệp toàn cầu.')
            table_download(snapshot.tables['adoption-summary'], 'C08 · Tách mẫu đa ngành và khoảng thiếu ngành–năm')
        with gr.Tab('Báo cáo'):
            gr.Markdown('## Báo cáo và phương pháp\nChọn tài liệu để đọc. Các hình dưới đây là hình chính thức của snapshot nghiên cứu.')
            document = gr.Dropdown(list(DOCUMENTS), value='final-report.md', label='Tài liệu nghiên cứu')
            body = gr.Markdown(render_document(snapshot, 'final-report.md'), sanitize_html=True)
            document.change(lambda name: render_document(snapshot, name), document, body, api_name='document')
            with gr.Accordion('Bộ hình chính thức C01–C08', open=False):
                for filename in FIGURES:
                    asset = snapshot.figure(filename)
                    if asset:
                        gr.Image(str(asset), label=filename, interactive=False, type='filepath')
                    else:
                        gr.Markdown(f'**{filename}**: chưa có hình trong volume.')
        with gr.Tab('Tra cứu dữ liệu và nguồn'):
            gr.Markdown('## Dữ liệu phân tích và danh mục nguồn\n'
                        'Tra `source_id` từ bảng đang xem sang danh mục nguồn để biết URL, kỳ, phương pháp và điều kiện sử dụng. '
                        'Coin Metrics Community: CC BY-NC 4.0; giữ điều kiện riêng của các nguồn còn lại. '
                        'Raw được lưu riêng ở máy nghiên cứu, không được phục vụ qua dashboard.')
            choice = gr.Dropdown(list(snapshot.tables), value='source-registry', label='Bảng phân tích')
            table, download = table_download(snapshot.tables['source-registry'])

            def explore(name):
                part = snapshot.tables[name]
                return display(part), export_csv(part)

            choice.change(explore, choice, [table, download], api_name='table')
    return app


def main():
    try:
        snapshot = Snapshot()
    except (ValueError, OSError) as exc:
        raise SystemExit(f'Không thể mở dashboard: {exc}') from exc
    allowed = [str(snapshot.figure(name).resolve()) for name in FIGURES if snapshot.figure(name)]
    build_app(snapshot).launch(server_name=os.getenv('GRADIO_SERVER_NAME', '127.0.0.1'),
                               server_port=int(os.getenv('GRADIO_SERVER_PORT', '7860')),
                               share=False, inbrowser=False, allowed_paths=allowed,
                               blocked_paths=[str(snapshot.root / 'data/raw'), str(snapshot.root / '.env')],
                               theme=gr.themes.Soft(primary_hue='blue'), css=CSS,
                               footer_links=[], ssr_mode=False)


if __name__ == '__main__':
    main()
