
def split_long_paragraph(
    paragraph: str,
    chunk_size: int,
    overlap: int
) -> list[str]:
    """Split a long paragraph at word boundaries."""

    words = paragraph.split()
    chunks = []
    current_words = []
    current_length = 0

    for word in words:
        additional_length = len(word) + (1 if current_words else 0)

        if current_length + additional_length > chunk_size:
            chunks.append(" ".join(current_words))

            # Retain whole words for the next chunk.
            overlap_words = []
            overlap_length = 0

            for previous_word in reversed(current_words):
                word_length = len(previous_word) + (
                    1 if overlap_words else 0
                )

                if overlap_length + word_length > overlap:
                    break

                overlap_words.insert(0, previous_word)
                overlap_length += word_length

            current_words = overlap_words
            current_length = len(" ".join(current_words))

        current_words.append(word)
        current_length += len(word) + (
            1 if len(current_words) > 1 else 0
        )

    if current_words:
        chunks.append(" ".join(current_words))

    return chunks


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 120
) -> list[str]:
    """Split text into paragraph-aware chunks."""

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be >= 0 and smaller than chunk_size."
        )

    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        if len(paragraph) > chunk_size:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            chunks.extend(
                split_long_paragraph(paragraph, chunk_size, overlap)
            )
            continue

        candidate = (
            paragraph
            if not current_chunk
            else current_chunk + "\n\n" + paragraph
        )

        if len(candidate) <= chunk_size:
            current_chunk = candidate
        else:
            chunks.append(current_chunk)
            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def chunk_documents(
    documents: list[dict[str, str]],
    chunk_size: int = 800,
    overlap: int = 120
) -> list[dict[str, str | int]]:
    """Chunk documents while preserving source metadata."""

    all_chunks = []

    for document in documents:
        chunks = chunk_text(
            document["content"],
            chunk_size=chunk_size,
            overlap=overlap
        )

        for index, content in enumerate(chunks):
            all_chunks.append({
                "source": document["source"],
                "chunk_index": index,
                "content": content
            })

    return all_chunks
