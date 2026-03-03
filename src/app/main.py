from fastapi import FastAPI

from src.app.jobs_routes import router as jobs_router
from src.domain.storage import store

app = FastAPI(title="job-pipeline-api", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/dev/reset")
def reset() -> dict[str, str]:
    store.reset()
    return {"status": "reset"}


app.include_router(jobs_router)