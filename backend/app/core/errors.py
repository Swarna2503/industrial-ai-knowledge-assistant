# backend/app/core/errors.py
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import status

from .logging import get_logger

logger = get_logger(__name__)


class OrchestrationError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message


async def orchestration_exception_handler(
    request: Request, exc: OrchestrationError
) -> JSONResponse:
    logger.error("Orchestration error: %s", exc.message)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": exc.message},
    )
