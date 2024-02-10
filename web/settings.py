import multiprocessing
import os
from functools import lru_cache
from pathlib import Path
from pydantic.v1 import BaseSettings
from dotenv import load_dotenv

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

    pool_size: int = 600
    pool_recycle: int = 3600
    pool_timeout: int = 100
    max_overflow: int = 100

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
        return f"{self.db_user}:{self.db_pass}@{self.db_host}:{self.db_port}/{self.db_name}"

    @property
    def max_arguments_in_query(self) -> int:
        return 32766

    class Config:
        env_file = Path(__file__).parent.parent / ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
