from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request
from fastapi import Depends
from core.dependencies import get_session


class Container:
    def __init__(self, request: Request, session: AsyncSession = Depends(get_session)):
        self.request = request
        self.session = session
