"""FastAPI dependency injection providers."""

from fastapi import Request
from fastapi.templating import Jinja2Templates

from app.config import AppConfig
from app.services.data_service import DataService
from app.services.flow_service import FlowSimulationService


def get_config(request: Request) -> AppConfig:
    return request.app.state.config


def get_templates(request: Request) -> Jinja2Templates:
    return request.app.state.templates


def get_data_service(request: Request) -> DataService:
    return request.app.state.data_service


def get_flow_service(request: Request) -> FlowSimulationService:
    return request.app.state.flow_service
