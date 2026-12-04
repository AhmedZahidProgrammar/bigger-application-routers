from typing import Generic, TypeVar

from .base_response import BaseResponse

T = TypeVar("T")


class SuccessResponse(BaseResponse, Generic[T]):
    """Successful response. Use as SuccessResponse[YourModel] to type `data`."""

    data: T | None = None
    pagination: dict | None = None

    model_config = {
        "json_schema_extra": {
            "examples": [{"message": "OK", "status_code": 200, "data": {}}]
        }
    }
