from pydantic import BaseModel


class CpuSpecs(BaseModel):
    """CPU specifications model."""

    processor_name: str
    cores: int
    frequency: float
