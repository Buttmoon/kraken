from asyncio import current_task

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_scoped_session,
    create_async_engine,
)
from sqlalchemy.orm import sessionmaker

from settings import settings

# sessionmaker задает единую стратегию создания сессий SQLAlchemy
# sessionmaker для доп. информации см sessionmaker.__call__()
# async_scoped_session позволяет использовать одну сессию в рамках родительской корутины
# async_scoped_session нужен для session-per-request pattern

db_config = {
    "pool_size": settings.pool_size,
    "max_overflow": settings.max_overflow,
    "pool_recycle": settings.pool_recycle,
    "pool_timeout": settings.pool_timeout,
    "pool_pre_ping": True,
}

engine = create_engine(settings.db_uri_sync, **db_config)

async_engine = create_async_engine(settings.db_uri_async, **db_config)
async_session = sessionmaker(async_engine, class_=AsyncSession, future=True)
AsyncSessionLocal = async_scoped_session(async_session, current_task)
