import re


CITATION_PATTERN = re.compile(r"\[S(\d+)\]")


def validate_citations(
    answer: str,
    retrieved_chunks: list[dict],
    require_citations: bool = True,
) -> dict:
    """Validate citation references against retrieved evidence."""

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string.")

    if not answer.strip():
        raise ValueError("Answer cannot be empty.")

    available_sources = {
        f"S{index}"
        for index, chunk in enumerate(
            (
                chunk for chunk in retrieved_chunks
                if chunk.get("content", "").strip()
            ),
            start=1,
        )
    }

    found_citations = CITATION_PATTERN.findall(answer)

    citations = list(dict.fromkeys(
        f"S{citation}" for citation in found_citations
    ))

    valid_citations = [
        citation for citation in citations
        if citation in available_sources
    ]

    invalid_citations = [
        citation for citation in citations
        if citation not in available_sources
    ]

    missing_citations = (
        require_citations and not citations
    )

    return {
        "is_valid": (
            bool(valid_citations)
            and not invalid_citations
            and not missing_citations
        ) if require_citations else not invalid_citations,
        "valid_citations": valid_citations,
        "invalid_citations": invalid_citations,
        "missing_citations": missing_citations,
    }