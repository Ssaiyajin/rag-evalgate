
import json
import sys
from pathlib import Path

from tqdm import tqdm

from src.generation.pipeline import RAGGenerationPipeline
from src.evaluation.answer_metrics import generated_answer_coverage
from src.evaluation.semantic_metrics import SemanticEvaluator
from src.evaluation.thresholds import load_thresholds, check_thresholds


PROJECT_ROOT = Path(__file__).resolve().parents[2]

QUESTIONS_FILE = PROJECT_ROOT / "data" / "eval" / "questions.json"
RESULTS_FILE = (
    PROJECT_ROOT / "evals" / "results" / "generation_results.json"
)


def evaluate_generation(limit: int | None = None) -> dict:
    """Evaluate generated answers and enforce quality thresholds."""

    with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = dataset["questions"]

    if limit is not None:
        if limit < 1:
            raise ValueError("Limit must be at least 1.")

        questions = questions[:limit]

    if not questions:
        raise ValueError("Evaluation dataset cannot be empty.")

    pipeline = RAGGenerationPipeline()
    semantic_evaluator = SemanticEvaluator()
    evaluation_results = []

    for question in tqdm(
        questions,
        desc="Evaluating generation",
        unit="question",
    ):
        result = pipeline.answer(question["question"])

        answer_evaluation = generated_answer_coverage(
            result["answer"],
            question["answer_key"],
        )

        semantic_evaluation = semantic_evaluator.evaluate(
            result["answer"],
            question["answer_key"],
        )

        evaluation_results.append({
            "id": question["id"],
            "question": question["question"],
            "answer": result["answer"],
            "provider": result["provider"],
            "answer_coverage": answer_evaluation["coverage"],
            "semantic_similarity": semantic_evaluation["average_similarity"],
            "semantic_fact_scores": semantic_evaluation["fact_scores"],
            "matched_facts": answer_evaluation["matched_facts"],
            "missing_facts": answer_evaluation["missing_facts"],
            "citation_validation": result["citation_validation"],
            "retrieved_chunks": [
                {
                    "source": chunk["source"],
                    "chunk_index": chunk["chunk_index"],
                    "score": chunk["score"],
                    "content": chunk["content"],
                }
                for chunk in result["retrieved_chunks"]
            ],
        })

    total_questions = len(evaluation_results)

    average_coverage = sum(
        result["answer_coverage"]
        for result in evaluation_results
    ) / total_questions

    average_semantic_similarity = sum(
        result["semantic_similarity"]
        for result in evaluation_results
    ) / total_questions

    citation_valid_count = sum(
        result["citation_validation"]["is_valid"]
        for result in evaluation_results
    )

    citation_validity_rate = citation_valid_count / total_questions

    metrics = {
        "total_questions": total_questions,
        "average_generated_answer_coverage": average_coverage,
        "average_semantic_similarity": average_semantic_similarity,
        "valid_citation_questions": citation_valid_count,
        "citation_validity_rate": citation_validity_rate,
    }

    thresholds = load_thresholds()

    threshold_result = check_thresholds(
        {
            "minimum_answer_coverage": average_coverage,
            "minimum_semantic_similarity": average_semantic_similarity,
            "minimum_citation_validity_rate": citation_validity_rate,
        },
        thresholds,
        "generation",
    )

    output = {
        "metrics": metrics,
        "threshold_evaluation": threshold_result,
        "results": evaluation_results,
    }

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=2, ensure_ascii=False)

    print("\nGeneration Evaluation")
    print("---------------------")
    print(f"Questions: {total_questions}")
    print(f"Average answer coverage: {average_coverage:.2%}")
    print(f"Average semantic similarity: {average_semantic_similarity:.2%}")
    print(
        f"Citation validity: "
        f"{citation_valid_count}/{total_questions} "
        f"({citation_validity_rate:.2%})"
    )

    print("\nGeneration Quality Gate")
    print("-----------------------")

    for name, check in threshold_result["checks"].items():
        status = "PASS" if check["passed"] else "FAIL"

        print(
            f"{name}: {status} "
            f"(actual={check['actual']:.4f}, "
            f"minimum={check['minimum']:.4f})"
        )

    print(f"\nResults saved to: {RESULTS_FILE}")

    if threshold_result["passed"]:
        print("\nGeneration quality gate PASSED.")
    else:
        print("\nGeneration quality gate FAILED.")

    return output


if __name__ == "__main__":
    try:
        result = evaluate_generation()

        if not result["threshold_evaluation"]["passed"]:
            sys.exit(1)

    except Exception as error:
        print(f"Generation evaluation failed: {error}")
        sys.exit(1)
