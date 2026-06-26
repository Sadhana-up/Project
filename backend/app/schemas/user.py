from pydantic import BaseModel


class UserProfileResponse(BaseModel):
    id: str
    bio: str | None = None
    skin_type: str | None = None
    preferences: dict | None = None


class HealthResponse(BaseModel):
    status: str
    service: str
    auth_server: str
