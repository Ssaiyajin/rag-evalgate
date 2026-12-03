
import json
from pathlib import Path

from src.ingest.loader import load_documents
from src.ingest.cleaner import clean_text
from src.ingest.chunker import chunk_documents


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "chunks.json"


def run_ingestion(
    chunk_size: int = 800,
    overlap: int = 120
) -> list[dict[str, str | int]]:
    """Load, clean, chunk, and persist the document corpus."""

    documents = load_documents()

    cleaned_documents = [
        {
            "source": document["source"],
            "content": clean_text(document["content"])
        }
        for document in documents
    ]

    chunks = chunk_documents(
        cleaned_documents,
        chunk_size=chunk_size,
        overlap=overlap
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            chunks,
            file,
            ensure_ascii=False,
            indent=2
        )

    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")
    print(f"Saved to: {OUTPUT_FILE}")

    return chunks


if __name__ == "__main__":
    run_ingestion()
