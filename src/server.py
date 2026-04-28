"""
This module contains a FastAPI application with various routes and middleware.

It initializes the FastAPI app, sets up routers, event listeners, and exception handlers, and
creates a monitoring thread for fetching metrics.
"""
import threading
from contextlib import asynccontextmanager
from typing import List

from fastapi import FastAPI, Request
from fastapi.middleware import Middleware
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api import router
from api.default.default import default_router
from api.logs import logs_router
from core.config import get_config
from core.exceptions import CustomExceptionError as CustomException
from domain.services import HistoricalMetricsService
from monitor import (
    CpuMonitorTask,
    DiskMonitorTask,
    NetworkMonitorTask,
    RamMonitorTask,
)


def init_routers(fastapi: FastAPI) -> None:
    """Initialize API routers."""
    fastapi.include_router(default_router)
    fastapi.include_router(router)
    fastapi.include_router(logs_router)


def init_listeners(fastapi: FastAPI) -> None:
    """Initialize event listeners and exception handlers."""

    @fastapi.exception_handler(CustomException)
    async def custom_exception_handler(_request: Request, exc: CustomException):
        return JSONResponse(
            status_code=exc.code,
            content={"error_code": exc.error_code, "message": exc.message},
        )


@asynccontextmanager
async def on_start_up(fastapi: FastAPI):
    """
    Start the monitoring tasks when the FastAPI application starts up.
    """
    fastapi.state.historical_metrics_service = HistoricalMetricsService()
    fastapi.state.cpumonitortask = CpuMonitorTask(
        historical_service=fastapi.state.historical_metrics_service
    )
    fastapi.state.rammonitortask = RamMonitorTask(
        historical_service=fastapi.state.historical_metrics_service
    )
    fastapi.state.diskmonitortask = DiskMonitorTask()
    fastapi.state.networkmonitortask = NetworkMonitorTask()
    print("Starting monitor tasks...")
    cpu_thread = threading.Thread(target=fastapi.state.cpumonitortask.monitor, daemon=True)
    cpu_thread.start()

    ram_thread = threading.Thread(
        target=fastapi.state.rammonitortask.monitor,
        daemon=True,
    )
    ram_thread.start()
    disk_thread = threading.Thread(target=fastapi.state.diskmonitortask.monitor, daemon=True)
    disk_thread.start()
    network_thread = threading.Thread(
        target=fastapi.state.networkmonitortask.monitor, daemon=True
    )
    network_thread.start()
    yield


def make_middleware() -> List[Middleware]:
    """Create and return middleware components."""
    middleware = [
        Middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        ),
    ]
    return middleware


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    config = get_config()

    fastapi = FastAPI(
        title=config.title,
        description=config.description,
        version=config.version,
        docs_url="/docs",
        redoc_url="/redoc",
        middleware=make_middleware(),
        lifespan=on_start_up,
    )

    fastapi.state.version = config.version
    init_routers(fastapi)
    init_listeners(fastapi)

    return fastapi


app = create_app()
