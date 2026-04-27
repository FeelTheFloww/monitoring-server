"""
This module defines a service class for fetching System information.
"""
import platform
import socket
import subprocess

from domain.models.system import System


class SystemService:
    """
    Service class to fetch System information.
    """

    def __init__(self):
        """Initialize the SystemService."""
        ...

    def get_hostname(self) -> str:
        """
        Get the hostname of the machine.

        Returns:
            str: The hostname.
        """
        return socket.gethostname()

    def get_ip(self) -> str:
        """
        Get the IP address of the machine.

        Returns:
            str: The IP address.
        """
        try:
            # Get hostname and resolve to IP
            hostname = socket.gethostname()
            ip = socket.gethostbyname(hostname)
            return ip
        except socket.gaierror:
            return "Unknown"

    def get_health(self) -> bool:
        """
        Check the health status of the machine (reachable or not).

        Returns:
            bool: True if machine is reachable, False otherwise.
        """
        try:
            # Ping the localhost to check if machine is reachable
            param = "-n" if platform.system().lower() == "windows" else "-c"
            result = subprocess.run(
                ["ping", param, "1", "127.0.0.1"],
                capture_output=True,
                timeout=5
            )
            return result.returncode == 0
        except Exception:
            return False

    def get_nickname(self) -> str:
        """
        Get the nickname of the machine.

        Returns:
            str: The nickname (hostname if not set).
        """
        return self.get_hostname()

    async def get_system(self) -> System:
        """
        Get System information.

        Returns:
            System: A System object containing system information.
        """
        return System(
            nickname=self.get_nickname(),
            hostname=self.get_hostname(),
            ip=self.get_ip(),
            health=self.get_health()
        )

    def __str__(self):
        return self.__class__.__name__
