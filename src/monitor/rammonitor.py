"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time

import psutil


class RamMonitorTask:
    """A class for monitoring metrics."""

    interval: int
    ram_percent: float
    total_giga: int
    historical_service: object = None

    def __init__(self, historical_service=None) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.ram_percent = 0.0
        self.total_giga = psutil.virtual_memory().total // (1024 ** 3)
        self.historical_service = historical_service

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.ram_percent = psutil.virtual_memory().percent
            if self.historical_service:
                self.historical_service.add_ram_metric(self.ram_percent)
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = total_giga = {self.total_giga})"
