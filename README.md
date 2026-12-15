# FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic) — Saparboyeva Munisa Rasul qizi

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Saparboyeva Munisa Rasul qizi
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** II-bob · FastAPI — CRUD amallarni bajarish (model, validatsiya)
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
FastAPI + Pydantic v2 + SQLite asosida O'quvchilar va Kurslar CRUD API, interaktiv Web Dashboard, Docker va pytest testlari bilan.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `app/__init__.py`
- `app/config.py`
- `app/main.py`
- `docker-compose.yml`
- `requirements.txt`
- `tests/test_app.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
