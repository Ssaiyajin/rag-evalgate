
def reciprocal_rank(
    results: list[dict],
    expected_source: str
) -> float:
    """Calculate the reciprocal rank of the first relevant result."""

    for rank, result in enumerate(results, start=1):
        if result["source"] == expected_source:
            return 1.0 / rank

    return 0.0


def hit_rate(
    evaluation_results: list[dict]
) -> float:
    """Calculate the proportion of questions with a relevant result."""

    if not evaluation_results:
        raise ValueError("Evaluation results cannot be empty.")

    hits = sum(
        result["reciprocal_rank"] > 0
        for result in evaluation_results
    )

    return hits / len(evaluation_results)


def mean_reciprocal_rank(
    evaluation_results: list[dict]
) -> float:
    """Calculate Mean Reciprocal Rank."""

    if not evaluation_results:
        raise ValueError("Evaluation results cannot be empty.")

    total = sum(
        result["reciprocal_rank"]
        for result in evaluation_results
    )

    return total / len(evaluation_results)
