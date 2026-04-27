import psutil
from domain.schemas.disk import GetDiskResponseSchema


class DiskService:

    @staticmethod
    def get_disk_usage():
        disk = psutil.disk_usage('/')

        return GetDiskResponseSchema(
            total=disk.total,
            used=disk.used,
            free=disk.free,
            percent=disk.percent
        )