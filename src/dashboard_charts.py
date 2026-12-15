"""Interactive counterparts of the approved C02/C03/C05/C06 designs."""
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

COLORS = {'Bitcoin': '#e77b16', 'Ethereum': '#3165b5', 'BNB Smart Chain': '#aa7b00',
          'Solana': '#078579', 'Polygon PoS': '#8052b5'}
NETWORKS = ['Bitcoin', 'Ethereum']
DEFI = ['Ethereum', 'BNB Smart Chain', 'Solana', 'Polygon PoS']
CATEGORIES = {'defi': 'DeFi', 'gaming': 'Trò chơi', 'nft_collections': 'Bộ sưu tập NFT'}


def with_gaps(frame, yearly=False):
    """Keep a blank point across disjoint year selections instead of bridging them."""
    if frame.empty:
        return frame
    part = frame.copy()
    dates = pd.to_datetime(part.period_end, utc=True)
    part.index = dates.dt.tz_localize(None).dt.to_period('Y' if yearly else 'M')
    periods = pd.period_range(part.index.min(), part.index.max(), freq='Y' if yearly else 'M')
    part = part.reindex(periods)
    part['period_end'] = periods.end_time.strftime('%Y-%m-%d')
    return part


def finish(fig, title, empty=False):
    fig.update_layout(title=title, template='plotly_white', height=480,
                      margin=dict(l=55, r=30, t=80, b=60), font=dict(family='Arial', size=13),
                      legend=dict(orientation='h', y=-.18))
    if empty:
        fig.add_annotation(text='Chưa đủ dữ liệu cho lựa chọn này', x=.5, y=.5,
                           xref='paper', yref='paper', showarrow=False)
    return fig


def sectors(frame):
    data = frame[frame.metric == 'P04_approved']
    years = sorted(data.year.unique())
    if not years:
        return finish(go.Figure(), 'C02 · Lĩnh vực dApp mới được duyệt', True)
    subtitles = [f'{int(y)}' + (' YTD' if y == 2022 else '') + f' · N = {data[data.year == y].denominator.iloc[0]:,.0f}' for y in years]
    fig = make_subplots(rows=1, cols=len(years), subplot_titles=subtitles, horizontal_spacing=.15)
    for col, year in enumerate(years, 1):
        part = data[data.year == year].sort_values('value')
        fig.add_trace(go.Bar(x=part.value, y=part.category_normalized.map(CATEGORIES), orientation='h',
                             text=part.value, texttemplate='%{text:.1f}%', textposition='outside',
                             marker_color='#3165b5', showlegend=False,
                             customdata=part[['source_id']], hovertemplate='%{y}: %{x:.1f}%<br>%{customdata[0]}<extra></extra>'), row=1, col=col)
    fig.update_xaxes(range=[0, max(40, data.value.max() * 1.15)], title_text='% mẫu mới duyệt')
    return finish(fig, 'C02 · Các mẫu riêng biệt; không suy xu hướng hoặc cộng thành 100%')


def transactions(frame):
    data = frame[frame.metric == 'N01'].sort_values('period_end')
    names = [name for name in NETWORKS if name in set(data.network)]
    if not names:
        return finish(go.Figure(), 'C03 · Số giao dịch on-chain', True)
    fig = make_subplots(rows=len(names), cols=1, shared_xaxes=True, shared_yaxes=True,
                        subplot_titles=names, vertical_spacing=.15)
    for index, name in enumerate(names, 1):
        part = data[data.network == name]
        yearly = (pd.to_datetime(part.period_end).dt.strftime('%m-%d') == '12-31').all()
        part = with_gaps(part, yearly=yearly)
        fig.add_trace(go.Scatter(x=part.period_end, y=part.value / 1e6, mode='lines+markers',
                                 name=name, line_color=COLORS[name], connectgaps=False,
                                 customdata=part[['source_id', 'observed_days', 'expected_days']],
                                 hovertemplate='%{x}<br>%{y:.3f} triệu giao dịch<br>Ngày: %{customdata[1]}/%{customdata[2]}<br>%{customdata[0]}<extra>%{fullData.name}</extra>'), row=index, col=1)
    maximum = data.value.max()
    fig.update_yaxes(range=[0, maximum / 1e6 * 1.12 if pd.notna(maximum) and maximum > 0 else 1], title_text='Triệu giao dịch')
    return finish(fig, 'C03 · Bitcoin/Ethereum · Tổng kỳ đủ ngày · UTC')


def tvl_history(frame):
    fig = go.Figure()
    for name in DEFI:
        part = frame[frame.network == name].sort_values('period_end')
        if part.empty:
            continue
        part = with_gaps(part)
        fig.add_trace(go.Scatter(x=part.period_end, y=part.value / 1e9, name=name,
                                 mode='lines+markers', connectgaps=False,
                                 line=dict(color=COLORS[name], dash={'Ethereum': 'solid', 'BNB Smart Chain': 'dash', 'Solana': 'dashdot', 'Polygon PoS': 'dot'}[name]),
                                 customdata=part[['source_id']],
                                 hovertemplate='%{x}<br>%{y:.3f} tỷ USD<br>%{customdata[0]}<extra>%{fullData.name}</extra>'))
    fig.update_yaxes(title_text='TVL (tỷ USD)', rangemode='tozero')
    return finish(fig, 'C05 · Snapshot TVL đúng ngày cuối tháng · UTC', frame.empty)


def tvl_comparison(frame, year):
    data = frame[(frame.year == year) & frame.network.isin(DEFI)].sort_values('value').copy()
    complete = len(data) == 4 and set(data.network) == set(DEFI) and data.is_complete.all() and data.value.notna().all() and data.value.sum() > 0
    data['share_selected_pct'] = data.value / data.value.sum() * 100 if complete else float('nan')
    labels = [f'{row.value / 1e9:.2f} tỷ USD' + (f' · {row.share_selected_pct:.1f}%' if complete else '')
              if pd.notna(row.value) else 'Chưa đủ dữ liệu' for row in data.itertuples()]
    fig = go.Figure(go.Bar(x=data.value / 1e9, y=data.network, orientation='h', text=labels,
                           textposition='auto', marker_color=[COLORS[x] for x in data.network],
                           customdata=data[['source_id']], hovertemplate='%{y}<br>%{text}<br>%{customdata[0]}<extra></extra>'))
    fig.update_xaxes(title_text='TVL (tỷ USD)', rangemode='tozero')
    suffix = 'Tỷ trọng trong bốn mạng' if complete else 'Chưa đủ bốn mạng để tính tỷ trọng'
    return finish(fig, f'C06 · 31/12/{int(year)} · {suffix}', data.empty), data
