"""
This module defines a data transfer model for System information.
"""
from pydantic import BaseModel


class GetSystemResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing System information.

    Attributes:
        nickname (str): The nickname of the machine.
        hostname (str): The hostname of the machine.
        ip (str): The IP address of the machine.
        health (bool): The health status of the machine (reachable or not).
    """

    nickname: str
    hostname: str
    ip: str
    health: bool
