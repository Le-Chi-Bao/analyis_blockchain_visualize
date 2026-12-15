"""Viết báo cáo tiếng Việt từ bảng cục bộ, kèm sổ truy xuất con số."""
import hashlib
import json
from datetime import datetime, timezone
import pandas as pd
from config import ROOT
from visualize import number, markdown_table

DATA=ROOT/'data/processed'


def main():
    network=pd.read_csv(DATA/'network-yearly.csv')
    tvl=pd.read_csv(DATA/'tvl-year-end.csv')
    monthly=pd.read_csv(DATA/'tvl-monthly.csv')
    project=pd.read_csv(DATA/'project-summary.csv')
    adoption=pd.read_csv(DATA/'adoption-summary.csv')
    cases=pd.read_csv(DATA/'smart-contract-cases.csv')
    registry=pd.read_csv(DATA/'source-registry.csv',keep_default_na=False).set_index('source_id')
    claims=[]
    def claim(code,value,unit,sids,table,selector,column,method='reported or source-derived as documented'):
        claims.append(dict(claim_id=code,value=float(value),unit=unit,source_ids=sids,table=table,
            selector=selector,column=column,method=method))
        return value
    def source_link(sid,label='Nguồn gốc'):
        url=registry.loc[sid,'url']
        return f'[{label}]({url})' if url.startswith('https://') else f'`{sid}` (bảng trích, xem registry)'
    years=[]
    for year in range(2021,2026):
        fields=[str(year)]
        for entity in ['Bitcoin','Ethereum']:
            row=network[(network.network==entity)&(network.metric=='N01')&(network.year==year)].iloc[0]
            claim(f'tx_{entity}_{year}',row.value,'transactions',row.source_id,'network-yearly',
                dict(network=entity,metric='N01',year=year),'value')
            fields.append(number(row.value))
            fields.append('—' if pd.isna(row.growth_yoy_pct) else number(row.growth_yoy_pct,1)+'%')
            if pd.notna(row.growth_yoy_pct):
                claim(f'tx_growth_{entity}_{year}',row.growth_yoy_pct,'percent',row.source_id,'network-yearly',
                    dict(network=entity,metric='N01',year=year),'growth_yoy_pct','adjacent complete years; positive baseline')
        years.append(fields)
    bitcoin=network[(network.network=='Bitcoin')&(network.metric=='N01')&(network.year==2025)].iloc[0]
    ether=network[(network.network=='Ethereum')&(network.metric=='N01')&(network.year==2025)].iloc[0]
    end=tvl[tvl.year==2025].sort_values('value',ascending=False)
    tvl_rows=[]
    for _,row in end.iterrows():
        for col,unit in [('value','USD'),('share_selected_pct','percent')]:
            claim(f'tvl_{col}_{row.network}_2025',row[col],unit,row.source_id,'tvl-year-end',dict(network=row.network,year=2025),col)
        claim(f'tvl_growth_{row.network}_2025',row.growth_yoy_pct,'percent',row.source_id,'tvl-year-end',
            dict(network=row.network,year=2025),'growth_yoy_pct','adjacent valid year-end snapshots; positive baseline')
        tvl_rows.append([row.network,number(row.value/1e9,3),number(row.share_selected_pct,2)+'%',number(row.growth_yoy_pct,1)+'%',source_link(row.source_id)])
    yearly_tvl=[]
    for year in range(2021,2026):
        row=[str(year)]
        for entity in ['Ethereum','BNB Smart Chain','Solana','Polygon PoS']:
            r=tvl[(tvl.year==year)&(tvl.network==entity)].iloc[0]
            claim(f'tvl_end_{entity}_{year}',r.value,'USD',r.source_id,'tvl-year-end',dict(network=entity,year=year),'value')
            row.append(number(r.value/1e9,3))
        yearly_tvl.append(row)
    ethereum_peak=monthly[(monthly.network=='Ethereum')&monthly.value.notna()].sort_values('value').iloc[-1]
    claim('ethereum_monthly_peak',ethereum_peak.value,'USD',ethereum_peak.source_id,'tvl-monthly',
        dict(network='Ethereum',period_end=ethereum_peak.period_end),'value','maximum observed month-end snapshot in study period')
    p2022=project[project.metric=='P02_total_ytd'].iloc[0]
    p2023=project[(project.year==2023)&(project.metric=='P02')].iloc[0]
    p2024=project[(project.year==2024)&(project.metric=='P02')].iloc[0]
    for row in [p2022,p2023,p2024]:
        claim(f'approved_{row.year}',row.value,'dapps',row.source_id,'project-summary',
            dict(year=int(row.year),metric=row.metric),'value',row.aggregation)
    sectors=project[project.metric=='P04_approved']
    sector_rows=[]
    category={'defi':'DeFi','gaming':'Trò chơi','nft_collections':'Bộ sưu tập NFT'}
    for _,r in sectors.iterrows():
        claim(f'sector_{r.year}_{r.category_normalized}',r.value,'percent',r.source_id,'project-summary',
            dict(year=int(r.year),metric='P04_approved',category_normalized=r.category_normalized),'value')
        claim(f'sector_denominator_{r.year}_{r.category_normalized}',r.denominator,'dapps',r.source_id,'project-summary',
            dict(year=int(r.year),metric='P04_approved',category_normalized=r.category_normalized),'denominator',r.denominator_method)
        sector_rows.append([str(r.year)+(' YTD' if r.year==2022 else ''),category[r.category_normalized],number(r.value,1)+'%',number(r.denominator)])
    context=adoption[adoption.comparison_status=='context_only_not_sector_rate']
    state_names={'operating_before_2023':'Đã dùng trước 2023','started_using_2023':'Bắt đầu dùng trong 2023',
        'planned_2024':'Chưa dùng, dự định dùng 2024','not_using_or_planning':'Không dùng, không dự định trong năm tiếp theo'}
    context_rows=[]
    for _,r in context.iterrows():
        claim('survey_'+r.state_normalized,r.percentage,'percent',r.source_id,'adoption-summary',
            dict(comparison_status='context_only_not_sector_rate',state_normalized=r.state_normalized),'percentage')
        context_rows.append([state_names[r.state_normalized],number(r.percentage,1)+'%','Đa ngành; không thay tỷ lệ từng ngành'])
    claim('survey_total_sample',context.iloc[0].sample_n,'respondents',context.iloc[0].source_id,'adoption-summary',
        dict(comparison_status='context_only_not_sector_rate',state_normalized=context.iloc[0].state_normalized),'sample_n')
    case_descriptions={
        'exchange':'Hoán đổi tài sản qua pool AMM; cơ chế thanh khoản tập trung được giải thích trong bài thiết kế kèm thông báo triển khai.',
        'lending':'Thị trường thanh khoản cho ký gửi/vay có cơ chế kiểm soát rủi ro; phiên bản V3 nhấn mạnh hiệu quả vốn và quản lý rủi ro.',
        'stablecoin':'Mốc ra mắt stablecoin phi tập trung GHO; entry được dẫn chưa chỉ rõ mạng và không đo lượng thanh toán hay độ ổn định giá.',
        'governance':'Nâng cấp cơ chế quản trị, biểu quyết và đề xuất qua nhiều mạng; không đo số doanh nghiệp sử dụng.'}
    case_rows=[]
    for _,r in cases.iterrows():
        net='Chưa nêu trong entry dẫn' if r.network=='not specified in cited entry' else 'Nhiều mạng' if r.network=='multi-network' else r.network
        links=source_link(r.source_id)
        if pd.notna(r.companion_source_id): links+='; '+source_link(r.companion_source_id,'Cơ chế')
        case_rows.append([r.project,str(r.evidence_date)[:10],net,case_descriptions[r.function_group],links])
    recent_ethereum=end[end.network=='Ethereum'].iloc[0]
    source_btc=source_link(bitcoin.source_id,'Coin Metrics BTC')
    source_eth=source_link(ether.source_id,'Coin Metrics ETH')
    report=f'''# Blockchain và tài sản số toàn cầu, 2021–2025

Báo cáo môn Trực quan hóa dữ liệu · Python · Bản phân tích từ snapshot truy xuất ngày 15/12/2026.
Phạm vi tìm bằng chứng là toàn cầu; các mạng, danh mục và khảo sát dưới đây chỉ đại diện phần mẫu được chọn.
Dữ liệu lịch sử có thể chứa hồi tố của nguồn. Không kết luận quan hệ nhân quả hoặc đưa dự báo đầu tư.

## 01 — Phân tích vấn đề

Mục tiêu là mô tả sự phát triển qua bảy nội dung: quy mô dự án, lĩnh vực, số giao dịch,
giá trị chuyển tài sản gốc, nền tảng DeFi, chức năng Smart Contract và tỷ lệ doanh nghiệp áp dụng.
[Brief](research-brief.md) quy định Q01–Q07; [từ điển](metric-dictionary.md) chốt đơn vị và phép đo.

Hoạt động mạng dùng Bitcoin/Ethereum; DeFi dùng Ethereum, BNB Smart Chain, Solana và Polygon PoS.
Dự án theo phạm vi DappRadar, không đếm token thành dự án. TVL là giá trị khóa tại thời điểm,
khác giá trị chuyển trong kỳ. Cơ cấu dApp không phải tỷ lệ doanh nghiệp áp dụng Blockchain.

## 02 — Thu thập dữ liệu và ghi nguồn

{markdown_table(['Nhóm','Nguồn và kỳ','Độ phủ / giới hạn'],[
    ['Hoạt động mạng','Coin Metrics Community, dữ liệu ngày 2021–2025','TxCnt, giá và vốn hóa đủ 1.826 ngày/mạng; giá trị chuyển thiếu trường/quyền metric công khai'],
    ['DeFi','DefiLlama historicalChainTvl, 2021–2025','Ethereum/BSC/Polygon đủ kỳ; Solana từ 17/03/2021, thiếu 75 ngày đầu'],
    ['Dự án','DappRadar, các báo cáo 2021–2024 và index 2025','Số duyệt/cơ cấu một số kỳ; không có chuỗi ID hay snapshot tổng đầy đủ'],
    ['Doanh nghiệp','Economist Impact/DP World 2024; sàng lọc Deloitte/ifo','Một khảo sát đa ngành làm bối cảnh; chưa có tỷ lệ ngành đủ điều kiện so sánh'],
    ['Smart Contract','Thông báo Uniswap và thông báo/changelog Aave','Bốn ví dụ có mốc trong kỳ; không phải mẫu đại diện mức phổ biến']])}

[Danh mục nguồn](../data/processed/source-registry.csv) giữ URL, file gốc, timestamp truy cập,
SHA256, định nghĩa/điều kiện dùng và locator. [Độ phủ](data-coverage.md) ghi cả nguồn đã thử,
lý do loại và các phản hồi giới hạn. Bản gốc giữ nguyên ở máy; repo Git không chứa toàn văn
`data/raw/` vì chưa xác nhận quyền tái phân phối tất cả tài liệu bên thứ ba.
Coin Metrics Community ghi CC BY-NC 4.0; các nguồn còn lại giữ attribution và điều kiện riêng.

## 03 — Làm sạch dữ liệu

`src/clean.py` dùng input-selection cố định, lọc năm dương lịch UTC 2021–2025, kiểm tra
kiểu số, số âm/vô hạn, khóa trùng và nguồn. Mọi khoảng thiếu giữ trống kèm lý do; không nội suy,
điền 0 hoặc kéo snapshot gần nhất. Các nhãn mạng tách rõ BNB Smart Chain và Polygon PoS.

Năm bảng sạch có 14.608 dòng mạng, 7.304 dòng TVL, 11 quan sát dự án, 19 dòng bằng chứng
khảo sát và bốn ví dụ Smart Contract. Trong đó có 3.652 ô N02 thiếu, 75 ngày TVL Solana thiếu,
một tổng dự án xấp xỉ không nhập số chính xác, 15 ô ngành–năm thiếu và bốn trạng thái đa ngành
không dùng xếp hạng ngành. Không có ID dự án nên không giả lập `projects.csv`.
Sáu điểm biến động lớn được gắn cờ, giữ nguyên do chưa có bằng chứng sai số nguồn;
xem [nhật ký làm sạch](cleaning-log.md).

## 04 — Chọn loại biểu đồ

[Thiết kế](chart-spec.md) quy định C01–C08. C03 dùng hai ô cùng thang y; C05 đường TVL
cuối tháng; C06 thanh ngang cùng mốc. C02 tách mẫu mới duyệt theo từng kỳ.
C01/C04/C07/C08 dùng bảng bằng chứng khi không đủ điều kiện tạo chuỗi hay so sánh định lượng.
Không dùng trục kép, hình 3D hoặc biểu đồ tròn cho ba ngành chồng lấn.

## 05 — Công cụ và cách chạy

Môi trường đã thử: Python 3.12.5 trên Windows, pandas/NumPy/requests, Matplotlib/Seaborn,
Jupyter/nbformat/nbconvert và pypdf; phiên bản đầy đủ ở [requirements](../requirements.txt).
Font DejaVu Sans hỗ trợ tiếng Việt; hình nền trắng, màu mạng cố định và xuất 220 dpi.
[Hướng dẫn tái tạo](reproduction.md) tách tải mạng với các bước chạy hoàn toàn từ file cục bộ.
Notebook [blockchain-analysis.ipynb](../notebooks/blockchain-analysis.ipynb) dùng lại logic `src/`.

## 06 — Chuẩn bị bảng phân tích

N01/N02 được cộng từng ngày thành tháng/năm trong cùng mạng, metric, phương pháp và nguồn.
Mỗi kỳ có `observed_days`, `expected_days`, `is_complete`, `observed_total` và `value`.
`value` chỉ công bố khi đủ ngày; toàn kỳ thiếu có tổng trống, không bằng 0. Năm 2024 có 366 ngày.
Không nhân tổng năm với giá cuối năm để xấp xỉ giá trị chuyển USD.

TVL/vốn hóa lấy đúng snapshot gắn ngày cuối kỳ, timestamp nguồn 00:00 UTC; không cộng ngày.
Tăng trưởng theo năm chỉ khi hai năm liền nhau cùng định nghĩa, đủ điều kiện và mẫu số dương.
Tỷ trọng TVL = giá trị mạng / tổng bốn mạng × 100%, chỉ tính khi đủ cả bốn và tổng dương.
Khảo sát giữ tỷ lệ công bố theo từng trạng thái, không gộp mẫu hoặc suy số đếm từ phần trăm.
[Kiểm tra chuẩn bị](preparation-checks.md) ghi đối soát độc lập và trường hợp biên.

## 07 — Trực quan hóa, kết quả và giới hạn

### 7.1 — Quy mô dự án (Q01 / C01)

![C01 — Bằng chứng quy mô dự án](../outputs/figures/C01-project-evidence.png)

Trong báo cáo 2022, hai nhóm duyệt tay và máy cộng thành **{number(p2022.value)} dApp**;
đây là dẫn xuất YTD đến bài xuất bản 21/12/2022, chưa chứng minh đủ năm. DappRadar công bố
**{number(p2023.value)}** dApp mới được duyệt trong 2023 và **{number(p2024.value)}** trong 2024.
{source_link(p2022.source_id,'Bài 2022')}; {source_link(p2023.source_id,'bài 2023')}; {source_link(p2024.source_id,'bài 2024')}.

Bài 2022 còn ghi tổng đang theo dõi gần 13.000; chỉ giữ dạng xấp xỉ, không coi là mốc 31/12.
Các số mới duyệt, tổng danh mục và số ra mắt khác nghĩa; không nối thành một chuỗi tổng dự án
toàn cầu hoặc tính tăng trưởng khi phạm vi/YTD khác nhau. Các kỳ 2021/2025 và ngày ra mắt
chưa đủ bằng chứng trong bộ nguồn đã thu thập.

### 7.2 — Lĩnh vực ứng dụng (Q02 / C02)

![C02 — Lĩnh vực dApp mới duyệt](../outputs/figures/C02-approved-dapp-sectors.png)

{markdown_table(['Kỳ','Nhóm theo nguồn','Tỷ trọng mẫu mới duyệt','Mẫu số dApp'],sector_rows)}

Ví dụ trong mẫu mới duyệt 2024, Games và DeFi có tỷ trọng công bố khác nhau; đây là cơ cấu
nguồn duyệt dApp, không đo tỷ lệ doanh nghiệp hay cơ cấu toàn bộ dự án đang hoạt động.
Chỉ trình bày nhóm nguồn đã công bố, không điền phần dư hoặc nhân tỷ lệ đã làm tròn thành số đếm.
Nhãn/phạm vi thay đổi theo kỳ (2023 gồm NFT collections), chưa đủ cơ sở kết luận chuyển dịch
ngành cho toàn thị trường. Nguồn từng hàng tra ở [bảng bằng chứng](evidence-tables.md).

### 7.3 — Số giao dịch (Q03 / C03)

![C03 — Số giao dịch theo tháng](../outputs/figures/C03-network-transactions.png)

{markdown_table(['Năm','BTC: giao dịch','BTC: YoY','ETH: giao dịch','ETH: YoY'],years)}

Năm 2025, Bitcoin ghi nhận **{number(bitcoin.value/1e6,3)} triệu giao dịch**, thay đổi
**{number(bitcoin.growth_yoy_pct,1)}%** so với 2024. Ethereum ghi nhận
**{number(ether.value/1e6,3)} triệu**, thay đổi **{number(ether.growth_yoy_pct,1)}%**.
{source_btc}; {source_eth}. Tổng năm đều đủ ngày; BTC đạt mức cao nhất năm 2024 trong mẫu
năm nghiên cứu, còn ETH đạt mức cao nhất năm 2025. Khác biệt này mô tả hoạt động hai mạng,
chưa giải thích nguyên nhân hoặc chứng minh người dùng chuyển giữa hai mạng.

BTC loại coinbase, ETH TxCnt chưa tách giao dịch lỗi; một giao dịch không tương đương một người dùng,
một lần thanh toán hay một tương tác Smart Contract. Không bao gồm L2, không suy rộng toàn Blockchain.

### 7.4 — Giá trị chuyển tài sản gốc (Q04 / C04)

![C04 — Khoảng trống giá trị chuyển](../outputs/figures/C04-transfer-evidence.png)

Chưa đủ dữ liệu để xác định xu hướng N02 USD trong 2021–2025: hai CSV không có trường giá trị
chuyển và các probe Community cho metric gốc/USD đều nêu thiếu quyền. Giá USD đơn độc không
đủ quy đổi vì thiếu lượng tài sản gốc được chuyển. Không dùng TVL, dòng vào sàn hoặc volume
trên sàn thay thế, và không diễn giải ô thiếu thành 0 USD. Chi tiết phản hồi trong registry/độ phủ.

### 7.5 — Nền tảng DeFi (Q05 / C05–C06)

![C05 — TVL cuối tháng](../outputs/figures/C05-tvl-monthly.png)

Các snapshot TVL cho thấy biến động lớn theo thời gian. Trong các mốc cuối tháng được quan sát,
Ethereum có mức cao nhất **{number(ethereum_peak.value/1e9,3)} tỷ USD** tại ngày
**{ethereum_peak.period_end}**. Đây là cực đại trong tập snapshot tháng, không phải cực đại mọi thời điểm.
{source_link(ethereum_peak.source_id,'DefiLlama Ethereum')}. Không quy biến động thành dòng tiền ròng;
TVL còn thay đổi theo giá tài sản và phạm vi protocol nguồn theo dõi.

Tất cả giá trị trong bảng snapshot cuối năm dưới đây tính bằng tỷ USD:

{markdown_table(['31/12 năm','Ethereum','BNB Smart Chain','Solana','Polygon PoS'],yearly_tvl)}

![C06 — TVL 31/12/2025](../outputs/figures/C06-tvl-comparison.png)

{markdown_table(['Mạng','TVL 31/12/2025 (tỷ USD)','Tỷ trọng trong nhóm','Thay đổi từ 31/12/2024','Nguồn'],tvl_rows)}

Tại ngày 31/12/2025, Ethereum đứng đầu nhóm với **{number(recent_ethereum.value/1e9,3)} tỷ USD**,
chiếm **{number(recent_ethereum.share_selected_pct,2)}%** tổng bốn mạng. Thứ hạng này phản ánh
quy mô DeFi theo cấu hình nguồn trong nhóm đã chọn, không phải thị phần toàn cầu hoặc mức phổ biến
mọi ứng dụng Blockchain. Tỷ trọng hiển thị có thể lệch nhẹ 100% do làm tròn.

Cả bốn mốc 31/12 đều có dữ liệu trong các năm nghiên cứu; Solana thiếu 75 ngày đầu kỳ nên
hai mốc cuối tháng 01–02/2021 để trống. Endpoint mặc định loại liquid staking/double counted TVL;
không suy thêm cấu hình borrowed/pool2 khi tài liệu endpoint không nêu. Timestamp nguồn 00:00 UTC,
không khẳng định giá trị chính xác lúc 23:59:59.

### 7.6 — Chức năng Smart Contract (Q06 / C07)

![C07 — Ma trận chức năng](../outputs/figures/C07-smart-contract-evidence.png)

{markdown_table(['Ví dụ','Mốc trong kỳ','Mạng theo nguồn','Vai trò / giới hạn','Bằng chứng'],case_rows)}

Các ví dụ chứng minh sự hiện diện của những chức năng khác nhau, không đo mức phổ biến của
chúng. GHO/changelog chưa đủ để suy lưu lượng thanh toán; các sự kiện ra mắt không khẳng định
mọi phiên bản còn vận hành tại ngày truy cập 2026. Chưa xác minh ví dụ đủ bằng chứng trong kỳ
cho NFT và truy xuất chuỗi cung ứng trong mẫu này; không suy rằng hai nhóm không có ứng dụng.

### 7.7 — Doanh nghiệp áp dụng theo ngành (Q07 / C08)

![C08 — Bằng chứng doanh nghiệp](../outputs/figures/C08-adoption-evidence.png)

Tài chính, logistics và chuỗi cung ứng đều **chưa đủ dữ liệu để xác định tỷ lệ** có thể so sánh
theo từng ngành/năm trong bộ nguồn thu thập. Thông cáo Deloitte 2021 chủ yếu nêu niềm tin/cơ hội;
nhóm FSI pioneers được chọn theo tiêu chí triển khai, nên không phải mẫu số để suy tỷ lệ áp dụng.
Bài ifo về Đức không cung cấp tỷ lệ logistics chính xác và mẫu số ngành trong bài đã đọc.
[Phạm vi sàng lọc](data-coverage.md) ghi rõ phương thức đọc trang và giới hạn truy cập.

Khảo sát *Trade in Transition 2024* cung cấp bằng chứng bối cảnh về hoạt động thương mại đa ngành:

{markdown_table(['Trạng thái công bố','Tỷ lệ','Phạm vi'],context_rows)}

Mẫu toàn khảo sát là **{number(context.iloc[0].sample_n)} lãnh đạo**, sáu khu vực, xuất bản 2024;
năm trạng thái dùng là 2023 và dự định cho 2024. Cỡ mẫu từng câu hỏi/ngành, ngày thực địa và
phương pháp trọng số chưa rõ trong phần đã kiểm tra. Không lấy N toàn khảo sát làm N logistics,
không cộng trạng thái để suy tỷ lệ vận hành ngoài định nghĩa nguồn, không coi dự định là đã áp dụng.
{source_link(context.iloc[0].source_id,'Báo cáo gốc, trang 4/28/30')}.

### 7.8 — Kết luận theo bằng chứng và hướng bổ sung

Số giao dịch và TVL cung cấp chuỗi thời gian có thể kiểm tra: năm 2025 hoạt động BTC giảm
trong khi ETH tăng so với 2024; Ethereum có TVL lớn nhất trong nhóm bốn mạng tại mốc cuối 2025.
Danh mục dApp cho thấy bằng chứng theo các mẫu duyệt cụ thể, còn ví dụ Smart Contract minh họa
bốn nhóm chức năng. Chưa thể kết luận tốc độ tăng toàn bộ dự án toàn cầu, xu hướng giá trị chuyển
USD hoặc thứ hạng tỷ lệ áp dụng của ba ngành từ bộ dữ liệu này.

Ưu tiên bổ sung tiếp là nguồn giá trị chuyển cùng định nghĩa, lịch sử ID/snapshot dự án và khảo sát
ngành có câu hỏi/mẫu số/địa bàn tương thích; giữ nguyên các khoảng trống cho tới khi có bằng chứng.
Không dùng dữ liệu giả, số 0 thay thiếu, hoặc suy nguyên nhân chỉ từ việc các đường cùng biến động.

### 7.9 — Kiểm tra và phụ lục truy xuất

[Kiểm tra chuẩn bị](preparation-checks.md), [rà hình](figure-review.md), [bảng bằng chứng/nguồn](evidence-tables.md)
và [tái tạo](reproduction.md) ghi cách kiểm tra. `reports/report-claims.json` là sổ con số
với bảng, bộ lọc, cột, source_id và phép tính để đối chiếu nhận xét. Kiểm tra toàn bộ cuối phiên
được ghi riêng tại `reports/final-validation.md` khi T12 chạy xong.
'''
    (ROOT/'reports/final-report.md').write_text(report,encoding='utf-8')
    ledger=dict(generated_at=datetime.now(timezone.utc).isoformat(),claims=claims,
        report_sha256=hashlib.sha256((ROOT/'reports/final-report.md').read_bytes()).hexdigest())
    (ROOT/'reports/report-claims.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Created final-report.md; {len(claims)} numeric claims linked to local tables and source IDs.')


if __name__=='__main__': main()
