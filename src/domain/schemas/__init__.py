from pydantic import BaseModel

from .cpu import GetCpuCoreResponseSchema, GetCpuResponseSchema
from .disk import GetDiskResponseSchema
from .ram import GetRamGigaResponseSchema, GetRamResponseSchema
from .specs import GetCpuSpecsResponseSchema, GetRamSpecsResponseSchema
from .system import GetSystemResponseSchema
from .systemproperty import (
    GetHealthResponseSchema,
    GetHostnameResponseSchema,
    GetIpResponseSchema,
    GetNicknameResponseSchema,
)


class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetCpuSpecsResponseSchema",
    "GetDiskResponseSchema",
    "GetRamResponseSchema",
    "GetRamGigaResponseSchema",
    "GetRamSpecsResponseSchema",
    "GetSystemResponseSchema",
    "GetNicknameResponseSchema",
    "GetHostnameResponseSchema",
    "GetIpResponseSchema",
    "GetHealthResponseSchema",
    "ExceptionResponseSchema",
]
