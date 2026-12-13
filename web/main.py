from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from sqlalchemy import text

from core.logger import init_logging
from database.session import async_engine
from routes import (
    video,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        init_logging()
        async with async_engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        yield
    finally:
        await async_engine.dispose()


def add_routers(app: FastAPI):
    app.include_router(video.router)


def get_app():
    app = FastAPI(
        title='Video metadata', lifespan=lifespan
    )
    add_routers(app)
    return app


if __name__ == "__main__":
    uvicorn.run("main:get_app", reload=True, factory=True)

