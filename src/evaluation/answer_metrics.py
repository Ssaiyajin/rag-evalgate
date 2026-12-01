
import re
from nltk.stem import SnowballStemmer


stemmer = SnowballStemmer("english")

STOP_WORDS = {
    "are", "is", "the", "a", "an", "at", "of", "in",
    "to", "and", "with", "on", "for", "by",
    "does", "do", "did", "itself", "they", "them",
    "that", "this", "these", "those", "use", "using",
}

NEGATION_WORDS = {
    "no", "not", "never", "without", "neither", "nor",
    "cannot",
}

CONTRACTIONS = {
    "can't": "cannot",
    "don't": "do not",
    "doesn't": "does not",
    "didn't": "did not",
    "isn't": "is not",
    "aren't": "are not",
    "wasn't": "was not",
    "weren't": "were not",
    "won't": "will not",
    "wouldn't": "would not",
    "shouldn't": "should not",
    "couldn't": "could not",
}


def extract_keywords(text: str) -> set[str]:
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    normalized = text.lower()

    for contraction, expanded in CONTRACTIONS.items():
        normalized = normalized.replace(contraction, expanded)

    words = re.findall(r"\b[a-z0-9]+\b", normalized)

    return {
        stemmer.stem(word)
        for word in words
        if word not in STOP_WORDS or word in NEGATION_WORDS
    }


def _validate_answer_key(answer_key: list[str]) -> None:
    if not isinstance(answer_key, list):
        raise TypeError("Answer key must be a list of strings.")

    if not answer_key:
        raise ValueError("Answer key cannot be empty.")

    if any(
        not isinstance(fact, str) or not fact.strip()
        for fact in answer_key
    ):
        raise ValueError(
            "Every answer key fact must be a non-empty string."
        )


def _calculate_coverage(
    candidate_keywords: set[str],
    answer_key: list[str],
) -> dict:
    matched_facts = []
    missing_facts = []

    for fact in answer_key:
        expected_keywords = extract_keywords(fact)

        matched_keywords = expected_keywords & candidate_keywords
        missing_keywords = expected_keywords - candidate_keywords

        if expected_keywords and not missing_keywords:
            matched_facts.append(fact)
        else:
            missing_facts.append({
                "fact": fact,
                "matched_keywords": sorted(matched_keywords),
                "missing_keywords": sorted(missing_keywords),
            })

    coverage = len(matched_facts) / len(answer_key)

    return {
        "coverage": coverage,
        "matched_facts": matched_facts,
        "missing_facts": missing_facts,
        "total_facts": len(answer_key),
    }


def answer_coverage(
    retrieved_chunks: list[dict],
    answer_key: list[str],
) -> dict:
    """Measure lexical coverage in retrieved evidence."""

    _validate_answer_key(answer_key)

    if not isinstance(retrieved_chunks, list):
        raise TypeError("Retrieved chunks must be a list.")

    retrieved_text = " ".join(
        chunk["content"]
        for chunk in retrieved_chunks
    )

    retrieved_keywords = extract_keywords(retrieved_text)

    return _calculate_coverage(retrieved_keywords, answer_key)


def generated_answer_coverage(
    answer: str,
    answer_key: list[str],
) -> dict:
    """Measure lexical coverage in a generated answer."""

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string.")

    _validate_answer_key(answer_key)

    answer_keywords = extract_keywords(answer)

    return _calculate_coverage(answer_keywords, answer_key)
