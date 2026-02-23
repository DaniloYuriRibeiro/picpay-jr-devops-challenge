from flask import Flask, Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from health_checks import run_checks

app = Flask(__name__)

@app.route("/metrics")
def metrics():
    run_checks()
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9100)