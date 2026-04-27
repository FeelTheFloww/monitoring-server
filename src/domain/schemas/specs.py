from pydantic import BaseModel


class GetCpuSpecsResponseSchema(BaseModel):
    """Response schema for CPU specifications."""

    processor_name: str
    cores: int
    frequency: float


class GetRamSpecsResponseSchema(BaseModel):
    """Response schema for RAM specifications."""

    frequency: float
    total: float
