"""
This module defines API routes for handling System-related data.
"""
from fastapi import APIRouter, Request

from domain.schemas import (
    ExceptionResponseSchema,
    GetHealthResponseSchema,
    GetHostnameResponseSchema,
    GetIpResponseSchema,
    GetNicknameResponseSchema,
    GetSystemResponseSchema,
)
from domain.services import SystemService

system_router = APIRouter()


@system_router.get(
    "/info",
    response_model=GetSystemResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_system(request: Request) -> GetSystemResponseSchema:
    """
    Route to get System information.

    Args:
        request (Request): The incoming request.

    Returns:
        GetSystemResponseSchema: System information including nickname, hostname, IP, and health.
    """
    return await SystemService().get_system()


@system_router.get(
    "/nickname",
    response_model=GetNicknameResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_nickname(request: Request) -> GetNicknameResponseSchema:
    """
    Route to get the nickname of the machine.

    Args:
        request (Request): The incoming request.

    Returns:
        GetNicknameResponseSchema: The nickname of the machine.
    """
    service = SystemService()
    nickname = service.get_nickname()
    return GetNicknameResponseSchema(nickname=nickname)


@system_router.get(
    "/hostname",
    response_model=GetHostnameResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_hostname(request: Request) -> GetHostnameResponseSchema:
    """
    Route to get the hostname of the machine.

    Args:
        request (Request): The incoming request.

    Returns:
        GetHostnameResponseSchema: The hostname of the machine.
    """
    service = SystemService()
    hostname = service.get_hostname()
    return GetHostnameResponseSchema(hostname=hostname)


@system_router.get(
    "/ip",
    response_model=GetIpResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_ip(request: Request) -> GetIpResponseSchema:
    """
    Route to get the IP address of the machine.

    Args:
        request (Request): The incoming request.

    Returns:
        GetIpResponseSchema: The IP address of the machine.
    """
    service = SystemService()
    ip = service.get_ip()
    return GetIpResponseSchema(ip=ip)


@system_router.get(
    "/health",
    response_model=GetHealthResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_health(request: Request) -> GetHealthResponseSchema:
    """
    Route to get the health status of the machine.

    Args:
        request (Request): The incoming request.

    Returns:
        GetHealthResponseSchema: The health status of the machine (reachable or not).
    """
    service = SystemService()
    health = service.get_health()
    return GetHealthResponseSchema(health=health)
