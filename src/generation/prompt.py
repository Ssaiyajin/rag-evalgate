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
            f"[S{index}]\\n"
            f"Document: {source}\\n"
            f"Chunk: {chunk_index}\\n"
            f"Content:\\n{content}"
        )

    if not sources:
        context = "No supporting documents were retrieved."
    else:
        context = "\\n\\n".join(sources)

    instructions = [
        "You are a technical question-answering assistant.",
        "Answer using only the supplied document context.",
        "Do not invent facts or introduce unsupported information.",
        "Identify every distinct part of the question before answering.",
        "Address every part of the question that is supported by the context.",
        "Include all relevant details needed for a complete answer.",
        "When the context provides a list of components, steps, or options "
        "relevant to the question, include the complete relevant list.",
        "Do not omit important details merely to make the answer shorter.",
        "Keep the answer clear, focused, and technically precise.",
    ]

    if require_citations:
        instructions.append(
            "Cite supporting sources using their identifiers, "
            "such as [S1] or [S2]. Place citations next to the claims they support."
        )

    if abstain_without_evidence:
        instructions.append(
            "If the context does not contain enough evidence, "
            "clearly say which information cannot be answered from the available sources. "
            "Do not guess or fill gaps with outside knowledge."
        )

    system_prompt = "\\n".join(instructions)

    user_prompt = (
        f"Document context:\\n{context}\\n\\n"
        f"Question:\\n{question.strip()}\\n\\n"
        "Provide a complete answer supported by the context."
    )

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
