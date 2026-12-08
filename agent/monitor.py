import os
import time

import psutil
from prometheus_client import Gauge, start_http_server


CPU_USAGE = Gauge(
    "cloudpulse_cpu_usage_percent",
    "Current CPU usage percentage",
)

RAM_USAGE = Gauge(
    "cloudpulse_memory_usage_percent",
    "Current memory usage percentage",
)

DISK_USAGE = Gauge(
    "cloudpulse_disk_usage_percent",
    "Current root disk usage percentage",
)

UPTIME_SECONDS = Gauge(
    "cloudpulse_uptime_seconds",
    "System uptime in seconds",
)

NETWORK_SENT_BYTES = Gauge(
    "cloudpulse_network_bytes_sent_total",
    "Total bytes sent by the system",
)

NETWORK_RECEIVED_BYTES = Gauge(
    "cloudpulse_network_bytes_received_total",
    "Total bytes received by the system",
)


def collect_metrics():
    CPU_USAGE.set(psutil.cpu_percent(interval=1))
    RAM_USAGE.set(psutil.virtual_memory().percent)
    DISK_USAGE.set(psutil.disk_usage("/").percent)

    uptime = time.time() - psutil.boot_time()
    UPTIME_SECONDS.set(uptime)

    network = psutil.net_io_counters()
    NETWORK_SENT_BYTES.set(network.bytes_sent)
    NETWORK_RECEIVED_BYTES.set(network.bytes_recv)


def main():
    port = int(os.getenv("METRICS_PORT", "8000"))

    start_http_server(port)

    print(f"CloudPulse agent running on port {port}")

    while True:
        collect_metrics()
        time.sleep(5)


if __name__ == "__main__":
    main()
