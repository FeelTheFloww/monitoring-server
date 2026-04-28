from pydantic import BaseModel

from .cpu import GetCpuCoreResponseSchema, GetCpuResponseSchema
from .disk import GetDiskResponseSchema
from .historicalmetric import GetHistoricalMetricsResponseSchema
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
    "GetHistoricalMetricsResponseSchema",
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
