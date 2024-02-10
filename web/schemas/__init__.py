import decimal
import enum
from typing import Generic, TypeVar

from pydantic import BaseModel, Field
# from pydantic.generics import GenericModel


class BaseSchema(BaseModel):
    class Config:
        from_attributes = True
        json_encoders = {
            decimal.Decimal: decimal.Decimal.__float__,
        }


class DetailSchema(BaseSchema):
    detail: str = Field(
        ...,
        title="Сообщение",
        description="Сообщение с пояснением кода-ответа",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "detail": "Какое-то информативное сообщение.",
            }
        }


class PaginatedSearch(BaseSchema):
    page: int = Field(
        1,
        title="Номер страницы",
        description="Номер текущей страницы в пагинации",
    )
    size: int = Field(
        25,
        title="Постраничный размер",
        description="Размер каждой страницы в пагинации",
    )

    @property
    def limit(self) -> int:
        return self.size

    @property
    def offset(self) -> int:
        return self.page * self.size - self.size

    class Config:
        json_schema_extra = {
            "example": {
                "page": 1,
                "size": 25,
            }
        }


class PaginatedSearchResponseMeta(BaseSchema):
    page: int = Field(
        ...,
        ge=0,
        title="Номер страницы",
        description="Номер текущей страницы в пагинации",
    )
    size: int = Field(
        ...,
        ge=0,
        title="Постраничный размер",
        description="Размер каждой страницы в пагинации",
    )
    total_count: int = Field(
        ...,
        ge=0,
        title="Число записей",
        description="Общее количество записей в базе",
    )
    total_pages: int = Field(
        ...,
        ge=0,
        title="Число страниц",
        description="Общее количество страниц",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "page": 1,
                "size": 25,
                "total_count": 75,
                "total_pages": 3,
            }
        }


T = TypeVar("T")


class PaginatedSearchResponse(BaseModel, Generic[T]):
    meta: PaginatedSearchResponseMeta = Field(
        ...,
        title="Мета-информация пагинации",
        description="Мета-информация пагинации",
    )
    data: list[T] = Field(
        ...,
        title="Список данных",
        description="Список отдаваемых данных, разделенных на страницы",
    )


class StatusResponse(BaseSchema):
    id: str = Field(
        ...,
        title="Идентификатор статуса",
        description="Идентификатор статуса в виде строки enum'а",
    )
    name: str = Field(
        ...,
        title="название статуса",
        description="Название статуса в виде строки",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "id": "created",
                "name": "Новое",
            }
        }


class ExtendedEnum(enum.Enum):
    """
    Пример:
    new = ('NEW', 'Новый')
    где: new - ключ
         NEW - значение
         Новый - описание
    """

    def __new__(cls, *args):
        if len(args) > 1:
            value, label = args
        else:
            value = args[0]
            label = value
        obj = object.__new__(cls)
        obj.label = label
        obj._value_ = value
        return obj
