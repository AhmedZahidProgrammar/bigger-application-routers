from pydantic import ConfigDict

from .base_response import BaseResponse


class ErrorResponse(BaseResponse):
    """Error response. main.py's exception handler returns HTTPExceptions in this shape."""

    errors: list[str] | None = None
    error: dict | list[dict] | None = None
    stacktrace: list[str] | None = None  # only filled in development

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [{"message": "Item not found", "status_code": 404}]
        }
    )
