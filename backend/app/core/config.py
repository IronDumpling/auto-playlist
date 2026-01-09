"""
Application configuration using Pydantic Settings
"""
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:1947", "chrome-extension://*"],
        description="Allowed CORS origins",
    )

    # Spotify Configuration
    SPOTIFY_CLIENT_ID: str = Field(..., description="Spotify Client ID")
    SPOTIFY_CLIENT_SECRET: str = Field(..., description="Spotify Client Secret")
    SPOTIFY_REDIRECT_URI: str = Field(
        default="http://localhost:8000/api/v1/auth/callback",
        description="Spotify OAuth redirect URI",
    )

    # Redis Configuration
    REDIS_URL: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection URL",
    )
    REDIS_PASSWORD: str | None = Field(default=None, description="Redis password")

    # AI Configuration
    OPENAI_API_KEY: str | None = Field(default=None, description="OpenAI API Key")
    ANTHROPIC_API_KEY: str | None = Field(
        default=None, description="Anthropic API Key"
    )
    AI_MODEL: str = Field(
        default="gpt-4o", description="AI model to use (gpt-4o or claude-3-5-haiku)"
    )

    # Application Settings
    DEBUG: bool = Field(default=False, description="Debug mode")
    LOG_LEVEL: str = Field(default="INFO", description="Logging level")


settings = Settings()
