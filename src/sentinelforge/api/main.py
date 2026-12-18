"""FastAPI application entry point for SentinelForge."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from sentinelforge.api.routes import router

app = FastAPI(title="SentinelForge API", version="0.1.0")
app.include_router(router)


@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Return validation metadata without echoing submitted event contents."""

    del request
    safe_errors = [
        {
            "type": error["type"],
            "loc": error["loc"],
            "msg": error["msg"],
        }
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": safe_errors})


__all__ = ["app"]
