import logging

from fastapi import HTTPException
from sqlalchemy import insert, select
from starlette import status

from models import Video
from schemas.kraken_video import (
    KrakenVideoCreateRequest,
    KrakenVideoGetRequest,
    KrakenVideoResponse,
)
from services.base import Service


class KrakenVideoService(Service):
    async def list(self):
        videos = await self.session.scalars(
            select(Video)
        )
        return [KrakenVideoResponse.model_validate(r) for r in videos]

    async def get(self, data: KrakenVideoGetRequest):
        if not (data.youtube_id or data.url):
            raise HTTPException(422, "Provide youtube_id or url")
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

        logging.getLogger(__name__).info(f"Выполнен запрос на получение видео для кракена {query.id}")
        return KrakenVideoResponse.model_validate(query)

    # TODO Переписать при расширении функционала
    async def create(self, data: KrakenVideoCreateRequest):
        video = await self.session.scalar(
            insert(Video)
            .values(
                url=data.url,
                tag=data.tag,
                youtube_id=data.youtube_id,
            ).returning(Video)
        )
        logging.getLogger(__name__).info(f'Добавлено видео для кракена {video.id}')

        return KrakenVideoResponse.model_validate(video)
