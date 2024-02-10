from fastapi import HTTPException
from sqlalchemy import func, select, delete, insert
from starlette import status

from models import Video
from web.services.base import Service
from web.schemas.kraken_video import KrakenVideoGetRequest, KrakenVideoResponse, KrakenVideoCreateRequest
import logging
from sqlalchemy.orm import selectinload


class KrakenVideoService(Service):
    async def list(self):
        query = select(Video)
        result = await self.session.scalar(query.options(selectinload(Video.id)))
        return [KrakenVideoResponse.from_orm(r) for r in result]

    async def get(self, data: KrakenVideoGetRequest):
        if data.get('youtube_id'):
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

        video_id = await self.session.scalar(
            insert(Video)
            .values(
                url=data.url,
                tag=data.tag if data.get('tag') else "",
                youtube_id=data.youtube_id if data.get('youtube_id') else ""
            ).returning(Video)
        )
        logging.info(f'Добавлено видео для кракена {video_id}')

        query = await self.session.scalar(
            select(Video).where(Video.id == video_id)
        )

        return KrakenVideoResponse.from_orm(query)
