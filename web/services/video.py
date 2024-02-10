from sqlalchemy import func, select
from models import Video
from web.services.base import Service


class VideoService(Service):
    async def read(self, url: str):
        return await self.session.scalar(
            select(Video).where(Video.url == url)
        )

    async def create(self, data):
        pass
