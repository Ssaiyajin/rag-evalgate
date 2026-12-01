
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DOCS_DIR = PROJECT_ROOT / "data" / "docs"


def load_documents(docs_dir: Path = DEFAULT_DOCS_DIR) -> list[dict[str, str]]:
    """
    Load all Markdown documents from the documentation directory.

    Returns:
        A list containing each document's filename and text content.
    """

    if not docs_dir.exists():
        raise FileNotFoundError(f"Documentation directory not found: {docs_dir}")

    files = sorted(docs_dir.glob("*.md"))

    if not files:
        raise FileNotFoundError(f"No Markdown documents found in: {docs_dir}")

    documents = []

    for file_path in files:
        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            raise ValueError(f"Document is empty: {file_path.name}")

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents
