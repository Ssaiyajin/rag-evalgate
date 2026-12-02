
import json
import sys
from pathlib import Path

from src.retrieval.search import Retriever
from src.evaluation.retrieval_metrics import (
    reciprocal_rank,
    hit_rate,
    mean_reciprocal_rank,
)
from src.evaluation.thresholds import (
    load_thresholds,
    check_thresholds,
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

QUESTIONS_FILE = PROJECT_ROOT / "data" / "eval" / "questions.json"
RESULTS_FILE = PROJECT_ROOT / "evals" / "results" / "retrieval_results.json"


def evaluate_retrieval(top_k: int = 5) -> dict:
    """Evaluate retrieval and enforce configured quality thresholds."""

    if not QUESTIONS_FILE.exists():
        raise FileNotFoundError(
            f"Evaluation dataset not found: {QUESTIONS_FILE}"
        )

    with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = dataset["questions"]

    if not questions:
        raise ValueError("Evaluation dataset contains no questions.")

    retriever = Retriever()
    evaluation_results = []

    for question in questions:
        results = retriever.search(
            question["question"],
            top_k=top_k,
        )

        rr = reciprocal_rank(
            results,
            question["expected_source"],
        )

        evaluation_results.append({
            "id": question["id"],
            "question": question["question"],
            "expected_source": question["expected_source"],
            "retrieved_sources": [
                result["source"] for result in results
            ],
            "reciprocal_rank": rr,
            "hit": rr > 0,
        })

    metrics = {
        "dataset_name": dataset.get("dataset_name", "unknown"),
        "total_questions": len(questions),
        "top_k": top_k,
        "hit_rate": hit_rate(evaluation_results),
        "mrr": mean_reciprocal_rank(evaluation_results),
    }

    thresholds = load_thresholds()

    threshold_result = check_thresholds(
        {
            "hit_rate": metrics["hit_rate"],
            "mrr": metrics["mrr"],
        },
        thresholds,
        "retrieval",
    )

    output = {
        "metrics": metrics,
        "threshold_evaluation": threshold_result,
        "results": evaluation_results,
    }

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=2, ensure_ascii=False)

    print("\nRetrieval Evaluation")
    print("--------------------")
    print(f"Questions: {metrics['total_questions']}")
    print(f"Hit Rate@{top_k}: {metrics['hit_rate']:.4f}")
    print(f"MRR: {metrics['mrr']:.4f}")

    print("\nThreshold Evaluation")
    print("--------------------")

    for name, result in threshold_result["checks"].items():
        status = "PASS" if result["passed"] else "FAIL"

        print(
            f"{name}: {status} "
            f"(actual={result['actual']:.4f}, "
            f"minimum={result['minimum']:.4f})"
        )

    print(f"\nResults saved to: {RESULTS_FILE}")

    if not threshold_result["passed"]:
        print("\nRetrieval quality gate FAILED.")
        return output

    print("\nRetrieval quality gate PASSED.")

    return output


if __name__ == "__main__":
    try:
        result = evaluate_retrieval()

        if not result["threshold_evaluation"]["passed"]:
            sys.exit(1)

    except Exception as error:
        print(f"Retrieval evaluation failed: {error}")
        sys.exit(1)
