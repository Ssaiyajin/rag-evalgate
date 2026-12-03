
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "configs" / "evaluation.json"


def load_thresholds() -> dict:
    """Load evaluation thresholds from configuration."""

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def check_thresholds(
    metrics: dict,
    thresholds: dict,
    evaluation_type: str,
) -> dict:
    """Check evaluation metrics against configured minimum thresholds."""

    if evaluation_type not in thresholds:
        raise ValueError(
            f"Unknown evaluation type: {evaluation_type}"
        )

    results = {}

    for metric_name, minimum in thresholds[evaluation_type].items():
        if metric_name not in metrics:
            raise ValueError(
                f"Missing evaluation metric: {metric_name}"
            )

        actual = metrics[metric_name]

        passed = actual >= minimum

        results[metric_name] = {
            "actual": actual,
            "minimum": minimum,
            "passed": passed,
        }

    return {
        "passed": all(
            result["passed"] for result in results.values()
        ),
        "checks": results,
    }
