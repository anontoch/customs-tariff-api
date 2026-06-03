# customs-tariff-api

FastAPI backend for customs tariff search with SQLite and Excel import.

## Layout

| Path | Purpose |
|---|---|
| `backend/app.py` | API server |
| `backend/load_excel.py` | Import Excel into `tariffs.db` |
| `data/` | Place `Tariff-2025-2026.xlsx` here |

## Run

```powershell
cd backend
pip install -r requirements.txt
python load_excel.py
uvicorn app:app --reload
```
