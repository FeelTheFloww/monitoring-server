from pydantic import BaseModel


class GetNetworkResponseSchema(BaseModel):
    bytes_sent: float
    bytes_recv: float
    packets_sent: int
    packets_recv: int
    bytes_unit: str
    packets_unit: str
