from domain.schemas.network import GetNetworkResponseSchema


class NetworkService:

    @staticmethod
    def get_network_traffic(network):
        return GetNetworkResponseSchema(
            bytes_sent=network.bytes_sent,
            bytes_recv=network.bytes_recv,
            packets_sent=network.packets_sent,
            packets_recv=network.packets_recv,
            bytes_unit="bytes",
            packets_unit="packets",
        )
