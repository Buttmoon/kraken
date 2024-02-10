from fastapi import HTTPException
from sqlalchemy import select, delete, insert
from starlette import status

from models import Video
from services.base import Service
from schemas.kraken_video import KrakenVideoGetRequest, KrakenVideoResponse, KrakenVideoCreateRequest
import logging


class KrakenVideoService(Service):
    async def list(self):
        videos = await self.session.scalars(
            select(Video)
        )
        return [KrakenVideoResponse.from_orm(r) for r in videos]

    async def get(self, data: KrakenVideoGetRequest):
        if data.youtube_id:
            query = await self.session.scalar(
                select(Video).where(Video.youtube_id == data.youtube_id)
            )
        else:
            query = await self.session.scalar(
                select(Video).where(Video.url == data.url)
            )
        if not query:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND, "Видео не найдено"
            )

        logging.info(f"Выполнен запрос на получение видео для кракена {query}")
        return KrakenVideoResponse.from_orm(query)

    # TODO Переписать при расширении функционала
    async def create(self, data: KrakenVideoCreateRequest):
        await self.session.execute(
            delete(Video).where(Video.url != data.url)
        )

        video = await self.session.scalar(
            insert(Video)
            .values(
                url=data.url,
                tag=data.tag,
                youtube_id=data.youtube_id,
            ).returning(Video)
        )
        logging.info(f'Добавлено видео для кракена {video.id}')

        return KrakenVideoResponse.from_orm(video)
