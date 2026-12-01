import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

from src.ingest.loader import load_documents
from src.ingest.cleaner import clean_text
from src.ingest.chunker import chunk_documents
from src.evaluation.retrieval_metrics import (
    reciprocal_rank,
    hit_rate,
    mean_reciprocal_rank,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

QUESTIONS_FILE = PROJECT_ROOT / "data" / "eval" / "questions.json"
RESULTS_FILE = (
    PROJECT_ROOT
    / "evals"
    / "results"
    / "chunk_size_comparison.json"
)

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZES = [400, 800, 1200]
TOP_K = 5


def compare_chunk_sizes() -> dict:
    with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = dataset["questions"]

    documents = load_documents()

    cleaned_documents = [
        {
            "source": document["source"],
            "content": clean_text(document["content"]),
        }
        for document in documents
    ]

    print(f"Questions: {len(questions)}")
    print(f"Documents: {len(cleaned_documents)}")

    print(f"\nLoading embedding model: {MODEL_NAME}")
    model = SentenceTransformer(MODEL_NAME, device="cpu")

    query_texts = [item["question"] for item in questions]

    query_embeddings = model.encode(
        query_texts,
        batch_size=8,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    comparison = {}

    for chunk_size in CHUNK_SIZES:
        overlap = int(chunk_size * 0.15)

        print(f"\nEvaluating chunk size: {chunk_size}")
        print(f"Overlap: {overlap}")

        chunks = chunk_documents(
            cleaned_documents,
            chunk_size=chunk_size,
            overlap=overlap,
        )

        chunk_texts = [chunk["content"] for chunk in chunks]

        chunk_embeddings = model.encode(
            chunk_texts,
            batch_size=8,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        similarity_matrix = query_embeddings @ chunk_embeddings.T

        evaluation_results = []

        for index, question in enumerate(questions):
            ranked_indices = np.argsort(
                similarity_matrix[index]
            )[::-1][:TOP_K]

            results = [
                {
                    "source": chunks[int(chunk_index)]["source"],
                    "chunk_index": chunks[int(chunk_index)]["chunk_index"],
                }
                for chunk_index in ranked_indices
            ]

            rr = reciprocal_rank(
                results,
                question["expected_source"],
            )

            evaluation_results.append({
                "id": question["id"],
                "expected_source": question["expected_source"],
                "retrieved_sources": [
                    result["source"] for result in results
                ],
                "reciprocal_rank": rr,
                "hit": rr > 0,
            })

        metrics = {
            "chunk_size": chunk_size,
            "overlap": overlap,
            "total_chunks": len(chunks),
            "total_questions": len(questions),
            "hit_rate": hit_rate(evaluation_results),
            "mrr": mean_reciprocal_rank(evaluation_results),
        }

        comparison[str(chunk_size)] = {
            "metrics": metrics,
            "results": evaluation_results,
        }

        print(f"Chunks: {metrics['total_chunks']}")
        print(f"Hit Rate@{TOP_K}: {metrics['hit_rate']:.4f}")
        print(f"MRR: {metrics['mrr']:.4f}")

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(comparison, file, indent=2, ensure_ascii=False)

    print("\nChunk Size Comparison")
    print("---------------------")

    for size, result in comparison.items():
        metrics = result["metrics"]
        print(
            f"{size:>5} | "
            f"Chunks: {metrics['total_chunks']:>3} | "
            f"Hit Rate@{TOP_K}: {metrics['hit_rate']:.4f} | "
            f"MRR: {metrics['mrr']:.4f}"
        )

    print(f"\nResults saved to: {RESULTS_FILE}")

    return comparison


if __name__ == "__main__":
    compare_chunk_sizes()