import psycopg
from fastapi import FastAPI, HTTPException

from app.config import settings

app = FastAPI(title="Enterprise Agentic AI Automation Platform")


@app.get("/health")
def health() -> dict[str, str]:
    try:
        with psycopg.connect(settings.database_url, connect_timeout=3) as conn:
            conn.execute("SELECT 1")
    except psycopg.OperationalError as exc:
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    return {"status": "ok", "database": "connected"}
