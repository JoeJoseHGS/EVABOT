
from fastapi import FastAPI

app = FastAPI(
    title="EVABOT",
    description="Enterprise Employee Assistant API",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "EVABOT"
    }
