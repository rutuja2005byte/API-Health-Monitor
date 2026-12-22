from flask import Flask, Response, request, g
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUESTS = Counter("app_http_requests_total", "Total demo API requests")
ERRORS = Counter("app_http_errors_total", "Total demo API server errors")
LATENCY = Histogram("app_request_duration_seconds", "Demo API response time")

@app.before_request
def start_timer():
    g.start_time = time.perf_counter()

@app.after_request
def record_metrics(response):
    if request.path in ("/", "/slow", "/error"):
        REQUESTS.inc()
        LATENCY.observe(time.perf_counter() - g.start_time)

        if response.status_code >= 500:
            ERRORS.inc()

    return response

@app.route("/")
def home():
    return "Hello! API is working."

@app.route("/slow")
def slow():
    time.sleep(0.5)
    return "Slow response!"

@app.route("/error")
def error():
    return "Simulated server error!", 500

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)