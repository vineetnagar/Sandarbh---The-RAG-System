from pathlib import Path
from urllib.parse import quote_plus

from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    app_name: str = "Sandarbh RAG API"

    postgres_user: str
    postgres_password: str
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str

    secret_key: str

    llm_provider: str = "ollama"
    llm_model: str = "llama3.2"
    llm_api_key: str = ""

    upload_dir: str = "storage/uploads"
    max_upload_mb: int = 20
    frontend_url: str = "http://localhost:3000"
    redis_url: str = "redis://localhost:6379/0"

    max_chunk_distance: float = 0.6

    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

    @property
    def database_url(self) -> str:
        password = quote_plus(self.postgres_password)
        return (
            f"postgresql+psycopg://{self.postgres_user}:{password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def storage_root(self) -> Path:
        base = Path(self.upload_dir)
        if not base.is_absolute():
            base=Path(__file__).resolve().parents[2] / base
        return base.resolve()


settings = Settings()