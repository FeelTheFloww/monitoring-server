from fastapi import APIRouter
from domain.services.diskservice import DiskService

router = APIRouter()

@router.get("/metrics/v1/disk/usage")
def get_disk_usage():
    return DiskService.get_disk_usage()