
import json
from pathlib import Path

from src.retrieval.search import Retriever
from src.evaluation.answer_metrics import answer_coverage

PROJECT_ROOT = Path(__file__).resolve().parents[2]

QUESTIONS_FILE = PROJECT_ROOT / "data" / "eval" / "questions.json"
RESULTS_FILE = (
    PROJECT_ROOT / "evals" / "results" / "answer_results.json"
)

TOP_K = 5


def evaluate_answers() -> dict:
    with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = dataset["questions"]

    if not questions:
        raise ValueError("Evaluation dataset cannot be empty.")

    retriever = Retriever()

    evaluation_results = []

    for question in questions:
        retrieved_chunks = retriever.search(
            question["question"],
            top_k=TOP_K,
        )

        evaluation = answer_coverage(
            retrieved_chunks,
            question["answer_key"],
        )
        if question["id"] == "DOCKER-003":
            print("\n--- RETRIEVAL DIAGNOSTICS: DOCKER-003 ---")

            for rank, chunk in enumerate(retrieved_chunks, start=1):
                print(f"\nRank: {rank}")
                print(f"Source: {chunk['source']}")
                print(f"Chunk: {chunk['chunk_index']}")
                print(f"Score: {chunk['score']:.4f}")
                print(f"Content:\n{chunk['content']}")

            print("--- END DIAGNOSTICS ---\n")
        evaluation_results.append({
            "id": question["id"],
            "question": question["question"],
            "coverage": evaluation["coverage"],
            "matched_facts": evaluation["matched_facts"],
            "missing_facts": evaluation["missing_facts"],
            "total_facts": evaluation["total_facts"],
            "retrieved_chunks": [
                {
                    "source": result["source"],
                    "chunk_index": result["chunk_index"],
                    "score": result["score"],
                    "content": result["content"],
                }
                for result in retrieved_chunks
            ],
        })

    average_coverage = sum(
        result["coverage"] for result in evaluation_results
    ) / len(evaluation_results)

    fully_covered = sum(
        result["coverage"] == 1.0
        for result in evaluation_results
    )

    output = {
        "metrics": {
            "total_questions": len(questions),
            "top_k": TOP_K,
            "average_answer_coverage": average_coverage,
            "fully_covered_questions": fully_covered,
        },
        "results": evaluation_results,
    }

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=2, ensure_ascii=False)

    print("\nAnswer Evaluation")
    print("-----------------")
    print(f"Questions: {len(questions)}")
    print(f"Average answer coverage: {average_coverage:.4f}")
    print(f"Fully covered questions: {fully_covered}/{len(questions)}")

    print("\nQuestions with missing facts:")

    for result in evaluation_results:
        if result["missing_facts"]:
            print(f"\n{result['id']} — Coverage: {result['coverage']:.2f}")
            for fact in result["missing_facts"]:
                print(f"  Missing: {fact}")

    print(f"\nResults saved to: {RESULTS_FILE}")

    return output


if __name__ == "__main__":
    evaluate_answers()
