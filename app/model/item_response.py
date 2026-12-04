from app.model.base_response import BaseResponse


class ItemResponse(BaseResponse):
    """Item model for the API."""

    item_id: str
    name: str
    description: str | None = None
    price: float
    tax: float | None = None