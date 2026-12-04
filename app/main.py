import os
import traceback

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from .model.error_response import ErrorResponse
from .routers import items, users

# `fastapi dev` sets FASTAPI_ENV=development; never expose stack traces otherwise.
DEBUG = os.getenv("FASTAPI_ENV") == "development"

app = FastAPI()

app.include_router(users.router)
app.include_router(items.router)


def get_stacktrace(exc: Exception) -> list[str] | None:
    if not DEBUG:
        return None
    lines = traceback.format_exception(type(exc), exc, exc.__traceback__)
    return [line.rstrip() for chunk in lines for line in chunk.splitlines()]


def error_json(
    exc: Exception, status_code: int, message: str, headers: dict | None = None
) -> JSONResponse:
    body = ErrorResponse(
        message=message,
        status_code=status_code,
        stacktrace=get_stacktrace(exc),
    )
    return JSONResponse(
        status_code=status_code,
        content=body.model_dump(exclude_none=True),
        headers=headers,
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return error_json(exc, exc.status_code, str(exc.detail), exc.headers)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    return error_json(exc, 500, "Internal server error")
