from prometheus_client import Gauge

service_up = Gauge(
    "service_up",
    "Service availability",
    ["service"]
)

service_latency = Gauge(
    "service_latency_seconds",
    "Service latency",
    ["service"]
)