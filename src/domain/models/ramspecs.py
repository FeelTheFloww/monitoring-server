from pydantic import BaseModel


class RamSpecs(BaseModel):
    """RAM specifications model."""

    frequency: float
    total: float
