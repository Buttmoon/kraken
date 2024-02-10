from fastapi import APIRouter, Depends
from models import Video
from starlette import status
from starlette.requests import Request

from schemas.kraken_video import (
    KrakenVideoResponse,
    KrakenVideoCreateRequest,
    KrakenVideoGetRequest
)
from services import Container

router = APIRouter(
    tags=['kraken'],
)

@router.get(
    "api/get-kraken-video/",
    status_code=status.HTTP_200_OK,
    response_model=KrakenVideoResponse,
    summary="Видео для кракена",
    description='Ручка, возвращющая конкретное видео',
    responses={404: {"description": "Not found"}}
)
async def get_kraken_video(request: Request, container: Container = Depends()):
    pass
