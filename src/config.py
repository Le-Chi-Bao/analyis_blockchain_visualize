"""Cấu hình cục bộ; không ghi giá trị bí mật vào log."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]


def load_config(env_path=None):
    load_dotenv(dotenv_path=env_path or ROOT / '.env', override=False)
    return {'defillama_api_key': os.getenv('DEFILLAMA_API_KEY', '').strip() or None}
