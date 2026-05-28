from domain.schemas.network import GetNetworkResponseSchema


class NetworkService:

    @staticmethod
    def get_network_traffic(network):
        return GetNetworkResponseSchema(
            bytes_sent=network.bytes_sent / 125000,
            bytes_recv=network.bytes_recv / 125000,
            packets_sent=network.packets_sent,
            packets_recv=network.packets_recv,
            bytes_unit="Mbit",
            packets_unit="packets",
        )
