"""Tạo C01–C08 từ bảng đã đối soát, chỉ dùng dữ liệu cục bộ."""
import hashlib
import json
import textwrap
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
from config import ROOT

DATA=ROOT/'data/processed'
FIGURES=ROOT/'outputs/figures'
FIGDATA=ROOT/'outputs/figure-data'
COLORS={'Bitcoin':'#e77b16','Ethereum':'#3165b5','BNB Smart Chain':'#aa7b00','Solana':'#078579','Polygon PoS':'#8052b5'}
STYLES={'Ethereum':'-','BNB Smart Chain':'--','Solana':'-.','Polygon PoS':':'}
CATEGORY={'defi':'#3165b5','gaming':'#078579','nft_collections':'#8052b5'}
LABELS={'defi':'DeFi','gaming':'Trò chơi','nft_collections':'Bộ sưu tập NFT'}
FUNCTIONS={'exchange':'Hoán đổi','lending':'Cho vay','stablecoin':'Stablecoin','governance':'Quản trị DAO'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titleweight':'bold',
    'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#27354b',
    'text.color':'#182a42','xtick.color':'#42536a','ytick.color':'#42536a',
    'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white'})


def number(value,decimals=0):
    return f'{value:,.{decimals}f}'.replace(',','_').replace('.',',').replace('_','.')


def footer(fig,source,note):
    fig.text(.055,.065,'Nguồn: '+source,fontsize=9.2,color='#42536a',va='top')
    fig.text(.055,.035,'\n'.join(textwrap.wrap(note,140)),fontsize=9.2,color='#42536a',va='top')


def title(fig,code,headline,subtitle):
    fig.text(.055,.965,code+'  |  '+headline,fontsize=17,weight='bold',va='top')
    fig.text(.055,.915,subtitle,fontsize=10.5,color='#54657a',va='top')


def table_figure(code,headline,subtitle,columns,rows,widths,source,note,height=7.5):
    fig=plt.figure(figsize=(12.8,height))
    title(fig,code,headline,subtitle)
    ax=fig.add_axes([.055,.15,.89,.70]);ax.axis('off')
    wrapped=[[textwrap.fill(str(value),max(12,int(width*130))) for value,width in zip(row,widths)] for row in rows]
    table=ax.table(cellText=wrapped,colLabels=columns,colWidths=widths,loc='center',cellLoc='left',bbox=[0,0,1,1])
    table.auto_set_font_size(False);table.set_fontsize(10.3)
    weights=[1.65]+[max(str(x).count('\n')+1 for x in row)+.9 for row in wrapped]
    total=sum(weights)
    for (r,c),cell in table.get_celld().items():
        cell.set_height(weights[r]/total)
        cell.set_edgecolor('#dce3eb');cell.set_linewidth(.7);cell.PAD=.08
        if r==0:
            cell.set_facecolor('#203650');cell.set_text_props(color='white',weight='bold')
        else: cell.set_facecolor('#f1f5fa' if r%2 else '#ffffff')
    footer(fig,source,note)
    return fig


def markdown_table(columns,rows):
    clean=lambda value:str(value).replace('|','/').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(columns)+' |','|'+'---|'*len(columns)]+['| '+' | '.join(clean(x) for x in row)+' |' for row in rows])


def main():
    manifest=json.loads((ROOT/'reports/preparation-manifest.json').read_text())
    checks=json.loads((ROOT/'reports/preparation-validation.json').read_text())
    assert checks['result']=='PASS'
    for name,entry in manifest['outputs'].items():
        actual=hashlib.sha256((DATA/f'{name}.csv').read_bytes()).hexdigest()
        if actual!=entry['sha256'] or actual!=checks['outputs'][name]['sha256']:
            raise ValueError('Preparation changed without validation: '+name)
    FIGURES.mkdir(parents=True,exist_ok=True);FIGDATA.mkdir(parents=True,exist_ok=True)
    project=pd.read_csv(DATA/'project-summary.csv')
    monthly=pd.read_csv(DATA/'network-monthly.csv')
    yearly=pd.read_csv(DATA/'network-yearly.csv')
    tvl=pd.read_csv(DATA/'tvl-monthly.csv')
    tvlend=pd.read_csv(DATA/'tvl-year-end.csv')
    adoption=pd.read_csv(DATA/'adoption-summary.csv')
    cases=pd.read_csv(DATA/'smart-contract-cases.csv')
    registry=pd.read_csv(DATA/'source-registry.csv',keep_default_na=False)
    source_codes={sid:'S'+str(i+1).zfill(2) for i,sid in enumerate(sorted(registry.source_id))}
    all_records=[];evidence=['# Bảng bằng chứng đi kèm C01–C08','',
        'Giá trị số trống được ghi rõ; mã Sxx đối chiếu với URL và source_id ở cuối tài liệu. Không dùng tỷ lệ đa ngành thay tỷ lệ ngành.','']
    def save(code,slug,fig,data,table=None):
        path=FIGURES/f'{code}-{slug}.png'
        fig.savefig(path,dpi=220)
        plt.close(fig)
        data.to_csv(FIGDATA/f'{code}.csv',index=False)
        all_records.append(dict(code=code,path=path.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            dpi=220,figure_data=f'outputs/figure-data/{code}.csv',data_rows=len(data)))
        if table:
            evidence.extend(['## '+code,'',markdown_table(*table),''])

    c01=[]
    for year in [2021,2022,2023,2024,2025]:
        metric='P02_total_ytd' if year==2022 else 'P02'
        row=project[(project.year==year)&(project.metric==metric)].iloc[0]
        observed=pd.notna(row.value)
        c01.append([str(year)+(' YTD' if year==2022 else ''),'dApp mới được duyệt',number(row.value) if observed else 'Chưa đủ dữ liệu',
            ('Đến bài 21/12; duyệt tay + máy' if year==2022 else 'Theo phạm vi nguồn năm đó' if observed else 'Không điền 0'),source_codes[row.source_id]])
    approx=project[project.metric=='P01'].iloc[0]
    c01.insert(2,['2022, thời điểm bài','Tổng đang theo dõi','Gần 13.000 (xấp xỉ)','Không phải mốc 31/12; không nhập số chính xác',source_codes[approx.source_id]])
    columns=['Kỳ','Chỉ tiêu','Bằng chứng','Phạm vi / giới hạn','Nguồn']
    fig=table_figure('C01','Dự án: bằng chứng có thể sử dụng','DappRadar · 2021–2025 · Số mới duyệt khác tổng danh mục và số ra mắt',
        columns,c01,[.13,.22,.22,.34,.09],'DappRadar, báo cáo 2021–2024 và index 2025; mã Sxx trong bảng bằng chứng.',
        'Không dựng lịch sử từ danh mục hiện tại; không nối YTD với tổng năm hoặc gọi là tổng dự án Blockchain toàn cầu.')
    save('C01','project-evidence',fig,project,(columns,c01))

    fig,axes=plt.subplots(1,3,figsize=(12.8,6.2),sharex=True)
    title(fig,'C02','Lĩnh vực của dApp mới được duyệt','Các mẫu được tách riêng · Chỉ hiển thị nhóm có tỷ lệ được công bố')
    for ax,year in zip(axes,[2022,2023,2024]):
        rows=project[(project.year==year)&(project.metric=='P04_approved')].sort_values('value')
        labels=[LABELS[x] for x in rows.category_normalized]
        ax.barh(labels,rows.value,color=[CATEGORY[x] for x in rows.category_normalized],height=.5)
        ax.set_title(str(year)+(' YTD' if year==2022 else '')+'\nN = '+number(rows.denominator.iloc[0])+' dApp',fontsize=11.5,pad=16)
        for y,v in enumerate(rows.value): ax.text(v+.6,y,number(v,1)+'%',va='center',fontsize=11,weight='bold')
        ax.set_xlim(0,40);ax.set_xlabel('% mẫu mới duyệt');ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
    fig.subplots_adjust(left=.13,right=.97,top=.72,bottom=.25,wspace=.8)
    footer(fig,'DappRadar; project-summary.csv (P04_approved).',
        '2022 là YTD; phân loại/phạm vi thay đổi theo năm. Không phải cơ cấu toàn danh mục hoặc tỷ lệ doanh nghiệp áp dụng; không cộng thành 100%.')
    save('C02','approved-dapp-sectors',fig,project[project.metric=='P04_approved'])

    fig,axes=plt.subplots(2,1,figsize=(12.8,8.2),sharex=True,sharey=True)
    title(fig,'C03','Số giao dịch on-chain theo tháng','Bitcoin và Ethereum · 01/2021–12/2025 · Hai ô dùng chung thang đo')
    network=monthly[monthly.metric=='N01']
    ymax=network.value.max()/1e6*1.14
    for ax,name in zip(axes,['Bitcoin','Ethereum']):
        rows=network[network.network==name].sort_values('period_end')
        ax.plot(pd.to_datetime(rows.period_end),rows.value/1e6,color=COLORS[name],lw=2.1,label=name)
        ax.set_ylim(0,ymax);ax.set_ylabel('Triệu giao dịch');ax.legend(loc='upper left',frameon=False)
        ax.grid(alpha=.18);ax.xaxis.set_major_locator(mdates.YearLocator());ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.set_xlim(pd.Timestamp('2021-01-01'),pd.Timestamp('2025-12-31'))
        last=rows.iloc[-1];ax.annotate(number(last.value/1e6,1),xy=(pd.Timestamp(last.period_end),last.value/1e6),
            xytext=(8,0),textcoords='offset points',va='center',color=COLORS[name],weight='bold')
    axes[-1].set_xlabel('Tháng (UTC)')
    fig.subplots_adjust(left=.10,right=.93,top=.84,bottom=.18,hspace=.18)
    footer(fig,'Coin Metrics Community CSV; tổng tháng đã đối soát đủ ngày.',
        'BTC loại coinbase; TxCnt ETH chưa tách giao dịch lỗi. Không cộng hai mạng thành toàn thị trường; không bao gồm L2.')
    save('C03','network-transactions',fig,network)

    c04=[]
    for name in ['Bitcoin','Ethereum']:
        rows=yearly[(yearly.network==name)&(yearly.metric=='N02')]
        c04.append([name,'2021–2025',str(int(rows.observed_days.sum()))+' / '+str(int(rows.expected_days.sum()))+' ngày',
                    'Chưa đủ dữ liệu để tính USD','Không có trường trong CSV; metric công khai thiếu quyền'])
    cols=['Mạng','Kỳ','Ngày có giá trị / kỳ vọng','Giá trị chuyển tài sản gốc','Bằng chứng giới hạn']
    fig=table_figure('C04','Giá trị chuyển tài sản: còn thiếu bằng chứng','Giữ nguyên câu hỏi nghiên cứu · Không thay bằng giá, TVL hoặc volume sàn',cols,c04,
        [.13,.13,.20,.25,.29],'Coin Metrics CSV và tám phản hồi Community API; xem data-coverage.md.',
        '0 ngày có dữ liệu không có nghĩa giá trị chuyển bằng 0 USD. Thiếu cả giá trị đơn vị gốc nên không thể quy đổi bằng PriceUSD.',height=5.2)
    save('C04','transfer-evidence',fig,yearly[yearly.metric=='N02'],(cols,c04))

    fig,ax=plt.subplots(figsize=(12.8,7.4))
    title(fig,'C05','Quy mô DeFi qua snapshot TVL cuối tháng','Ethereum · BNB Smart Chain · Solana · Polygon PoS | 2021–2025')
    for name in ['Ethereum','BNB Smart Chain','Solana','Polygon PoS']:
        rows=tvl[tvl.network==name].sort_values('period_end')
        ax.plot(pd.to_datetime(rows.period_end),rows.value/1e9,label=name,color=COLORS[name],ls=STYLES[name],lw=2.1)
    ax.set_ylabel('TVL (tỷ USD)');ax.set_xlabel('Ngày cuối tháng (UTC)');ax.set_ylim(bottom=0)
    ax.xaxis.set_major_locator(mdates.YearLocator());ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.set_xlim(pd.Timestamp('2021-01-01'),pd.Timestamp('2025-12-31'))
    ax.grid(alpha=.18);ax.legend(frameon=False,ncols=4,loc='lower left',bbox_to_anchor=(0,1.025),fontsize=10.5)
    fig.subplots_adjust(left=.10,right=.97,top=.79,bottom=.20)
    footer(fig,'DefiLlama historicalChainTvl, cùng endpoint/cấu hình; tvl-monthly.csv.',
        'Snapshot gắn ngày cuối tháng lúc 00:00 UTC; Solana thiếu 01–02/2021. Loại liquid staking/double counted; TVL khác lưu lượng chuyển.')
    save('C05','tvl-monthly',fig,tvl)

    recent=tvlend[tvlend.year==2025].sort_values('value')
    fig,ax=plt.subplots(figsize=(12.8,6.5))
    title(fig,'C06','TVL ngày 31/12/2025 trong nhóm bốn mạng','Thứ hạng theo giá trị tài sản khóa · Tỷ trọng chỉ trong nhóm được chọn')
    ax.barh(recent.network,recent.value/1e9,color=[COLORS[x] for x in recent.network],height=.55)
    for y,(_,r) in enumerate(recent.iterrows()):
        ax.text(r.value/1e9+.8,y,number(r.value/1e9,2)+' tỷ USD  ·  '+number(r.share_selected_pct,1)+'%',va='center',fontsize=11)
    ax.set_xlim(0,recent.value.max()/1e9*1.42);ax.set_xlabel('TVL (tỷ USD)');ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
    fig.subplots_adjust(left=.18,right=.98,top=.81,bottom=.22)
    footer(fig,'DefiLlama; tvl-year-end.csv; đủ bốn quan sát đúng ngày 31/12/2025.',
        'Mốc nguồn 00:00 UTC; tỷ trọng làm tròn. Không phải thị phần DeFi toàn cầu hoặc mức phổ biến của mọi ứng dụng Blockchain.')
    save('C06','tvl-comparison',fig,recent)

    c07=[]
    for _,r in cases.iterrows():
        network='Chưa nêu trong entry' if r.network=='not specified in cited entry' else 'Nhiều mạng' if r.network=='multi-network' else r.network
        c07.append([FUNCTIONS[r.function_group],r.project,network,str(r.evidence_date)[:10],source_codes[r.source_id]])
    c07 += [['Tài sản số / NFT','Chưa xác minh ví dụ trong mẫu','—','2021–2025','Xem độ phủ'],
            ['Truy xuất chuỗi cung ứng','Chưa xác minh dùng Smart Contract','—','2021–2025','Xem độ phủ']]
    cols=['Nhóm chức năng','Ví dụ / tình trạng','Mạng theo nguồn','Mốc triển khai','Nguồn']
    fig=table_figure('C07','Smart Contract: chức năng và bằng chứng','Ma trận sáu nhóm chức năng · Các mốc lịch sử có nguồn, không khẳng định trạng thái hiện tại',
        cols,c07,[.23,.28,.22,.16,.11],'Thông báo/changelog chính thức Uniswap và Aave; URL trong bảng bằng chứng.',
        'Mẫu ví dụ không đo mức phổ biến. Hai nhóm chưa có ví dụ đủ bằng chứng không có nghĩa không tồn tại ứng dụng.')
    save('C07','smart-contract-evidence',fig,cases,(cols,c07))

    c08=[[name,'2021–2025','Chưa đủ dữ liệu xác định tỷ lệ','Không xếp hạng ngành'] for name in ['Tài chính','Logistics','Chuỗi cung ứng']]
    state_labels={'operating_before_2023':'Dùng trước 2023','started_using_2023':'Bắt đầu dùng 2023',
                  'planned_2024':'Dự định dùng 2024','not_using_or_planning':'Không dùng / không dự định'}
    context=adoption[adoption.comparison_status=='context_only_not_sector_rate']
    for _,r in context.iterrows():
        c08.append(['Đa ngành: '+state_labels[r.state_normalized],'Khảo sát xuất bản 2024',number(r.percentage,1)+'% người trả lời',
            'Bối cảnh; không phải tỷ lệ riêng logistics'])
    cols=['Mẫu / nội dung','Kỳ','Bằng chứng được phép nêu','Giới hạn so sánh']
    fig=table_figure('C08','Doanh nghiệp: tỷ lệ ngành chưa đủ để so sánh','Tách khoảng trống ba ngành với bằng chứng trade operations đa ngành',cols,c08,
        [.28,.18,.27,.27],'Economist Impact/DP World 2024, Figure 10; phiếu sàng lọc Deloitte/ifo.',
        'N toàn khảo sát = 3.500; chưa biết N câu hỏi/ngành và ngày thực địa. Không biến tỷ lệ dự định thành đang dùng; không suy toàn cầu.',height=8.3)
    save('C08','adoption-evidence',fig,adoption,(cols,c08))

    evidence += ['## Đối chiếu nguồn','',
        'Mã Sxx chỉ là mã tra cứu trong bộ hình này. `source_id` trong bảng dữ liệu là khóa truy xuất chính; đường dẫn raw được giữ trong registry.','',
        '| Mã | source_id | URL / mục |','|---|---|---|']
    used=set()
    for frame in [project,monthly,tvl,tvlend,cases,adoption]:
        for col in ['source_id','companion_source_id']:
            if col in frame: used.update(set(frame[col].dropna())-{''})
    for sid in sorted(used):
        row=registry[registry.source_id==sid].iloc[0]
        link='[Nguồn]('+row.url+')' if row.url.startswith('https://') else row.url
        evidence.append(f'| {source_codes[sid]} | `{sid}` | {link}; {row.locator} |')
    evidence += ['', 'Các nguồn ghi tay sàng lọc dẫn URL gốc trong `src/extract_enterprise.py` và phiếu raw tương ứng; không coi HTML challenge là nội dung nguồn.']
    (ROOT/'reports/evidence-tables.md').write_text('\n'.join(evidence)+'\n',encoding='utf-8')
    (ROOT/'reports/figure-manifest.json').write_text(json.dumps(dict(figures=all_records,inputs=manifest['outputs']),indent=2),encoding='utf-8')
    print('Created 8 official PNGs at 220 dpi, 8 figure-data CSVs, evidence-tables.md and figure-manifest.json')


if __name__=='__main__': main()
