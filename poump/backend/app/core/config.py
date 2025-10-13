from pydantic import AnyHttpUrl
from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Poump"
    API_V1_STR: str = "/api/v1"

    # Environment specific settings
    DATABASE_URL: str
    REDIS_URL: Optional[str] = None
    SECRET_KEY: str

    # Meta API Credentials
    THREADS_APP_ID: Optional[str] = None
    THREADS_APP_SECRET: Optional[str] = None
    THREADS_ACCESS_TOKEN: Optional[str] = None
    INSTAGRAM_APP_ID: Optional[str] = None
    INSTAGRAM_APP_SECRET: Optional[str] = None
    INSTAGRAM_ACCESS_TOKEN: Optional[str] = None
    FACEBOOK_APP_ID: Optional[str] = None
    FACEBOOK_APP_SECRET: Optional[str] = None
    FACEBOOK_ACCESS_TOKEN: Optional[str] = None

    # AI Service Keys
    GEMINI_API_KEY: Optional[str] = None
    OPENROUTER_API_KEY: Optional[str] = None

    # Re-Human Interaction System
    REHUMAN_REPLY_FREQUENCY: float = 0.5  # 0.0 to 1.0
    REHUMAN_PERSONALIZATION_LEVEL: float = 0.7 # 0.0 to 1.0

    # Keep-Alive Ping
    KEEP_ALIVE_PING_INTERVAL: int = 10 # in minutes
    KEEP_ALIVE_ENDPOINT: Optional[AnyHttpUrl] = None

    # Rate Limiting
    FACEBOOK_RATE_LIMIT_HOURLY: int = 200

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8 # 8 days
    # CORS
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()