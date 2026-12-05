"""CloudPulse host metrics exporter."""

from prometheus_client import Gauge, start_http_server
import os
import time
import psutil

CPU_PERCENT = Gauge("cloudpulse_cpu_usage_percent", "CPU usage percentage")
MEMORY_PERCENT = Gauge("cloudpulse_memory_usage_percent", "Memory usage percentage")
DISK_PERCENT = Gauge("cloudpulse_disk_usage_percent", "Root filesystem usage percentage")
NETWORK_SENT = Gauge("cloudpulse_network_bytes_sent_total", "Bytes sent by the host")
NETWORK_RECV = Gauge("cloudpulse_network_bytes_received_total", "Bytes received by the host")
UPTIME_SECONDS = Gauge("cloudpulse_uptime_seconds", "Host uptime in seconds")


def collect_metrics() -> None:
    """Read current host values and update Prometheus gauges."""
    CPU_PERCENT.set(psutil.cpu_percent(interval=0.5))
    MEMORY_PERCENT.set(psutil.virtual_memory().percent)
    DISK_PERCENT.set(psutil.disk_usage(os.path.abspath(os.sep)).percent)
    network = psutil.net_io_counters()
    NETWORK_SENT.set(network.bytes_sent)
    NETWORK_RECV.set(network.bytes_recv)
    UPTIME_SECONDS.set(time.time() - psutil.boot_time())


def main() -> None:
    port = int(os.getenv("METRICS_PORT", "8000"))
    interval = float(os.getenv("COLLECTION_INTERVAL_SECONDS", "15"))
    start_http_server(port)
    print(f"CloudPulse exporter listening on :{port}")
    while True:
        collect_metrics()
        time.sleep(interval)


if __name__ == "__main__":
    main()
