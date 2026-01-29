from fastapi import FastAPI
from app.api.endpoints import router as api_router

app = FastAPI(title="Deribit Price Tracker")
app.include_router(api_router, prefix="/api")