from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.auth_routes import router as auth_router
from app.api.protected import router as protected_router

app = FastAPI(
    title=settings.app_name,
    description="SkinSL API - Skin Cancer Detection Backend with BetterAuth",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(protected_router)


@app.get("/", tags=["root"])
async def root():
    return {
        "message": "SkinSL Backend API",
        "docs": "/docs",
        "health": "/api/health",
    }
