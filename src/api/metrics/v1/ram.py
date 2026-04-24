"""
This module defines API routes for handling RAM-related data.
"""
from typing import List
from fastapi import APIRouter, Request
from domain.schemas import (
    ExceptionResponseSchema,
    GetRamResponseSchema,
    GetRamGigaResponseSchema,
)
from domain.services import RamService

ram_router = APIRouter()


@ram_router.get(
    "/usage",
    response_model=List[GetRamResponseSchema],
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_ram(request: Request) -> List[GetRamResponseSchema]:
    """
    Route to get a list of RAM data.
    Args:
        request (Request): The incoming request.
    Returns:
        List[GetRamResponseSchema]: A list of RAM data as per the response model.
    """
    return await RamService().get_ram(request.app.state.rammonitortask)


@ram_router.get(
    "/giga",
    response_model=GetRamGigaResponseSchema,
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_giga(request: Request) -> GetRamGigaResponseSchema:
    """
    Route to get the number of RAM gigabytes.

    Args:
        request (Request): The incoming request.

    Returns:
        int: number of ram gigabytes.
    """
    return GetRamGigaResponseSchema(number=request.app.state.rammonitortask.num_giga)