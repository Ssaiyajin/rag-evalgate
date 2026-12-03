
import unittest

from prometheus_client import REGISTRY

from src.monitoring.metrics import record_request


class TestPrometheusMonitoring(unittest.TestCase):

    def test_record_request_increments_counter(self):
        record_request(
            method="GET",
            endpoint="/monitoring-test-counter",
            status=200,
            duration=0.1,
        )

        value = REGISTRY.get_sample_value(
            "rag_http_requests_total",
            {
                "method": "GET",
                "endpoint": "/monitoring-test-counter",
                "status": "200",
            },
        )

        self.assertEqual(value, 1)

    def test_record_request_observes_latency(self):
        record_request(
            method="POST",
            endpoint="/monitoring-test-latency",
            status=200,
            duration=0.25,
        )

        count = REGISTRY.get_sample_value(
            "rag_http_request_duration_seconds_count",
            {
                "method": "POST",
                "endpoint": "/monitoring-test-latency",
            },
        )

        total = REGISTRY.get_sample_value(
            "rag_http_request_duration_seconds_sum",
            {
                "method": "POST",
                "endpoint": "/monitoring-test-latency",
            },
        )

        self.assertEqual(count, 1)
        self.assertAlmostEqual(total, 0.25)


if __name__ == "__main__":
    unittest.main()
