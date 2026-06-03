# Customs Backend

FastAPI backend for searching tariff descriptions stored in SQLite.

## Code Files

| File | What it does |
|---|---|
| `app.py` | Defines `/` and `/search?q=...`; searches the `tariffs` table by description and returns up to 20 rows. |
| `load_excel.py` | Reads `../data/Tariff-2025-2026.xlsx`, cleans column names, and writes the `tariffs` table into `tariffs.db`. |

## Data and Config

| File | Purpose |
|---|---|
| `requirements.txt` | Backend dependencies. |
| `tariffs.db` | SQLite database used by `app.py`. |

## Run

```powershell
pip install -r requirements.txt
python load_excel.py
uvicorn app:app --reload
```

Search example: `http://127.0.0.1:8000/search?q=steel`
