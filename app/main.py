import psycopg
from fastapi import FastAPI, HTTPException

from app.config import settings
from app.tickets import router as tickets_router

app = FastAPI(title="Enterprise Agentic AI Automation Platform")
app.include_router(tickets_router)


@app.get("/health")
def health() -> dict[str, str]:
    try:
        with psycopg.connect(settings.database_url, connect_timeout=3) as conn:
            conn.execute("SELECT 1")
    except psycopg.OperationalError as exc:
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    return {"status": "ok", "database": "connected"}
