from fastapi import Request
from fastapi.responses import JSONResponse


async def unhandled_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """
    Handle unexpected application errors
    without exposing internal details.
    """

    return JSONResponse(
        status_code=500,
        content={
            "detail": (
                "An unexpected internal error occurred."
            )
        },
    )