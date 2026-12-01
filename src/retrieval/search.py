
import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHUNKS_FILE = PROJECT_ROOT / "data" / "processed" / "chunks.json"
EMBEDDINGS_FILE = PROJECT_ROOT / "data" / "processed" / "embeddings.npy"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class Retriever:
    def __init__(self):
        if not CHUNKS_FILE.exists():
            raise FileNotFoundError(f"Chunks not found: {CHUNKS_FILE}")

        if not EMBEDDINGS_FILE.exists():
            raise FileNotFoundError(
                f"Embeddings not found: {EMBEDDINGS_FILE}"
            )

        with CHUNKS_FILE.open("r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        self.embeddings = np.load(EMBEDDINGS_FILE)

        if len(self.chunks) != len(self.embeddings):
            raise ValueError(
                "Chunk count does not match embedding count."
            )

        self.model = SentenceTransformer(MODEL_NAME, device="cpu")

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Retrieve the most relevant document chunks."""

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be greater than zero.")

        query_embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        scores = self.embeddings @ query_embedding

        ranked_indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for index in ranked_indices:
            chunk = self.chunks[int(index)]

            results.append({
                "source": chunk["source"],
                "chunk_index": chunk["chunk_index"],
                "content": chunk["content"],
                "score": float(scores[index])
            })

        return results

