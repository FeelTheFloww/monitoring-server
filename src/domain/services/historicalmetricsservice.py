from collections import deque
from datetime import datetime, timedelta


class HistoricalMetricsService:
    """Service for managing historical metrics data."""

    def __init__(self, max_size: int = 1000):
        """
        Initialize the service with a circular buffer.

        Args:
            max_size: Maximum number of metrics to store
        """
        self.cpu_history: deque = deque(maxlen=max_size)
        self.ram_history: deque = deque(maxlen=max_size)
        self.max_size = max_size

    def add_cpu_metric(self, value: float) -> None:
        """Add a CPU usage metric."""
        self.cpu_history.append({"timestamp": datetime.now(), "value": value})

    def add_ram_metric(self, value: float) -> None:
        """Add a RAM usage metric."""
        self.ram_history.append({"timestamp": datetime.now(), "value": value})

    def get_cpu_history(
        self, limit: int = 100, minutes: int = 60
    ) -> list[dict]:
        """
        Get CPU usage history.

        Args:
            limit: Maximum number of points to return
            minutes: Only return data from last N minutes

        Returns:
            List of {timestamp, value} dicts
        """
        return self._filter_history(self.cpu_history, limit, minutes)

    def get_ram_history(
        self, limit: int = 100, minutes: int = 60
    ) -> list[dict]:
        """
        Get RAM usage history.

        Args:
            limit: Maximum number of points to return
            minutes: Only return data from last N minutes

        Returns:
            List of {timestamp, value} dicts
        """
        return self._filter_history(self.ram_history, limit, minutes)

    def _filter_history(
        self, history: deque, limit: int, minutes: int
    ) -> list[dict]:
        """
        Filter history by time range and limit.

        Args:
            history: The history deque
            limit: Maximum points to return
            minutes: Only data from last N minutes

        Returns:
            Filtered list of metrics
        """
        cutoff_time = datetime.now() - timedelta(minutes=minutes)
        filtered = [
            {"timestamp": m["timestamp"].isoformat(), "value": m["value"]}
            for m in history
            if m["timestamp"] >= cutoff_time
        ]
        return filtered[-limit:]  # Return last N points
