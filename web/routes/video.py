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
    "/api/list-kraken-videos/",
    status_code=status.HTTP_200_OK,
    response_model=list[KrakenVideoResponse],
    summary="Видео для кракена",
    description='Ручка, возвращющая лист видео',
    responses={}
)
async def list_kraken_videos(
        request: Request, container: Container = Depends()
):
    print("__here")
    return await container.kraken_video.list()


@router.get(
    "/api/kraken-video/",
    status_code=status.HTTP_200_OK,
    response_model=KrakenVideoResponse,
    summary="Видео для кракена",
    description='Ручка, возвращющая конкретное видео',
    responses={404: {"description": "Not found"}}
)
async def get_kraken_vide(
        request: KrakenVideoGetRequest = Depends(),  container: Container = Depends()
):
    return await container.kraken_video.get(request)


@router.post(
    '/api/kraken-video/',
    status_code=status.HTTP_201_CREATED,
    response_model=KrakenVideoResponse,
    responses={}
)
async def add_kraken_video(
        request: KrakenVideoCreateRequest, container: Container = Depends()
):
    return await container.kraken_video.create(request)
