
import json
from pathlib import Path

import faiss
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

        embeddings = np.load(EMBEDDINGS_FILE)

        if len(self.chunks) != len(embeddings):
            raise ValueError(
                "Chunk count does not match embedding count."
            )

        if embeddings.ndim != 2 or embeddings.shape[0] == 0:
            raise ValueError("Embeddings must be a non-empty 2D matrix.")

        if not np.isfinite(embeddings).all():
            raise ValueError("Embeddings contain invalid numeric values.")

        self.embeddings = np.ascontiguousarray(
            embeddings,
            dtype=np.float32
        )

        self.index = faiss.IndexFlatIP(self.embeddings.shape[1])
        self.index.add(self.embeddings)

        self.model = SentenceTransformer(MODEL_NAME, device="cpu")

        print(f"FAISS index created: {self.index.ntotal} vectors")
        print(f"Embedding dimensions: {self.index.d}")

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Retrieve the most relevant document chunks using FAISS."""

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be greater than zero.")

        query_embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = np.ascontiguousarray(
            query_embedding.reshape(1, -1),
            dtype=np.float32
        )

        if query_embedding.shape[1] != self.index.d:
            raise ValueError("Query embedding dimension does not match index.")

        scores, indices = self.index.search(
            query_embedding,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, index in zip(scores[0], indices[0]):
            if index < 0:
                continue

            chunk = self.chunks[int(index)]

            results.append({
                "source": chunk["source"],
                "chunk_index": chunk["chunk_index"],
                "content": chunk["content"],
                "score": float(score)
            })

        return results
