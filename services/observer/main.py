from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST
from flask import Flask, Response
import requests
import time

app = Flask(__name__)

# Métricas
reader_status = Gauge("reader_up", "Status do serviço Reader (1=UP, 0=DOWN)")
writer_status = Gauge("writer_up", "Status do serviço Writer (1=UP, 0=DOWN)")
reader_latency = Gauge("reader_latency_seconds", "Latência do Reader em segundos")
writer_latency = Gauge("writer_latency_seconds", "Latência do Writer em segundos")

def check_service(url, status_metric, latency_metric):
    try:
        start = time.time()
        r = requests.get(url, timeout=2)
        latency_metric.set(time.time() - start)
        if r.status_code == 200 and "up" in r.text.lower():
            status_metric.set(1)
        else:
            status_metric.set(0)
    except Exception:
        status_metric.set(0)

@app.route("/metrics")
def metrics():
    # Checa Reader
    check_service("http://reader:8080/health", reader_status, reader_latency)
    # Checa Writer
    check_service("http://writer:8081/health", writer_status, writer_latency)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9100)
