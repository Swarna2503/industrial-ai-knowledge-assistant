# backend/app/main.py
from fastapi import FastAPI

from .core.config import settings
from .core.logging import configure_logging
from .core.errors import OrchestrationError, orchestration_exception_handler
from .api.routes import router as api_router


def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(title=settings.app_name)
    app.include_router(api_router, prefix="/api")
    app.add_exception_handler(OrchestrationError, orchestration_exception_handler)
    return app
    
app = create_app()
