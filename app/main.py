
from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="EVABOT Employee Profile API",
    description="Employee profile and policy API for EVABOT.",
    version="0.1.0",
)

app.include_router(router)
