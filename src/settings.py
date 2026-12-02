import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_URL = os.environ.get(
    "OSPLUS_DATABASE_URL",
    "postgresql://localhost:5432/osplus_simulation",
)

CUSTOMER_API_URL = os.environ.get(
    "CUSTOMER_API_URL",
    "http://127.0.0.1:8000",
)

DATABASE_PATH = PROJECT_ROOT / "osplus_local.db"
SQL_DIR = PROJECT_ROOT / "sql"

CODEX_CONFIG_PATH = Path.home() / ".codex" / "config.toml"
MCP_SERVER_NAME = "userstory"
