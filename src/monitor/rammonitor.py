"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time
import psutil


class RamMonitorTask:
    """A class for monitoring metrics."""

    interval: int
    ram_percent: list[float]
    num_giga: int

    def __init__(self) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_giga = psutil.virtual_memory().total // (1024 ** 3)
        self.ram_percent = [0] * self.num_giga

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.ram_percent = [psutil.virtual_memory().percent] * self.num_giga
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
