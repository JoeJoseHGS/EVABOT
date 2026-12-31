
from fastapi import FastAPI

from app.api.router import router

app = FastAPI(
    title="EVABOT",
    description="Enterprise Employee Assistant API",
    version="0.1.0"
)

app.include_router(
    router,
    prefix="/api/v1"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "EVABOT"
    }
