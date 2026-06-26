from fastapi import APIRouter, Depends
from app.core.auth import CurrentUser
from app.schemas.auth import user_to_dict

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/health")
async def health_check():
    return {"status": "ok", "service": "skinsl-backend"}


@router.get("/dashboard")
async def dashboard(user: CurrentUser):
    """Protected dashboard endpoint - requires valid BetterAuth JWT."""
    return {
        "message": f"Welcome to your dashboard, {user.name or user.email}!",
        "user": user_to_dict(user),
        "features": [
            "Skin analysis history",
            "AI-powered recommendations",
            "Progress tracking",
        ],
    }


@router.get("/analysis/history")
async def analysis_history(user: CurrentUser):
    """Protected endpoint - user's analysis history."""
    return {
        "user_id": user.id,
        "analyses": [],
        "total": 0,
    }
