import asyncio
from json import JSONDecodeError
from random import choices
from string import ascii_letters
from typing import Union
from httpx import Response


def async_to_sync(func):
    return asyncio.get_event_loop().run_until_complete(func)


def random_name(k: int = 64) -> str:
    """
    Создаёт случайное имя заданной длины

    :param k: длина имени
    :return: имя
    """

    return "".join(choices(ascii_letters, k=k))


def get_response_data(response: Response) -> Union[dict, bytes]:
    try:
        return response.json()
    except (UnicodeDecodeError, JSONDecodeError):
        return response.content
