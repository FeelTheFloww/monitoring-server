"""
This module defines API routes for handling CPU-related data.
"""
from typing import List

from fastapi import APIRouter, Request

from domain.schemas import (
    ExceptionResponseSchema,
    GetCpuCoreResponseSchema,
    GetCpuResponseSchema,
    GetCpuSpecsResponseSchema,
    GetHistoricalMetricsResponseSchema,
)
from domain.services import CpuService, SpecsService

cpu_router = APIRouter()


@cpu_router.get(
    "/usage",
    response_model=List[GetCpuResponseSchema],
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu(request: Request) -> List[GetCpuResponseSchema]:
    """
    Route to get a list of CPU data.

    Args:
        request (Request): The incoming request.

    Returns:
        List[GetCpuResponseSchema]: A list of CPU data as per the response model.
    """
    return await CpuService().get_cpu(request.app.state.cpumonitortask)


@cpu_router.get(
    "/core",
    response_model=GetCpuCoreResponseSchema,
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_core_number(request: Request) -> GetCpuCoreResponseSchema:
    """
    Route to get the number of CPU core.

    Args:
        request (Request): The incoming request.

    Returns:
        int: number of cpu core.
    """
    return GetCpuCoreResponseSchema(number=request.app.state.cpumonitortask.num_cores)


@cpu_router.get(
    "/specs",
    response_model=GetCpuSpecsResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu_specs(request: Request) -> GetCpuSpecsResponseSchema:
    """
    Route to get CPU specifications.

    Args:
        request (Request): The incoming request.

    Returns:
        GetCpuSpecsResponseSchema: CPU specifications.
    """
    return SpecsService().get_cpu_specs()


@cpu_router.get(
    "/history",
    response_model=GetHistoricalMetricsResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu_history(
    request: Request, limit: int = 100, minutes: int = 60
) -> GetHistoricalMetricsResponseSchema:
    """
    Route to get CPU usage history.

    Args:
        request (Request): The incoming request.
        limit: Maximum number of data points to return (default: 100)
        minutes: Historical data from last N minutes (default: 60)

    Returns:
        GetHistoricalMetricsResponseSchema: Historical CPU usage data.
    """
    service = request.app.state.historical_metrics_service
    data = service.get_cpu_history(limit=limit, minutes=minutes)
    return GetHistoricalMetricsResponseSchema(
        metric_type="cpu", data=data, count=len(data)
    )
