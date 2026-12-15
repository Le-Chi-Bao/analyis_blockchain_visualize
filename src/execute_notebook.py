"""Chạy kernel mới bằng đúng interpreter gọi script; xuất notebook và HTML có ảnh nhúng."""
import hashlib
import json
import sys
from datetime import datetime, timezone
import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from jupyter_client import KernelManager
from config import ROOT


def main():
    path=ROOT/'notebooks/blockchain-analysis.ipynb'
    notebook=nbformat.read(path,as_version=4)
    # Chọn interpreter .venv hiện tại, không phụ thuộc kernel Python hệ thống của người dùng.
    manager=KernelManager(kernel_name='python3')
    manager.kernel_spec.argv[0]=sys.executable
    client=NotebookClient(notebook,km=manager,timeout=180,resources={'metadata':{'path':str(path.parent)}})
    try:
        client.execute()
    finally:
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
    code_cells=[c for c in notebook.cells if c.cell_type=='code']
    assert all(c.execution_count is not None for c in code_cells)
    assert all(o.output_type!='error' for c in code_cells for o in c.get('outputs',[]))
    text='\n'.join(o.get('text','') for c in code_cells for o in c.get('outputs',[]))
    assert 'no external network attempts' in text
    nbformat.write(notebook,path)
    exporter=HTMLExporter();exporter.embed_images=True;exporter.mathjax_url='';exporter.require_js_url=''
    html,_=exporter.from_notebook_node(notebook,resources={'metadata':{'path':str(path.parent)}})
    output=ROOT/'outputs/blockchain-analysis.html';output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(html,encoding='utf-8')
    report=dict(executed_at=datetime.now(timezone.utc).isoformat(),interpreter=sys.executable,
        code_cells=len(code_cells),errors=0,kernel='fresh',external_network_attempts=0,
        notebook_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),html_sha256=hashlib.sha256(output.read_bytes()).hexdigest())
    (ROOT/'reports/notebook-execution.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f'PASS: fresh kernel executed {len(code_cells)} code cells, zero errors, external network blocked; exported embedded HTML.')


if __name__=='__main__': main()
