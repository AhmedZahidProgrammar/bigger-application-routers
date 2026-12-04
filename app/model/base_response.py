from pydantic import BaseModel


class BaseResponse(BaseModel):
    """Fields shared by every API response, success or error."""

    message: str
    status_code: int
