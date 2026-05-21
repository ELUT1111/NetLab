"""Application configuration via Pydantic Settings."""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseSettings):
    """Loaded from environment variables / .env file. All vars prefixed with NETLAB_."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="NETLAB_",
        case_sensitive=False,
    )

    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = True
    debug: bool = False

    # App
    title: str = "计算机网络交互学习平台"

    # Flow simulation
    flow_step_delay: float = Field(
        default=2.5, ge=0.1, le=30.0,
        description="Seconds between flow simulation steps",
    )

    # Paths (computed)
    @property
    def base_dir(self) -> Path:
        return Path(__file__).resolve().parent

    @property
    def templates_dir(self) -> Path:
        return self.base_dir / "templates"

    @property
    def static_dir(self) -> Path:
        return self.base_dir / "static"
