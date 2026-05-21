"""Startup script for the Computer Network Interactive Learning Platform."""

import uvicorn
from app.config import AppConfig


def main():
    config = AppConfig()
    uvicorn.run(
        "app.factory:create_app",
        host=config.host,
        port=config.port,
        reload=config.reload,
        factory=True,
    )


if __name__ == "__main__":
    main()
