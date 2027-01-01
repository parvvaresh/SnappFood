from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Application settings; each one can be overridden by an env var or backend/.env."""

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        extra="ignore",
        protected_namespaces=(),
    )

    model_path: Path = BACKEND_DIR / "model" / "lstm_model.h5"
    tokenizer_path: Path = BACKEND_DIR / "model" / "tokenizer.json"

    # JSON list, e.g. CORS_ORIGINS='["https://example.com"]'.
    # Only needed when the frontend is served from a different origin.
    cors_origins: list[str] = []


settings = Settings()
