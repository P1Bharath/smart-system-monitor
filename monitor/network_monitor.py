import psutil


class NetworkMonitor:

    def get_network_usage(self):

        network = psutil.net_io_counters()

        return {
            "bytes_sent": round(network.bytes_sent / (1024 * 1024), 2),
            "bytes_received": round(network.bytes_recv / (1024 * 1024), 2)
        }