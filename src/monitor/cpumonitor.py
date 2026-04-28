"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time

import psutil


class CpuMonitorTask:
    """A class for monitoring metrics."""

    interval: int
    cpu_percent: list[float]
    num_cores: int
    historical_service: object = None

    def __init__(self, historical_service=None) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_cores = psutil.cpu_count(logical=False)
        self.cpu_percent = [0] * self.num_cores
        self.historical_service = historical_service

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.cpu_percent = psutil.cpu_percent(percpu=True)
            # Add average CPU usage to historical data
            if self.cpu_percent:
                avg_cpu = sum(self.cpu_percent) / len(self.cpu_percent)
                if self.historical_service:
                    self.historical_service.add_cpu_metric(avg_cpu)
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
