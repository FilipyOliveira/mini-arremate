# config/crawler_config.py
import os
from pathlib import Path

# Caminhos base
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
EXPORTS_DIR = BASE_DIR / "exports"
LOGS_DIR = BASE_DIR / "logs"

# Configurações do crawler
CRAWLER_CONFIG = {
    "default_timeout": 30,
    "default_threads": 10,
    "default_depth": 3,
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "respect_robots_txt": True,
    "delay_between_requests": 1.0,  # segundos
}

# Sites para crawler (exemplo)
TARGET_SITES = {
    "test": {
        "url": "https://httpbin.org",
        "max_depth": 2,
        "allowed_domains": ["httpbin.org"]
    }
}

# Configurações de banco (se conectar com seu backend)
DATABASE_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "mini_arremate"
}
