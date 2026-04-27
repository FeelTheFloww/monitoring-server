"""
This module defines a controller class for fetching RAM values from a monitoring task.
"""
from domain.models import Ram
from monitor import RamMonitorTask


# Controller class to fetch ram values from monitoring task
class RamService:
    """
    Controller class to fetch RAM values from a monitoring task.
    """

    def __init__(self):
        ...

    async def get_ram(self, monitor_task: RamMonitorTask) -> Ram:
        """
        Get RAM values from the provided monitoring task and return as a Ram object.

        Args:
            monitor_task (MonitorTask): The monitoring task to fetch RAM data from.

        Returns:
            Ram: A Ram object containing RAM percentage and total giga.
        """
        return Ram(
            usage=f"{monitor_task.ram_percent}%"
        )
    async def get_giga(self, monitor_task: RamMonitorTask) -> int:
        """
        Get the number of RAM gigabytes from the provided monitoring task.

        Args:
            monitor_task (MonitorTask): The monitoring task to fetch RAM data from.
        Returns:
            int: The number of RAM gigabytes.
        """
        return monitor_task.total_giga
    
    def __str__(self):
        return self.__class__.__name__
    
