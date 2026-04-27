from fastapi import APIRouter

from domain.schemas.disk import GetDiskResponseSchema
from domain.services.diskservice import DiskService

router = APIRouter()


@router.get("/metrics/v1/disk/usage", response_model=GetDiskResponseSchema)
def get_disk_usage():
    return DiskService.get_disk_usage()
