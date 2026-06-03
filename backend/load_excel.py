import pandas as pd
import sqlite3
from pathlib import Path

# Load Excel file (place Tariff-2025-2026.xlsx in repo data/ folder)
file_path = Path(__file__).resolve().parent.parent / "data" / "Tariff-2025-2026.xlsx"

df = pd.read_excel(file_path)

# Clean column names
df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]

# Connect SQLite
conn = sqlite3.connect("tariffs.db")

# Save to database
df.to_sql("tariffs", conn, if_exists="replace", index=False)

conn.close()

print("Database created successfully!")