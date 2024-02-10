from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request
from fastapi import Depends
from core.dependencies import get_session
from services.video import KrakenVideoService
from functools import cached_property



class Container:
    def __init__(self, request: Request, session: AsyncSession = Depends(get_session)):
        self.request = request
        self.session = session

    @cached_property
    def kraken_video(self) -> KrakenVideoService:
        return KrakenVideoService(self.request, self.session)
