from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession

from database.session import AsyncSessionLocal


async def get_session() -> AsyncIterator[AsyncSession]:
    """
    Зависимость для создания сессии и открытия транзакции в контексте корутины обрабатывающей запрос

    :rtype: AsyncSession
    """
    try:
        async with AsyncSessionLocal() as session, session.begin():
            yield session
    finally:
        await AsyncSessionLocal.remove()
