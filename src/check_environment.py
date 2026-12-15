"""Kiểm tra môi trường không đọc .env thật; hình thử nằm trong thư mục tạm."""
import json
import os
import platform
import tempfile
from pathlib import Path
import importlib.metadata as meta
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager, ft2font
import pandas, numpy, requests, seaborn, nbformat, nbconvert, dotenv
from config import load_config


def main():
    previous = os.environ.pop('DEFILLAMA_API_KEY', None)
    try:
        with tempfile.TemporaryDirectory() as folder:
            env = Path(folder) / '.env'
            assert load_config(env)['defillama_api_key'] is None
            env.write_text('DEFILLAMA_API_KEY=file_test_value\n', encoding='utf-8')
            os.environ['DEFILLAMA_API_KEY'] = 'process_test_value'
            assert load_config(env)['defillama_api_key'] == 'process_test_value'
            os.environ['DEFILLAMA_API_KEY'] = ''
            assert load_config(env)['defillama_api_key'] is None
            del os.environ['DEFILLAMA_API_KEY']
            env.write_text('DEFILLAMA_API_KEY=\n', encoding='utf-8')
            assert load_config(env)['defillama_api_key'] is None
            text = 'Blockchain và tài sản số — Chuỗi cung ứng, tỷ lệ áp dụng'
            font = font_manager.findfont('DejaVu Sans', fallback_to_default=False)
            glyphs = ft2font.FT2Font(font).get_charmap()
            assert all(ord(c) in glyphs for c in text if not c.isspace())
            fig, ax = plt.subplots()
            ax.set_title(text, fontfamily='DejaVu Sans')
            fig.savefig(Path(folder) / 'vietnamese.png')
            plt.close(fig)
            assert (Path(folder) / 'vietnamese.png').stat().st_size > 0
    finally:
        os.environ.pop('DEFILLAMA_API_KEY', None)
        if previous is not None:
            os.environ['DEFILLAMA_API_KEY'] = previous
    versions = {p: meta.version(p) for p in ['pandas','numpy','requests','matplotlib','seaborn','jupyter','nbformat','nbconvert','python-dotenv']}
    print(json.dumps({'python': platform.python_version(), 'packages': versions,
                      'checks': 'imports, config precedence/missing/empty, Vietnamese glyphs and PNG: PASS'}, indent=2))


if __name__ == '__main__':
    main()
