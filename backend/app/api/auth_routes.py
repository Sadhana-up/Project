from typing import Annotated
from fastapi import APIRouter, Depends
from fastapi_betterauth import User

from app.core.auth import CurrentUser, require_active_user
from app.schemas.auth import user_to_dict

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.get("/me")
async def get_current_user(user: CurrentUser):
    """Get the currently authenticated user's profile."""
    return user_to_dict(user)


@router.get("/profile")
async def get_profile(user: User = Depends(require_active_user)):
    """Get full user profile (requires active account)."""
    return {
        "user": user_to_dict(user),
        "message": "Full profile access granted",
    }


@router.get("/protected")
async def protected_route(user: User = Depends(require_active_user)):
    """Example of a protected route that requires authentication."""
    return {
        "message": f"Hello {user.name or user.email}! This is a protected endpoint.",
        "user_id": user.id,
    }
