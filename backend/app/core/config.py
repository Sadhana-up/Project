from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = "SkinSL Backend"
    debug: bool = False

    # BetterAuth
    better_auth_server_url: str = "http://localhost:3000"

    # Database
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/skinsl"

    # CORS
    cors_origins: list[str] = Field(
        default=["http://localhost:3000", "http://localhost:3001"]
    )

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
