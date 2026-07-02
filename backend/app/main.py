from fastapi import FastAPI
from backend.app.api.routes import router
from backend.app.core.logging import configure_logging

def create_app():
    configure_logging()
    app = FastAPI(title="Industrial AI Knowledge Assistant")
    app.include_router(router, prefix="/api")
    return app

app = create_app()
