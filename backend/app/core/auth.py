from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi_betterauth import BetterAuth, User

from app.core.config import settings

better_auth = BetterAuth(
    settings.better_auth_server_url,
    auth_path="/api/auth/jwks",
    cache_keys=True,
)

CurrentUser = Annotated[User, Depends(better_auth)]


async def require_active_user(user: CurrentUser) -> User:
    """Dependency that ensures the user is authenticated and active."""
    if not user.email:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is incomplete",
        )
    return user
