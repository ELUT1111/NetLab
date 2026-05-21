"""Application factory: creates and configures the FastAPI app."""

import html
import logging
import re
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import AppConfig
from app.exceptions import register_exception_handlers
from app.middleware import RequestLoggingMiddleware
from app.routers import api, pages, websocket
from app.services.data_service import DataService, _name_to_slug
from app.services.flow_service import FlowSimulationService


def _configure_logging(debug: bool) -> None:
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: init services. Shutdown: cleanup."""
    config: AppConfig = app.state.config
    data_service = DataService()
    app.state.data_service = data_service
    app.state.flow_service = FlowSimulationService(config, data_service)
    yield


def create_app(config: AppConfig | None = None) -> FastAPI:
    """Application factory. Creates and configures the FastAPI app."""
    if config is None:
        config = AppConfig()

    _configure_logging(config.debug)

    app = FastAPI(title=config.title, lifespan=lifespan, debug=config.debug)

    # Store config on app.state for DI access
    app.state.config = config

    # Templates
    templates = Jinja2Templates(directory=str(config.templates_dir))
    templates.env.filters["proto_slug"] = _name_to_slug
    templates.env.filters["highlight"] = _highlight
    app.state.templates = templates

    # Static files
    app.mount("/static", StaticFiles(directory=str(config.static_dir)), name="static")

    # Middleware
    app.add_middleware(RequestLoggingMiddleware)

    # Exception handlers
    register_exception_handlers(app)

    # Routers
    app.include_router(pages.router)
    app.include_router(api.router)
    app.include_router(websocket.router)

    return app


def _highlight(value: object, query: str) -> str:
    text = html.escape(str(value or ""))
    q = str(query or "").strip()
    if not q:
        return text
    pattern = re.compile(re.escape(html.escape(q)), re.IGNORECASE)
    return pattern.sub(lambda match: f"<mark>{match.group(0)}</mark>", text)
