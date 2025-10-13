from pydantic import AnyHttpUrl, field_validator
from pydantic_settings import BaseSettings
from typing import List, Optional, Union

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
    REHUMAN_REPLY_FREQUENCY: float = 0.5
    REHUMAN_PERSONALIZATION_LEVEL: float = 0.7

    # Keep-Alive Ping
    KEEP_ALIVE_PING_INTERVAL: int = 10
    KEEP_ALIVE_ENDPOINT: Optional[AnyHttpUrl] = None

    # Rate Limiting
    FACEBOOK_RATE_LIMIT_HOURLY: int = 200

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8

    # CORS
    BACKEND_CORS_ORIGINS: Union[List[AnyHttpUrl], str] = []

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()