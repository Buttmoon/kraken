import multiprocessing
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    root_path: str = ""

    bind_host: str
    bind_port: str

    gunicorn_workers: int = multiprocessing.cpu_count() * 2 + 1
    gunicorn_workers_timeout: int = 60

    db_user: str
    db_pass: str
    db_host: str
    db_port: str
    db_name: str

    base_dir: Path = Path(__file__).parent

    env_name: str

    pool_size: int = 5
    pool_recycle: int = 3600
    pool_timeout: int = 10
    max_overflow: int = 10

    httpx_timeout: int = 30

    date_format: str = "%d.%m.%Y"
    datetime_format: str = f"{date_format} %H:%M"

    @property
    def bind(self):
        return f"{self.bind_host}:{self.bind_port}"

    @property
    def db_uri(self) -> str:
        return f"postgresql+psycopg2://{self._db_domain}"

    @property
    def db_uri_async(self) -> str:
        return f"postgresql+asyncpg://{self._db_domain}"

    @property
    def db_uri_sync(self) -> str:
        return f"postgresql://{self._db_domain}"

    @property
    def _db_domain(self) -> str:
        return f"{quote(self.db_user, safe='')}:{quote(self.db_pass, safe='')}@{self.db_host}:{self.db_port}/{self.db_name}"

    @property
    def max_arguments_in_query(self) -> int:
        return 32766

    model_config = SettingsConfigDict(env_file=Path(__file__).parent.parent / ".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
