from fastapi import FastAPI
import uvicorn
from core.logger import init_logging
from database.session import async_engine
from sqlalchemy import text
from routes import (
    video,
)


def add_event_handlers(app: FastAPI):
    async def internal_():
        init_logging()

    async def check_db():
        async with async_engine.begin() as conn:
            await conn.execute(text("SELECT 1"))

    app.add_event_handler("startup", internal_)
    app.add_event_handler("startup", check_db)


def add_routers(app: FastAPI):
    app.include_router(video.router)


def get_app():
    app = FastAPI(
        title='webservice'
    )
    add_routers(app)
    add_event_handlers(app)
    return app


if __name__ == "__main__":
    uvicorn.run("main:get_app", reload=True, factory=True)

