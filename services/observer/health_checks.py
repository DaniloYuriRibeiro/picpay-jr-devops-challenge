import time
import requests
from metrics import service_up, service_latency
from logging_config import logger
from tracing import tracer

SERVICES = {
    "reader": "http://reader:8080/health",
    "writer": "http://writer:8081/health"
}

def run_checks():
    for name, url in SERVICES.items():
        check_service(name, url)

def check_service(name, url):
    with tracer.start_as_current_span("health_check") as span:
        span.set_attribute("service.name", name)

        try:
            start = time.time()
            r = requests.get(url, timeout=2)
            latency = time.time() - start

            service_latency.labels(service=name).set(latency)

            if r.status_code == 200:
                service_up.labels(service=name).set(1)
                logger.info("service_up", extra={"service": name})
            else:
                service_up.labels(service=name).set(0)
                logger.warning("service_down", extra={"service": name})

        except Exception as e:
            service_up.labels(service=name).set(0)
            service_latency.labels(service=name).set(0)
            logger.error(
                "service_error",
                extra={"service": name, "error": str(e)}
            )
