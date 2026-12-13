import asyncio

from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


def test_catalog(tmp_path, monkeypatch):
    for key in ("db_user", "db_pass", "db_name", "env_name", "bind_host"):
        monkeypatch.setenv(key.upper(), "test")
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "5432")
    monkeypatch.setenv("BIND_PORT", "8000")
    from sqlalchemy.ext.asyncio import async_scoped_session
    from sqlalchemy.pool import NullPool

    import main
    from core import dependencies
    from database.database import Base

    engine = create_async_engine(f"sqlite+aiosqlite:///{tmp_path / 'test.db'}", poolclass=NullPool)
    sessions = async_scoped_session(async_sessionmaker(engine), asyncio.current_task)
    monkeypatch.setattr(main, "async_engine", engine)
    monkeypatch.setattr(dependencies, "AsyncSessionLocal", sessions)

    async def prepare():
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

    asyncio.run(prepare())
    route = "/api/kraken-video/"
    with TestClient(main.get_app()) as client:
        for key in ("first", "second"):
            data = {"url": f"https://example.org/{key}", "youtube_id": key}
            assert client.post(route, json=data).status_code == 201
        assert len(client.get("/api/list-kraken-videos/").json()) == 2
        assert client.get(route, params={"youtube_id": "first"}).json()["url"].endswith("/first")
        assert client.get(route, params={"url": "https://example.org/second"}).json()["youtube_id"] == "second"
        assert client.get(route, params={"youtube_id": "missing"}).status_code == 404
        assert client.get(route).status_code == 422
        assert not sessions.registry.registry
