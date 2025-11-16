from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    postgres_user: str = Field(default="appuser")
    postgres_password: str = Field(default="apppassword")
    postgres_db: str = Field(default="appdb")
    postgres_host: str = Field(default="db")
    postgres_port: int = Field(default=5432)
    debug: bool = Field(default=True)

    # aceptar DATABASE_URL desde .env/entorno sin causar extra_forbidden
    database_url: str | None = Field(default=None, env="DATABASE_URL")

    model_config = {
        "env_file": ".env",
        "case_sensitive": False,
        "extra": "allow"
    }

settings = Settings()

# Construir DATABASE_URL si no viene explícita y exponerla como DATABASE_URL
if not settings.database_url:
    user = settings.postgres_user or ""
    password = settings.postgres_password or ""
    auth = f"{user}:{password}@" if (user or password) else ""
    host = settings.postgres_host or "localhost"
    port = settings.postgres_port or 5432
    db = settings.postgres_db or "postgres"
    settings.database_url = f"postgresql://{auth}{host}:{port}/{db}"

# Compatibilidad: algunos módulos esperan settings.DATABASE_URL (mayúsculas)
try:
    setattr(settings, "DATABASE_URL", settings.database_url)
except Exception:
    # si por alguna razón no es posible asignar, ignorar (pero se debería poder)
    ...
