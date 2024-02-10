from typing import Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request

from core.logger import get_logger

logger = get_logger(__name__)


class Service:
    def __init__(self, request: Optional[Request], session: AsyncSession):
        self.request = request
        self.session = session

    async def _get_query_count(self, query) -> int:
        return await self.session.scalar(
            select(func.count()).select_from(query.subquery())
        )
