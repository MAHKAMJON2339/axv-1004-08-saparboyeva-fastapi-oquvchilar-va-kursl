# Loyiha: FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic)
# Muallif: Saparboyeva Munisa Rasul qizi (1004-guruh, 10-sinf)
import os
from pathlib import Path

APP_NAME = os.getenv("APP_NAME", "FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic)")
APP_AUTHOR = "Saparboyeva Munisa Rasul qizi"
DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "courses.db"
