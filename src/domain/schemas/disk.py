from pydantic import BaseModel


class GetDiskResponseSchema(BaseModel):
    total: float
    used: float
    free: float
    percent: float
    unit: str
