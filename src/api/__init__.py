from fastapi import APIRouter

from api.metrics.v1.cpu import cpu_router as cpu_v1_router
from api.metrics.v1.disk import router as disk_router
from api.metrics.v1.network import router as network_router
from api.metrics.v1.processes import router as processes_router
from api.metrics.v1.ram import ram_router as ram_v1_router
from api.metrics.v1.system import system_router as system_v1_router

router = APIRouter()
router.include_router(cpu_v1_router, prefix="/metrics/v1/cpu")
router.include_router(disk_router, prefix="/metrics/v1/disk")
router.include_router(ram_v1_router, prefix="/metrics/v1/ram")
router.include_router(system_v1_router, prefix="/metrics/v1/system")
router.include_router(network_router, prefix="/metrics/v1/network")
router.include_router(processes_router, prefix="/metrics/v1/processes")

__all__ = ["router"]
