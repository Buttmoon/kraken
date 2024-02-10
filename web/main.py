from fastapi import FastAPI
import uvicorn
from core.logger import init_logging
from database.session import async_engine
from sqlalchemy import text


def add_event_handlers(app: FastAPI):
    async def internal_():
        init_logging()

    async def check_db():
        async with async_engine.begin() as conn:
            await conn.execute(text("SELECT 1"))

    app.add_event_handler("startup", internal_)
    app.add_event_handler("startup", check_db)


def add_routers(app: FastAPI):
    pass
    # app.include_router(actor_type.router)
    # app.include_router(employee.router)
    # app.include_router(document.router)
    # app.include_router(document_type.router)
    # app.include_router(event_route.router)
    # app.include_router(event_type.router)
    # app.include_router(event_instance.router)
    # app.include_router(role.router)
    # app.include_router(internal.router)
    # app.include_router(event_log.router)
    # app.include_router(certificate.router)
    # app.include_router(files.router)
    # app.include_router(event_instance_actor.router)
    # app.include_router(param.router)
    # app.include_router(document_setting.router)
    # app.include_router(cert_order.router)
    # app.include_router(taxcom.router)
    # app.include_router(mchd.router)


def get_app():
    app = FastAPI(
        title='webservice'
    )
    add_routers(app)
    add_event_handlers(app)
    return app


if __name__ == "__main__":
    uvicorn.run("main:get_app", reload=True, factory=True)

