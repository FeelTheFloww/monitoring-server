from datetime import datetime

from pydantic import BaseModel


class GetHistoricalMetricsResponseSchema(BaseModel):
    """Response schema for historical metrics."""

    metric_type: str
    data: list[dict]  # List of {timestamp, value}
    count: int
