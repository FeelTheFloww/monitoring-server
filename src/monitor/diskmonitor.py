"""This module defines a DiskMonitorTask class for disk monitoring."""

import time

import psutil


class DiskMonitorTask:
    """A class for monitoring disk metrics."""

    interval: int
    total: float
    used: float
    free: float
    percent: float

    def __init__(self) -> None:
        self.interval = 3
        self.total = 0.0
        self.used = 0.0
        self.free = 0.0
        self.percent = 0.0

    def monitor(self):
        """Continuously monitor disk usage."""
        while True:
            disk = psutil.disk_usage("/")
            self.total = round(disk.total / (1024 ** 3), 2)
            self.used = round(disk.used / (1024 ** 3), 2)
            self.free = round(disk.free / (1024 ** 3), 2)
            self.percent = disk.percent
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"DiskMonitorTask(interval = {self.interval})"
