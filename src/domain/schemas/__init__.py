from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema
from .disk import GetDiskResponseSchema
from .ram import GetRamResponseSchema, GetRamGigaResponseSchema

class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetRamResponseSchema",
    "GetRamGigaResponseSchema",
    "ExceptionResponseSchema",
]
