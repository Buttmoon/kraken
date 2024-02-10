from web.schemas import BaseSchema
from typing import Optional


class KrakenVideoResponse(BaseSchema):
    url: str
    tag: Optional[str]
    youtube_id: Optional[str]

    class Config:
        schema_extra = {
            "example": {
                "url": "https://www.example.com",
                "tag": "Search for beat",
                "youtube_id": "Dsa3w-Wsda",
            }
        }

