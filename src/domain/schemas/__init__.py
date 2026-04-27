from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema
from .disk import GetDiskResponseSchema
from .ram import GetRamResponseSchema, GetRamGigaResponseSchema
from .system import GetSystemResponseSchema
from .systemproperty import (
    GetNicknameResponseSchema,
    GetHostnameResponseSchema,
    GetIpResponseSchema,
    GetHealthResponseSchema,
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
