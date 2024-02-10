from pydantic import Field

from schemas import BaseSchema
from typing import Optional, Union


class KrakenVideoGetRequest(BaseSchema):
    url: Optional[Union[str, None]] = Field(
        None,
        title='Ссылка на видео',
        description='Ссылка на видео',
    )
    youtube_id: Optional[Union[str, None]] = Field(
        None,
        title='Уникальный идентификатор видео',
        description='Уникальный идентификатор видео на ютубе',
    )

    class Config:
        json_schema_extra = {
            "example": {
                "url": "https://www.example.com",
                "youtube_id": "Dsa3w-Wsda",
            }
        }


class KrakenVideoResponse(BaseSchema):
    url: str = Field(
        ...,
        title='Ссылка на видео',
        description='Ссылка на видео',
    )
    tag: Optional[Union[str, None]] = Field(
        None,
        title='Поисковой запрос',
        description='Поисковой запрос для поиска видео',
    )
    youtube_id: Optional[Union[str, None]] = Field(
        None,
        title='Уникальный идентификатор видео',
        description='Уникальный идентификатор видео на ютубе',
    )

    class Config:
        json_schema_extra = {
            "example": {
                "url": "https://www.example.com",
                "tag": "Search for beat",
                "youtube_id": "Dsa3w-Wsda",
            }
        }


class KrakenVideoCreateRequest(KrakenVideoResponse):
    pass
