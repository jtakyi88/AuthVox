from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "dev"
    secret_key: str = "change-me"
    access_token_ttl_minutes: int = 30

    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/authvox"
    redis_url: str = "redis://redis:6379/0"
    s3_bucket: str = "authvox-audio"

    cors_origins: list[str] = ["http://localhost:3001", "http://localhost:3002"]

    enrollment_min_confidence: float = 0.82
    voice_match_threshold: float = 0.84
    quick_voice_match_threshold: float = 0.87
    otp_ttl_seconds: int = 180


settings = Settings()
