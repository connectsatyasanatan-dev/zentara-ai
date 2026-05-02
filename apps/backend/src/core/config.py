import urllib.parse
from typing import List
from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class DatabaseSettings(BaseSettings):
    host: str = Field("localhost", alias="ZENTARA_DB_HOST")
    port: int = Field(5432, alias="ZENTARA_DB_PORT")
    name: str = Field("zentara_ai_db", alias="ZENTARA_DB_NAME")
    user: str = Field("zentara_app", alias="ZENTARA_DB_USER")
    password: str = Field(..., alias="ZENTARA_DB_PASSWORD")
    schema_name: str = Field("zentara", alias="ZENTARA_DB_SCHEMA")
    pool_size: int = Field(10, alias="ZENTARA_DB_POOL_SIZE")
    max_overflow: int = Field(5, alias="ZENTARA_DB_MAX_OVERFLOW")
    echo: bool = Field(False, alias="ZENTARA_DB_ECHO")

    @field_validator("port")
    def validate_port(cls, v):
        if not (1 <= v <= 65535):
            raise ValueError("Port must be between 1 and 65535")
        return v

    @property
    def encoded_password(self) -> str:
        """URL encode the password safely."""
        return urllib.parse.quote_plus(self.password)

    def get_sync_url(self) -> str:
        """Build synchronous PostgreSQL URL (psycopg2)."""
        return f"postgresql://{self.user}:{self.encoded_password}@{self.host}:{self.port}/{self.name}"

    def get_async_url(self) -> str:
        """Build asynchronous PostgreSQL URL (asyncpg)."""
        return f"postgresql+asyncpg://{self.user}:{self.encoded_password}@{self.host}:{self.port}/{self.name}"

class AppSettings(BaseSettings):
    # App Settings
    APP_NAME: str = Field("Zentara AI API", description="Name of the application")
    APP_VERSION: str = Field("0.1.0", description="Version of the application")
    ENVIRONMENT: str = Field("development", alias="ENVIRONMENT")
    DEBUG: bool = Field(True, description="Enable debug mode")

    # Database Settings object
    db: DatabaseSettings = DatabaseSettings()

    # We also keep the raw DATABASE_URL for compatibility with previous setup if needed, 
    # but we can generate it from db settings.
    @property
    def DATABASE_URL(self) -> str:
        return self.db.get_async_url()

    # Security & CORS
    CORS_ORIGINS: str = Field("http://localhost:5173", description="Comma-separated list of allowed origins")
    RATE_LIMIT_PER_MINUTE: int = Field(60, description="Rate limit requests per minute")

    # AI Provider API Keys
    GROQ_API_KEY: SecretStr | None = None
    GEMINI_API_KEY: SecretStr | None = None
    DEEPSEEK_API_KEY: SecretStr | None = None
    HUGGINGFACE_API_KEY: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

def get_settings() -> AppSettings:
    import os
    env = os.getenv("ENVIRONMENT", "development")
    env_file = f".env.{env}"
    if not os.path.exists(env_file):
        env_file = ".env"
    
    return AppSettings(_env_file=env_file)

settings = get_settings()
