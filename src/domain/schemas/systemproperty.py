"""
This module defines data transfer models for individual System properties.
"""
from pydantic import BaseModel


class GetNicknameResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing System nickname.

    Attributes:
        nickname (str): The nickname of the machine.
    """

    nickname: str


class GetHostnameResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing System hostname.

    Attributes:
        hostname (str): The hostname of the machine.
    """

    hostname: str


class GetIpResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing System IP address.

    Attributes:
        ip (str): The IP address of the machine.
    """

    ip: str


class GetHealthResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing System health status.

    Attributes:
        health (bool): The health status of the machine (reachable or not).
    """

    health: bool
