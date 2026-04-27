from pydantic import BaseModel

from .cpu import GetCpuCoreResponseSchema, GetCpuResponseSchema
from .disk import GetDiskResponseSchema
<<<<<<< HEAD
from .ram import GetRamResponseSchema, GetRamGigaResponseSchema
from .system import GetSystemResponseSchema
from .systemproperty import (
    GetNicknameResponseSchema,
    GetHostnameResponseSchema,
    GetIpResponseSchema,
    GetHealthResponseSchema,
)
=======
from .ram import GetRamGigaResponseSchema, GetRamResponseSchema

>>>>>>> 8de6703 (fix: ruff errors fixed - CustomException and one import missing in one __init__)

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
