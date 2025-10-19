"""
This module initializes the FastAPI application with configuration and logging.
"""
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.config import config
from app.utils.logger import logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info("Startup initiated.")
    print(repr(config))
    yield
    logging.info("Shutdown complete.")

app = FastAPI(
        title=config.SERVICE_NAME,
        version="1.0.0",
        description="Algorithm Visualization Backend API",
        docs_url="/swagger",
        redoc_url="/docs",
        lifespan=lifespan
    )
