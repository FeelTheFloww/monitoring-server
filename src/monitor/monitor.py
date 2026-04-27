"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time
import psutil
from domain.models.disk import Disk

class MonitorTask:
    """A class for monitoring metrics."""

    interval: int
    cpu_percent: list[float]
    num_cores: int

    def __init__(self) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_cores = psutil.cpu_count(logical=False)
        self.cpu_percent = [0] * self.num_cores
        self.disk_usage = None

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.cpu_percent = psutil.cpu_percent(percpu=True)

            disk = psutil.disk_usage('/')
            self.disk_usage = Disk(
                total=disk.total,
                used=disk.used,
                free=disk.free,
                percent=disk.percent
            )
            time.sleep(self.interval)

    

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
