# main.py
from fastapi import FastAPI
from core.logging import setup_logging, logger
from core.config import settings

def create_app() -> FastAPI:
    setup_logging(settings.LOG_LEVEL)
    logger.info("Starting FastAPI application")

    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description="Open-source MetroCluster-like system API",
    )

    # Include routers
    # app.include_router(api_router)

    @app.get("/health")
    def health_check():
        return {"status": "ok", "version": settings.VERSION}

    return app

app = create_app()

