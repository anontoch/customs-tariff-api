from fastapi import FastAPI
import sqlite3

app = FastAPI()

DB_NAME = "tariffs.db"

@app.get("/")
def home():
    return {"message": "Customs API Running"}

@app.get("/search")
def search_product(q: str):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = """
    SELECT *
    FROM tariffs
    WHERE description LIKE ?
    LIMIT 20
    """

    cursor.execute(query, (f"%{q}%",))
    rows = cursor.fetchall()

    columns = [desc[0] for desc in cursor.description]

    results = []

    for row in rows:
        results.append(dict(zip(columns, row)))

    conn.close()

    return {
        "query": q,
        "results": results
    }