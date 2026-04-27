from fastapi import APIRouter, Request

from domain.schemas.network import GetNetworkResponseSchema
from domain.services.networkservice import NetworkService

router = APIRouter()


@router.get("/traffic", response_model=GetNetworkResponseSchema)
def get_network_traffic(request: Request):
    return NetworkService.get_network_traffic(request.app.state.networkmonitortask)
