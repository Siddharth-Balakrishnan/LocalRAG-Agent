from fastapi import FastAPI
from backend.api.routes import router
from backend.db.postgres import init_db

app = FastAPI(title="LocalRAG-Agent API")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
