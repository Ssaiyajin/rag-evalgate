
def build_messages(
    question: str,
    retrieved_chunks: list[dict],
    require_citations: bool = True,
    abstain_without_evidence: bool = True,
) -> list[dict]:
    """Build provider-independent messages for grounded RAG generation."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    sources = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        content = chunk.get("content", "").strip()
        source = chunk.get("source", "unknown")
        chunk_index = chunk.get("chunk_index", "unknown")

        if not content:
            continue

        sources.append(
            f"[S{index}]\n"
            f"Document: {source}\n"
            f"Chunk: {chunk_index}\n"
            f"Content:\n{content}"
        )

    if not sources:
        context = "No supporting documents were retrieved."
    else:
        context = "\n\n".join(sources)

    instructions = [
        "You are a technical question-answering assistant.",
        "Answer using only the supplied document context.",
        "Do not invent facts or introduce unsupported information.",
    ]

    if require_citations:
        instructions.append(
            "Cite supporting sources using their identifiers, "
            "such as [S1] or [S2]."
        )

    if abstain_without_evidence:
        instructions.append(
            "If the context does not contain enough evidence, "
            "clearly say that you cannot answer from the available sources."
        )

    system_prompt = "\n".join(instructions)

    user_prompt = (
        f"Document context:\n{context}\n\n"
        f"Question:\n{question.strip()}\n\n"
        "Provide a clear, concise answer."
    )

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
