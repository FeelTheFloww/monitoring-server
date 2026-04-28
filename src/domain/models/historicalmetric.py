from datetime import datetime

from pydantic import BaseModel


class HistoricalMetric(BaseModel):
    """Historical metric data point."""

    timestamp: datetime
    value: float
    metric_type: str  # 'cpu' or 'ram'
