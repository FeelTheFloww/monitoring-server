"""
This module defines a data transfer model for a GetRamResponseSchema.
"""
from pydantic import BaseModel


class GetRamResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing RAM information.

    Attributes:
        usage (str): The RAM usage in string format.
    """
    usage: str


class GetRamGigaResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing RAM gigabyte number.
    Attributes:
        number (int): RAM gigabyte number.
    """
    number: int
