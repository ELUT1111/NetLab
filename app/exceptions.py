"""Custom exception classes and global exception handlers."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse

logger = logging.getLogger(__name__)


class AppError(Exception):
    """Base application error."""

    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class DataNotFoundError(AppError):
    """Requested educational data not found."""

    def __init__(self, resource: str, identifier: str):
        super().__init__(message=f"{resource} '{identifier}' not found", status_code=404)


class SimulationError(AppError):
    """Flow simulation encountered an error."""

    def __init__(self, detail: str):
        super().__init__(message=f"Simulation error: {detail}", status_code=500)


def register_exception_handlers(app: FastAPI) -> None:
    """Register global exception handlers on the app."""

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        logger.warning("AppError: %s", exc.message)
        if request.url.path.startswith("/api/"):
            return JSONResponse(status_code=exc.status_code, content={"error": exc.message})
        return HTMLResponse(
            content=f"<h1>{exc.status_code}</h1><p>{exc.message}</p>",
            status_code=exc.status_code,
        )

    @app.exception_handler(404)
    async def not_found_handler(request: Request, exc):
        if request.url.path.startswith("/api/"):
            return JSONResponse(status_code=404, content={"error": "Not found"})
        return HTMLResponse(content="<h1>404</h1><p>Page not found</p>", status_code=404)

    @app.exception_handler(500)
    async def internal_error_handler(request: Request, exc):
        logger.exception("Unhandled exception")
        if request.url.path.startswith("/api/"):
            return JSONResponse(status_code=500, content={"error": "Internal server error"})
        return HTMLResponse(content="<h1>500</h1><p>Internal server error</p>", status_code=500)
