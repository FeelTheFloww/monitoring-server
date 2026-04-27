from fastapi import APIRouter, Request

from domain.schemas.disk import GetDiskResponseSchema
from domain.services.diskservice import DiskService

router = APIRouter()


@router.get("/usage", response_model=GetDiskResponseSchema)
def get_disk_usage(request: Request):
    return DiskService.get_disk_usage(request.app.state.diskmonitortask)
