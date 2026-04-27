from pydantic import BaseModel


class GetNetworkResponseSchema(BaseModel):
    bytes_sent: int
    bytes_recv: int
    packets_sent: int
    packets_recv: int
    bytes_unit: str
    packets_unit: str
