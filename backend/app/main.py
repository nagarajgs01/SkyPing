from app.api.aircraft import router as aircraft_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.push import router as push_router

app = FastAPI(
    title="SkyPing API",
    description="Intelligent aircraft visibility engine",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:4173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

app.include_router(push_router)
app.include_router(aircraft_router)


@app.get("/")
async def root():
    return {
        "application": "SkyPing",
        "version": "0.1.0",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "skyping-backend"
    }
