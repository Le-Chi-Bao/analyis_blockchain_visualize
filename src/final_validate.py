"""T12: lưu bản đối chiếu rồi tái tạo từ raw, kiểm tra con số, hình và notebook."""
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime,timezone
from pathlib import Path
import nbformat
import pandas as pd
from PIL import Image
from bs4 import BeautifulSoup
from config import ROOT


def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()


def notebook_content(path):
    notebook=nbformat.read(path,as_version=4)
    return [dict(cell_type=c.cell_type,source=c.source,execution_count=c.get('execution_count'),
                 outputs=[{k:v for k,v in dict(o).items() if k!='metadata'} for o in c.get('outputs',[])]) for c in notebook.cells]


def main():
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    backup=ROOT/'tmp/final-validation'/stamp
    backup.mkdir(parents=True,exist_ok=False)
    paths=list((ROOT/'data/processed').glob('*.csv'))+list((ROOT/'outputs/figure-data').glob('*.csv'))
    paths+=list((ROOT/'outputs/figures').glob('C*.png'))
    paths+=[ROOT/'reports/final-report.md',ROOT/'reports/report-claims.json',ROOT/'notebooks/blockchain-analysis.ipynb',
            ROOT/'outputs/blockchain-analysis.html',ROOT/'reports/evidence-tables.md']
    before={}
    for path in paths:
        destination=backup/path.relative_to(ROOT)
        destination.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,destination)
        before[path.relative_to(ROOT).as_posix()]=digest(path)
    (backup/'before.json').write_text(json.dumps(before,indent=2),encoding='utf-8')
    registry=pd.read_csv(ROOT/'data/processed/source-registry.csv',keep_default_na=False)
    raw_before={r.raw_path:digest(ROOT/r.raw_path) for _,r in registry.iterrows()}
    assert all(raw_before[r.raw_path]==r.sha256 for _,r in registry.iterrows())
    commands=[]
    environment=dict(os.environ,PYTHONIOENCODING='utf-8')
    for script in ['clean.py','validate_clean.py','prepare.py','validate_preparation.py','visualize.py','build_report.py','execute_notebook.py']:
        start=time.monotonic()
        result=subprocess.run([sys.executable,str(ROOT/'src/run_offline.py'),str(ROOT/'src'/script)],
            cwd=ROOT,env=environment,capture_output=True,text=True,encoding='utf-8',timeout=240)
        commands.append(dict(script=script,exit_code=result.returncode,seconds=round(time.monotonic()-start,2),
            stdout=result.stdout,stderr=result.stderr))
        print(f'{script}: exit {result.returncode}',flush=True)
        if result.returncode:
            (backup/'failed-command.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2),encoding='utf-8')
            raise RuntimeError(f'{script} failed; inspect {backup.relative_to(ROOT)}/failed-command.json')
    changed=[];identical=[]
    for relative,old in before.items():
        if digest(ROOT/relative)==old: identical.append(relative)
        else: changed.append(relative)
    immutable=[p for p in before if p.endswith(('.csv','.png','.md'))]
    assert not set(changed)&set(immutable), 'Numerical/report/figure output changed on reproduction: '+str(set(changed)&set(immutable))
    notebook=ROOT/'notebooks/blockchain-analysis.ipynb'
    assert notebook_content(notebook)==notebook_content(backup/'notebooks/blockchain-analysis.ipynb'), 'Notebook semantic content changed'
    old_claims=json.loads((backup/'reports/report-claims.json').read_text(encoding='utf-8'))
    current_claims=json.loads((ROOT/'reports/report-claims.json').read_text(encoding='utf-8'))
    assert old_claims['claims']==current_claims['claims']
    assert old_claims['report_sha256']==current_claims['report_sha256']==digest(ROOT/'reports/final-report.md')
    sources=set(registry.source_id)
    for claim in current_claims['claims']:
        frame=pd.read_csv(ROOT/'data/processed'/f'{claim["table"]}.csv')
        for field,value in claim['selector'].items(): frame=frame[frame[field]==value]
        assert len(frame)==1 and math.isclose(frame.iloc[0][claim['column']],claim['value'],rel_tol=1e-12,abs_tol=1e-12),claim['claim_id']
        assert set(claim['source_ids'].split(';'))<=sources
    # Kiểm tra thêm các con số chất lượng/giới hạn được mô tả bằng văn bản trong báo cáo.
    n=pd.read_csv(ROOT/'data/processed/network-daily.csv')
    t=pd.read_csv(ROOT/'data/processed/tvl-daily.csv')
    a=pd.read_csv(ROOT/'data/processed/adoption-summary.csv')
    assert len(n)==14608 and n[n.metric=='N02'].value.isna().sum()==3652
    assert len(t)==7304 and t.tvl_usd.isna().sum()==75
    assert len(a)==19 and a.percentage.isna().sum()==15 and not a.eligible_for_sector_comparison.any()
    assert len(pd.read_csv(ROOT/'data/processed/project-observations.csv'))==11
    assert len(pd.read_csv(ROOT/'data/processed/smart-contract-cases.csv'))==4
    assert len(pd.read_csv(ROOT/'data/processed/anomaly-flags.csv'))==6
    tx=pd.read_csv(ROOT/'data/processed/network-yearly.csv')
    for entity,year in [('Bitcoin',2024),('Ethereum',2025)]:
        rows=tx[(tx.network==entity)&(tx.metric=='N01')]
        assert rows.loc[rows.value.idxmax(),'year']==year
    tvl=pd.read_csv(ROOT/'data/processed/tvl-monthly.csv')
    assert tvl[tvl.network=='Solana'].value.isna().sum()==2
    for raw,expected in raw_before.items(): assert digest(ROOT/raw)==expected
    internal_links=0
    files=list((ROOT/'docs').rglob('*.md'))+list((ROOT/'reports').glob('*.md'))+[ROOT/'AGENTS.md',ROOT/'README.md']
    for path in files:
        text=path.read_text(encoding='utf-8-sig')
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',text):
            if target.startswith(('https://','http://','#')): continue
            assert (path.parent/target.split('#')[0]).exists(), (str(path),target)
            internal_links+=1
    report=(ROOT/'reports/final-report.md').read_text(encoding='utf-8')
    assert len(re.findall(r'^## \d{2} —',report,re.M))==7
    for q in range(1,8): assert f'Q{q:02}' in report
    figure_manifest=json.loads((ROOT/'reports/figure-manifest.json').read_text())
    assert len(figure_manifest['figures'])==8
    for figure in figure_manifest['figures']:
        assert figure['code'] in report and digest(ROOT/figure['path'])==figure['sha256']
        image=Image.open(ROOT/figure['path']);assert min(image.info['dpi'])>=200
    executed=nbformat.read(notebook,as_version=4)
    cells=[c for c in executed.cells if c.cell_type=='code']
    assert len(cells)==9 and all(c.execution_count is not None for c in cells)
    assert not [o for c in cells for o in c.get('outputs',[]) if o.output_type=='error']
    execution=json.loads((ROOT/'reports/notebook-execution.json').read_text())
    assert execution['external_network_attempts']==0 and execution['errors']==0
    html=BeautifulSoup((ROOT/'outputs/blockchain-analysis.html').read_text(encoding='utf-8'),'html.parser')
    old_html=BeautifulSoup((backup/'outputs/blockchain-analysis.html').read_text(encoding='utf-8'),'html.parser')
    assert html.get_text()==old_html.get_text(), 'HTML text changed'
    images=[x.get('src','') for x in html.find_all('img')]
    assert len(images)==8 and all(x.startswith('data:image/png;base64,') for x in images)
    assert images==[x.get('src','') for x in old_html.find_all('img')]
    result=dict(checked_at=datetime.now(timezone.utc).isoformat(),result='PASS',before_archive=backup.relative_to(ROOT).as_posix(),
        commands=commands,raw_files_unchanged=len(raw_before),identical_outputs=identical,
        changed_files=changed,explained_changes='Only generated timestamps/execution metadata; notebook semantic content, HTML text and embedded images, and claim values unchanged',
        numeric_claims=len(current_claims['claims']),internal_links_checked=internal_links,notebook_code_cells=len(cells),figures=8,
        external_network_attempts=0,figure_review='All reviewed at T10; hashes unchanged so no repeat visual inspection required')
    (ROOT/'reports/final-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['# Kiểm tra cuối và tái tạo — T12','',f'Thời gian UTC: {result["checked_at"]}. Kết quả: **PASS**.',
        '', '## Lệnh thực tế và bản đối chiếu','',
        f'Đã sao lưu {len(before)} đầu ra trước chạy vào `{result["before_archive"]}` (cục bộ, ngoài Git). Không tải lại nguồn.',
        'Chạy bằng interpreter `.venv`, mỗi script qua `src/run_offline.py` để chặn kết nối ngoài loopback; notebook tự chặn trong kernel mới.','',
        '| Script | Exit | Giây |','|---|---|---|']
    lines += [f'| `{c["script"]}` | {c["exit_code"]} | {c["seconds"]} |' for c in commands]
    lines += ['', '## Kết quả đối chiếu','',
        f'- {len(raw_before)} bản raw đúng SHA256 trước/sau; registry và các CSV sạch giữ nguyên.',
        '- Bảy bảng dẫn xuất, tám CSV dữ liệu hình, tám PNG, báo cáo Markdown và bảng bằng chứng không đổi hash.',
        f'- {len(current_claims["claims"])} con số đối chiếu lại bằng bảng/bộ lọc/cột và source_id: đạt. Các con số chất lượng và nhận xét cực đại năm cũng khớp.',
        '- Notebook chạy kernel mới đúng `.venv`: chín ô mã, không lỗi, không có thử kết nối ngoài máy; nội dung/đầu ra ngữ nghĩa giống bản trước.',
        '- HTML có tám ảnh PNG nhúng; nội dung chữ và ảnh giống bản trước. Timestamp sinh sổ con số và metadata thời gian thực thi notebook có thể đổi; không phải đổi kết quả phân tích.',
        f'- Kiểm tra {internal_links} liên kết nội bộ tại lúc chạy, đủ bảy bước và Q01–Q07, đủ C01–C08, DPI đạt 220.',
        '- T10 đã mở từng hình; không có hình thay đổi hash sau tái tạo nên dùng lại bằng chứng rà hình, không cần xem lặp.',
        '- Đối soát chuẩn bị: 260 tổng lưu lượng, 270 snapshot và 12 trường hợp biên; xem [preparation-checks](preparation-checks.md).',
        '', '## Hạn chế và quyền truy cập','',
        'N02 Community thiếu, Solana thiếu 75 ngày đầu, dự án không đủ chuỗi/ID và tỷ lệ ngành không đủ so sánh được giữ nguyên.',
        'Không cần API key để tái chạy local. URL ngoài mạng được giữ và truy xuất theo raw/registry; không kiểm tra lại live URL trong phiên offline.',
        'Một số nguồn trước đó gặp challenge/DNS hoặc chỉ đủ sàng lọc bằng web; giới hạn và phương thức ghi tay được ghi tại [độ phủ](data-coverage.md).',
        'Bản clone Git thiếu raw nên cần khôi phục đúng archive khi muốn chạy lại bước clean/kiểm tra hash; có thể chạy phân tích/notebook từ CSV sạch được bàn giao.',
        'Chưa chứng nhận hệ điều hành/Python khác Windows 3.12.5. Không suy bộ mẫu thành toàn cầu và không điền dữ liệu thiếu.',
        '', 'Chi tiết máy đọc: `reports/final-validation.json`; [báo cáo](final-report.md), [notebook](../notebooks/blockchain-analysis.ipynb), [tái tạo](reproduction.md).']
    (ROOT/'reports/final-validation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('PASS final validation: raw preserved; tables/figures/report stable; fresh offline notebook; all claims and links verified.')


if __name__=='__main__': main()
