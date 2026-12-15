# Bảng bằng chứng đi kèm C01–C08

Giá trị số trống được ghi rõ; mã Sxx đối chiếu với URL và source_id ở cuối tài liệu. Không dùng tỷ lệ đa ngành thay tỷ lệ ngành.

## C01

| Kỳ | Chỉ tiêu | Bằng chứng | Phạm vi / giới hạn | Nguồn |
|---|---|---|---|---|
| 2021 | dApp mới được duyệt | Chưa đủ dữ liệu | Không điền 0 | S20 |
| 2022 YTD | dApp mới được duyệt | 7.127 | Đến bài 21/12; duyệt tay + máy | S21 |
| 2022, thời điểm bài | Tổng đang theo dõi | Gần 13.000 (xấp xỉ) | Không phải mốc 31/12; không nhập số chính xác | S21 |
| 2023 | dApp mới được duyệt | 2.985 | Theo phạm vi nguồn năm đó | S22 |
| 2024 | dApp mới được duyệt | 5.138 | Theo phạm vi nguồn năm đó | S23 |
| 2025 | dApp mới được duyệt | Chưa đủ dữ liệu | Không điền 0 | S24 |

## C04

| Mạng | Kỳ | Ngày có giá trị / kỳ vọng | Giá trị chuyển tài sản gốc | Bằng chứng giới hạn |
|---|---|---|---|---|
| Bitcoin | 2021–2025 | 0 / 1826 ngày | Chưa đủ dữ liệu để tính USD | Không có trường trong CSV; metric công khai thiếu quyền |
| Ethereum | 2021–2025 | 0 / 1826 ngày | Chưa đủ dữ liệu để tính USD | Không có trường trong CSV; metric công khai thiếu quyền |

## C07

| Nhóm chức năng | Ví dụ / tình trạng | Mạng theo nguồn | Mốc triển khai | Nguồn |
|---|---|---|---|---|
| Hoán đổi | Uniswap v3 | Ethereum | 2021-05-05 | S40 |
| Cho vay | Aave V3 | Ethereum | 2023-01-27 | S02 |
| Stablecoin | Aave GHO | Chưa nêu trong entry | 2023-07-16 | S01 |
| Quản trị DAO | Aave Governance V3 | Nhiều mạng | 2023-12-25 | S01 |
| Tài sản số / NFT | Chưa xác minh ví dụ trong mẫu | — | 2021–2025 | Xem độ phủ |
| Truy xuất chuỗi cung ứng | Chưa xác minh dùng Smart Contract | — | 2021–2025 | Xem độ phủ |

## C08

| Mẫu / nội dung | Kỳ | Bằng chứng được phép nêu | Giới hạn so sánh |
|---|---|---|---|
| Tài chính | 2021–2025 | Chưa đủ dữ liệu xác định tỷ lệ | Không xếp hạng ngành |
| Logistics | 2021–2025 | Chưa đủ dữ liệu xác định tỷ lệ | Không xếp hạng ngành |
| Chuỗi cung ứng | 2021–2025 | Chưa đủ dữ liệu xác định tỷ lệ | Không xếp hạng ngành |
| Đa ngành: Dùng trước 2023 | Khảo sát xuất bản 2024 | 28,3% người trả lời | Bối cảnh; không phải tỷ lệ riêng logistics |
| Đa ngành: Bắt đầu dùng 2023 | Khảo sát xuất bản 2024 | 30,6% người trả lời | Bối cảnh; không phải tỷ lệ riêng logistics |
| Đa ngành: Dự định dùng 2024 | Khảo sát xuất bản 2024 | 27,5% người trả lời | Bối cảnh; không phải tỷ lệ riêng logistics |
| Đa ngành: Không dùng / không dự định | Khảo sát xuất bản 2024 | 13,5% người trả lời | Bối cảnh; không phải tỷ lệ riêng logistics |

## Đối chiếu nguồn

Mã Sxx chỉ là mã tra cứu trong bộ hình này. `source_id` trong bảng dữ liệu là khóa truy xuất chính; đường dẫn raw được giữ trong registry.

| Mã | source_id | URL / mục |
|---|---|---|
| S01 | `aave_changelog_20261215T072321888895Z` | [Nguồn](https://aave.com/docs/resources/changelog); 2023-01-27 Ethereum Core market; 2023-07-16 GHO; 2023-12-25 Governance V3 |
| S02 | `aave_launch_2023_20261215T072323676056Z` | [Nguồn](https://paragraph.com/@aave/aave-v3-ethereum-mainnet-launch); January 27 2023 |
| S16 | `coinmetrics_btc_20261215T071609799988Z` | [Nguồn](https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv);  |
| S17 | `coinmetrics_eth_20261215T071611946324Z` | [Nguồn](https://raw.githubusercontent.com/coinmetrics/data/master/csv/eth.csv);  |
| S20 | `dappradar_2021_20261215T071959844782Z` | [Nguồn](https://dappradar.com/blog/2021-dapp-industry-report); 2021 Dapp Industry Report |
| S21 | `dappradar_2022_20261215T072000969931Z` | [Nguồn](https://dappradar.com/blog/dapp-industry-report-2022-dapp-industry-proves-resilient-in-crypto-winter); Introduction: almost 13000 dapps |
| S22 | `dappradar_2023_20261215T072002021571Z` | [Nguồn](https://dappradar.com/blog/dapp-industry-report-2023-defi-nft-web3-games); Key takeaways; section 1 approved dapps |
| S23 | `dappradar_2024_20261215T072003627763Z` | [Nguồn](https://dappradar.com/blog/dapp-industry-report-2024-overview); Key takeaways; section 1 |
| S24 | `dappradar_reports_20261215T072006781816Z` | [Nguồn](https://dappradar.com/reports); Industry Reports |
| S26 | `economist_2024_20261215T072154298494Z` | [Nguồn](https://impact.economist.com/projects/trade-in-transition/pdfs/Trade_in_Transition_Global_Report_2024.pdf); Figure 10; methodology |
| S35 | `survey_screening_20261215T073057189219Z` | Local extraction; source_id per row; Per-row locator |
| S36 | `tvl_BSC_20261215T071917497783Z` | [Nguồn](https://api.llama.fi/v2/historicalChainTvl/BSC);  |
| S37 | `tvl_Ethereum_20261215T071916978661Z` | [Nguồn](https://api.llama.fi/v2/historicalChainTvl/Ethereum);  |
| S38 | `tvl_Polygon_20261215T071918475724Z` | [Nguồn](https://api.llama.fi/v2/historicalChainTvl/Polygon);  |
| S39 | `tvl_Solana_20261215T071917983925Z` | [Nguồn](https://api.llama.fi/v2/historicalChainTvl/Solana);  |
| S40 | `uniswap_2021_20261215T072318503501Z` | [Nguồn](https://blog.uniswap.org/launch-uniswap-v3); Uniswap v3 Mainnet launch, 2021-05-05 |
| S41 | `uniswap_design_2021_20261215T072319450079Z` | [Nguồn](https://blog.uniswap.org/uniswap-v3); Introducing Uniswap v3, 2021-03-23 |

Các nguồn ghi tay sàng lọc dẫn URL gốc trong `src/extract_enterprise.py` và phiếu raw tương ứng; không coi HTML challenge là nội dung nguồn.
