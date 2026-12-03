
import unittest

from fastapi.testclient import TestClient
from prometheus_client import REGISTRY
from src.api.app import app, get_pipeline


class FakePipeline:

    def __init__(self):
        self.error = None

    def answer(self, question):
        if self.error:
            raise self.error

        return {
            "question": question,
            "answer": "Docker maps host ports to container ports. [S1]",
            "provider": "test",
            "retrieved_chunks": [
                {
                    "source": "docker_fundamentals.md",
                    "chunk_index": 0,
                    "content": "Docker port publishing maps host ports to container ports.",
                    "score": 0.95,
                }
            ],
            "citation_validation": {
                "is_valid": True,
                "valid_citations": ["S1"],
                "invalid_citations": [],
                "missing_citations": False,
            },
        }


class TestRAGEvalGateAPI(unittest.TestCase):

    def setUp(self):
        self.fake_pipeline = FakePipeline()

        app.dependency_overrides[get_pipeline] = (
            lambda: self.fake_pipeline
        )

        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "healthy"})

    def test_ask_endpoint_returns_answer_and_citations(self):
        response = self.client.post(
            "/ask",
            json={"question": "What does Docker port publishing do?"},
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertIn("Docker maps host ports", data["answer"])
        self.assertEqual(data["provider"], "test")
        self.assertTrue(data["citation_validation"]["is_valid"])
        self.assertEqual(len(data["retrieved_chunks"]), 1)

    def test_ask_trims_question_whitespace(self):
        response = self.client.post(
            "/ask",
            json={"question": "  What does Docker do?  "},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["question"],
            "What does Docker do?",
        )

    def test_ask_rejects_empty_question(self):
        response = self.client.post(
            "/ask",
            json={"question": "   "},
        )

        self.assertEqual(response.status_code, 422)

    def test_ask_rejects_missing_question(self):
        response = self.client.post("/ask", json={})

        self.assertEqual(response.status_code, 422)

    def test_ask_rejects_oversized_question(self):
        response = self.client.post(
            "/ask",
            json={"question": "a" * 2001},
        )

        self.assertEqual(response.status_code, 422)

    def test_pipeline_value_error_returns_422(self):
        self.fake_pipeline.error = ValueError("Invalid question")

        response = self.client.post(
            "/ask",
            json={"question": "What does Docker do?"},
        )

        self.assertEqual(response.status_code, 422)
        self.assertEqual(
            response.json()["detail"],
            "Question could not be processed.",
        )

    def test_pipeline_failure_returns_generic_503(self):
        self.fake_pipeline.error = RuntimeError(
            "Sensitive internal error"
        )

        response = self.client.post(
            "/ask",
            json={"question": "What does Docker do?"},
        )

        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            response.json()["detail"],
            "The question-answering service is currently unavailable.",
        )
        self.assertNotIn("Sensitive internal error", response.text)




    def test_metrics_endpoint_returns_prometheus_data(self):
        response = self.client.get("/metrics")

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "rag_http_requests_total",
            response.text,
        )
        self.assertIn(
            "rag_http_request_duration_seconds",
            response.text,
        )

    def test_health_request_increments_prometheus_counter(self):
        labels = {
            "method": "GET",
            "endpoint": "/health",
            "status": "200",
        }

        before = REGISTRY.get_sample_value(
            "rag_http_requests_total",
            labels,
        ) or 0

        response = self.client.get("/health")

        after = REGISTRY.get_sample_value(
            "rag_http_requests_total",
            labels,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(after - before, 1)

    def test_ask_request_records_latency(self):
        labels = {
            "method": "POST",
            "endpoint": "/ask",
        }

        before = REGISTRY.get_sample_value(
            "rag_http_request_duration_seconds_count",
            labels,
        ) or 0

        response = self.client.post(
            "/ask",
            json={"question": "What does Docker do?"},
        )

        after = REGISTRY.get_sample_value(
            "rag_http_request_duration_seconds_count",
            labels,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(after - before, 1)

    def test_failed_ask_request_increments_503_counter(self):
        labels = {
            "method": "POST",
            "endpoint": "/ask",
            "status": "503",
        }

        before = REGISTRY.get_sample_value(
            "rag_http_requests_total",
            labels,
        ) or 0

        self.fake_pipeline.error = RuntimeError(
            "Simulated service failure"
        )

        response = self.client.post(
            "/ask",
            json={"question": "What does Docker do?"},
        )

        after = REGISTRY.get_sample_value(
            "rag_http_requests_total",
            labels,
        )

        self.assertEqual(response.status_code, 503)
        self.assertEqual(after - before, 1)

if __name__ == "__main__":
    unittest.main()
