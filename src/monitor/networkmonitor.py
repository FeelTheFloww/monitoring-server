"""This module defines a NetworkMonitorTask class for network monitoring."""

import time

import psutil


class NetworkMonitorTask:
    """A class for monitoring network metrics."""

    interval: int
    bytes_sent: int
    bytes_recv: int
    packets_sent: int
    packets_recv: int

    def __init__(self) -> None:
        self.interval = 3
        self.bytes_sent = 0
        self.bytes_recv = 0
        self.packets_sent = 0
        self.packets_recv = 0

    def monitor(self):
        """Continuously monitor network traffic."""
        while True:
            net = psutil.net_io_counters()
            self.bytes_sent = net.bytes_sent
            self.bytes_recv = net.bytes_recv
            self.packets_sent = net.packets_sent
            self.packets_recv = net.packets_recv
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"NetworkMonitorTask(interval = {self.interval})"
