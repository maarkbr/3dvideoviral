"""Configuração central lida do .env (pydantic-settings)."""
from functools import lru_cache
from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "AutoDrop OS"
    app_env: str = "development"
    cors_origins: str = "http://localhost:3000"

    database_url: str = f"sqlite:///{BACKEND_DIR / 'data' / 'autodrop.db'}"

    shopify_shop_url: str = ""
    shopify_api_version: str = "2026-10"
    shopify_access_token: str = ""
    shopify_client_id: str = ""
    shopify_client_secret: str = ""
    shopify_webhook_secret: str = ""

    ai_provider: str = "none"
    ai_model: str = ""
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    gemini_api_key: str = ""

    @field_validator("shopify_shop_url")
    @classmethod
    def _normalize_shop(cls, v: str) -> str:
        v = v.strip().lower().removeprefix("https://").removeprefix("http://")
        return v.rstrip("/")

    @field_validator("database_url")
    @classmethod
    def _resolve_sqlite_path(cls, v: str) -> str:
        # "sqlite:///./data/x.db" passa a ser relativo à pasta backend/,
        # não ao diretório de onde o servidor foi iniciado.
        prefix = "sqlite:///./"
        if v.startswith(prefix):
            return f"sqlite:///{BACKEND_DIR / v[len(prefix):]}"
        return v

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def shopify_configured(self) -> bool:
        has_auth = bool(self.shopify_access_token) or bool(
            self.shopify_client_id and self.shopify_client_secret
        )
        return bool(self.shopify_shop_url) and has_auth


@lru_cache
def get_settings() -> Settings:
    return Settings()
