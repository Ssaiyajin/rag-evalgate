
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST


REQUEST_COUNT = Counter(
    "rag_http_requests_total",
    "Total number of HTTP requests.",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "rag_http_request_duration_seconds",
    "HTTP request duration in seconds.",
    ["method", "endpoint"],
)


def record_request(
    method: str,
    endpoint: str,
    status: int,
    duration: float,
) -> None:
    """Record request count and latency."""
    REQUEST_COUNT.labels(
        method=method,
        endpoint=endpoint,
        status=str(status),
    ).inc()

    REQUEST_LATENCY.labels(
        method=method,
        endpoint=endpoint,
    ).observe(duration)


def get_metrics() -> tuple[bytes, str]:
    """Return metrics in Prometheus exposition format."""
    return generate_latest(), CONTENT_TYPE_LATEST
