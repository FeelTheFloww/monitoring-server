from pydantic import BaseModel

from .cpu import GetCpuCoreResponseSchema, GetCpuResponseSchema
from .disk import GetDiskResponseSchema
from .ram import GetRamGigaResponseSchema, GetRamResponseSchema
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
    "GetDiskResponseSchema",
    "GetRamResponseSchema",
    "GetRamGigaResponseSchema",
    "GetSystemResponseSchema",
    "GetNicknameResponseSchema",
    "GetHostnameResponseSchema",
    "GetIpResponseSchema",
    "GetHealthResponseSchema",
    "ExceptionResponseSchema",
]
