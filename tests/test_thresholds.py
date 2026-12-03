
import unittest

from src.evaluation.thresholds import check_thresholds


class TestEvaluationThresholds(unittest.TestCase):

    def setUp(self):
        self.thresholds = {
            "retrieval": {
                "minimum_hit_rate_at_5": 0.90,
                "minimum_mrr_at_5": 0.85,
            }
        }

    def test_passes_when_all_metrics_meet_thresholds(self):
        metrics = {
            "minimum_hit_rate_at_5": 0.95,
            "minimum_mrr_at_5": 0.90,
        }

        result = check_thresholds(
            metrics,
            self.thresholds,
            "retrieval",
        )

        self.assertTrue(result["passed"])

    def test_fails_when_metric_is_below_threshold(self):
        metrics = {
            "minimum_hit_rate_at_5": 0.80,
            "minimum_mrr_at_5": 0.90,
        }

        result = check_thresholds(
            metrics,
            self.thresholds,
            "retrieval",
        )

        self.assertFalse(result["passed"])
        self.assertFalse(
            result["checks"]["minimum_hit_rate_at_5"]["passed"]
        )

    def test_accepts_metric_equal_to_threshold(self):
        metrics = {
            "minimum_hit_rate_at_5": 0.90,
            "minimum_mrr_at_5": 0.85,
        }

        result = check_thresholds(
            metrics,
            self.thresholds,
            "retrieval",
        )

        self.assertTrue(result["passed"])

    def test_rejects_missing_metric(self):
        metrics = {
            "minimum_hit_rate_at_5": 0.95,
        }

        with self.assertRaisesRegex(
            ValueError,
            "Missing evaluation metric",
        ):
            check_thresholds(
                metrics,
                self.thresholds,
                "retrieval",
            )

    def test_rejects_unknown_evaluation_type(self):
        with self.assertRaisesRegex(
            ValueError,
            "Unknown evaluation type",
        ):
            check_thresholds(
                {},
                self.thresholds,
                "unknown",
            )

    def test_fails_when_one_of_multiple_metrics_fails(self):
        metrics = {
            "minimum_hit_rate_at_5": 0.95,
            "minimum_mrr_at_5": 0.50,
        }

        result = check_thresholds(
            metrics,
            self.thresholds,
            "retrieval",
        )

        self.assertFalse(result["passed"])
        self.assertTrue(
            result["checks"]["minimum_hit_rate_at_5"]["passed"]
        )
        self.assertFalse(
            result["checks"]["minimum_mrr_at_5"]["passed"]
        )


if __name__ == "__main__":
    unittest.main()
