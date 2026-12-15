"""Bảng trích có kiểm chứng; số khảo sát không tự ánh xạ thành tỷ lệ ba ngành."""
import hashlib
import json
from datetime import datetime, timezone
import pandas as pd
from bs4 import BeautifulSoup
from pypdf import PdfReader
from collect import ROOT, REGISTRY, register


def save_table(name, frame, metrics, method, url='Local extraction; source_id per row'):
    now = datetime.now(timezone.utc)
    sid = name+'_'+now.strftime('%Y%m%dT%H%M%S%fZ')
    path = ROOT/'data/raw'/name/f'{sid}.csv'
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8',newline='') as out:
        frame.to_csv(out,index=False)
    register(dict(source_id=sid,url=url,raw_path=path.relative_to(ROOT).as_posix(),retrieved_at=now.isoformat(),
        period_start='',period_end='',metrics=metrics,unit='mixed; per row',method=method,
        terms='Publisher attribution; local research evidence',locator='Per-row locator',access_status='extracted',
        sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    return sid


def main():
    registry = pd.read_csv(REGISTRY,keep_default_na=False)
    def latest(prefix):
        return registry[registry.source_id.str.startswith(prefix+'_') & (registry.access_status=='downloaded')].iloc[-1]
    # Thông tin ghi tay từ trang gốc đã đọc bằng web tool khi HTTP client bị DNS/challenge.
    # Đây là phiếu đối chiếu, không giả danh file HTML tải thành công.
    screening = [dict(source_url='https://www.prnewswire.com/news-releases/deloitte-2021-global-blockchain-survey-global-financial-services-industry-undergoing-seismic-shift-banks-must-embrace-inevitable-digital-future-301358674.html',
        publication_year=2021,data_year=2021,sector='financial_services',sample_n=1280,
        fieldwork_start='2021-03-24',fieldwork_end='2021-04-10',geography='10 locations across multiple regions',
        locator='Survey methodology; Key survey findings',
        finding='Attitudes and perceived opportunities; FSI pioneers are a selected production/integrated-assets subgroup',
        reason='Belief that blockchain is mainstream is not own-firm deployment; no comparable sector adoption rate extracted',
        retrieval_method='Manual screening of publisher-authored release via web tool; local HTTP DNS failed'),
      dict(source_url='https://www.ifo.de/en/facts/2024-08-02/blockchain-technology-use-or-planned-72-companies-germany',
        publication_year=2024,data_year=2024,sector='logistics',sample_n=None,
        fieldwork_start='',fieldwork_end='',geography='Germany',locator='Industry paragraph; published 2024-08-02',
        finding='Logistics included in group described with a lower bound; sector-specific exact rate/sample not provided in article',
        reason='No exact logistics percentage, sector denominator or questionnaire; not usable for sector ranking',
        retrieval_method='Manual screening of original article via web tool; local HTML response is challenge, preserved separately')]
    web_sid = save_table('survey_screening',pd.DataFrame(screening),'E01;E02 screening',
        'Manual transcription of screening metadata from primary web pages; no percentages inferred')
    source = latest('economist_2024')
    pdf = PdfReader(ROOT/source.raw_path)
    sample_text = pdf.pages[3].extract_text()
    figure_text = pdf.pages[27].extract_text()
    for digit, word in enumerate(['zero','one','two','three','four','five','six','seven','eight','nine']):
        figure_text = figure_text.replace('/'+word+'.fitted', str(digit))
    assert '3,500' in sample_text and 'Figure 10' in figure_text
    # Values and legend order manually checked on rendered original page 28, not text reading order.
    states = [('Already using before 2023',28.3,'operating_before_2023'),
              ('Started using in 2023',30.6,'started_using_2023'),
              ('Not using yet but planning to use in 2024',27.5,'planned_2024'),
              ('Not using nor planning to use in the next year',13.5,'not_using_or_planning')]
    rows=[]
    for original,value,status in states:
        assert str(value) in figure_text
        rows.append(dict(survey='Trade in Transition 2024',publication_year=2024,data_year=2023,
            sector='multiindustry_trade_operations',state_original=original,state_normalized=status,
            percentage=value,sample_n=3500,question_sample_n=None,sector_sample_n=None,
            geography='Global, six regions; multiindustry senior executives',fieldwork_start='',fieldwork_end='',
            question='Extent of technology adoption in trade operations; select one per row',
            technology='Blockchain for traceability, security and data protection',
            source_id=source.source_id,locator='PDF page 28 Figure 10; page 4 sample; page 30 discussion',
            comparison_status='context_only_not_sector_rate',
            limitation='Fieldwork dates, item denominator and sector-specific breakdown not stated in inspected report; no global population inference'))
    save_table('adoption_extract',pd.DataFrame(rows),'E01;E02',
        'Manual Figure 10 transcription verified visually; metadata checked with pypdf; no sector substitution')
    cases=[]
    for name,project,group,date,network,needles,mechanism,limitation in [
        ('uniswap_2021','Uniswap v3','exchange','2021-05-05','Ethereum',['Ethereum mainnet','May 05, 2021'],
         'AMM swap and liquidity pools; concentrated liquidity described in companion launch design post',
         'Selected example, not a prevalence estimate; liquidity and contract risk remain'),
        ('aave_launch_2023','Aave V3','lending','2023-01-27','Ethereum',['Ethereum Mainnet','January 27, 2023'],
         'Collateralized liquidity market; risk controls include efficiency and isolation modes',
         'Selected example; oracle/collateral and liquidation risks remain'),
        ('aave_changelog','Aave GHO','stablecoin','2023-07-16','not specified in cited entry',['July 16, 2023','GHO Stablecoin'],
         'Decentralized stablecoin launch recorded by protocol changelog',
         'Cited changelog entry does not specify network, payment use or peg stability'),
        ('aave_changelog','Aave Governance V3','governance','2023-12-25','multi-network',['December 25, 2023','Aave Governance V3'],
         'Protocol voting and cross-chain proposal governance upgrade',
         'Changelog is retrospective primary documentation; no adoption count')]:
        src=latest(name)
        soup=BeautifulSoup((ROOT/src.raw_path).read_bytes(),'html.parser')
        text=soup.get_text(' ',strip=True)
        assert all(n in text for n in needles), (name,needles)
        companion=latest('uniswap_design_2021').source_id if name=='uniswap_2021' else ''
        cases.append(dict(project=project,function_group=group,network=network,evidence_date=date,
            deployment_status='production_launch',mechanism=mechanism,source_id=src.source_id,
            companion_source_id=companion,locator='Dated launch/changelog entry',limitation=limitation))
    save_table('smart_contract_extract',pd.DataFrame(cases),'S01','Dated primary source case transcription; HTML date/name checks')
    print(f'PASS: 2 screening records ({web_sid}), 4 survey states, {len(cases)} dated cases')


if __name__ == '__main__':
    main()
