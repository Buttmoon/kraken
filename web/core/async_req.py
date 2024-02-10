from uuid import uuid4

from fastapi import HTTPException
from httpx import AsyncClient, HTTPError
from starlette import status

from core import get_response_data
from core.logger import get_logger
from settings import settings

logger = get_logger(__name__)


async def async_request(method, *args, show_log: bool = True, **kwargs):
    async with AsyncClient(timeout=settings.httpx_timeout) as client:
        response, req_id = None, uuid4()
        try:
            if show_log:
                logger.info(f"Request {req_id}: {kwargs}")

            response = await getattr(client, method)(*args, **kwargs)
            response.raise_for_status()
            data = get_response_data(response)

            if show_log:
                logger.info(f"Response {req_id}: ({response.status_code}) {data}")

            return data

        except HTTPError as exc:
            if hasattr(exc, "response"):
                logger.error(
                    f"Error response {req_id}: {exc.response.status_code} while requesting {exc.request.url!r} "
                    f"with [{kwargs}]. Content - {get_response_data(response) if response is not None else exc}."
                )
            else:
                logger.error(f"Error response {req_id}: {type(exc)}. Content - {exc}")

            raise HTTPException(status.HTTP_400_BAD_REQUEST)
