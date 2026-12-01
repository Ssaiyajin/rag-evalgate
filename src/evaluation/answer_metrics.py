
import re
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

STOP_WORDS = {
    "are", "is", "the", "a", "an", "at", "of", "in",
    "to", "and", "with", "on", "for", "by",
    "does", "do", "did", "itself", "they", "them",
    "that", "this", "these", "those", "use", "using"
}


def extract_keywords(text: str) -> set[str]:
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())

    return {
        stemmer.stem(word)
        for word in words
        if word not in STOP_WORDS
    }


def answer_coverage(
    retrieved_chunks: list[dict],
    answer_key: list[str]
) -> dict:
    if not answer_key:
        raise ValueError("Answer key cannot be empty.")

    retrieved_text = " ".join(
        chunk["content"]
        for chunk in retrieved_chunks
    )

    retrieved_keywords = extract_keywords(retrieved_text)

    matched_facts = []
    missing_facts = []

    for fact in answer_key:
        expected_keywords = extract_keywords(fact)
        matched_keywords = expected_keywords & retrieved_keywords
        missing_keywords = expected_keywords - retrieved_keywords

        if expected_keywords and not missing_keywords:
            matched_facts.append(fact)
        else:
            missing_facts.append({
                "fact": fact,
                "missing_keywords": sorted(missing_keywords),
                "matched_keywords": sorted(matched_keywords),
            })

    coverage = len(matched_facts) / len(answer_key)

    return {
        "coverage": coverage,
        "matched_facts": matched_facts,
        "missing_facts": missing_facts,
        "total_facts": len(answer_key),
    }

def generated_answer_coverage(
    answer: str,
    answer_key: list[str],
) -> dict:
    """Measure expected-fact keyword coverage in a generated answer."""

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string.")

    if not answer_key:
        raise ValueError("Answer key cannot be empty.")

    answer_keywords = extract_keywords(answer)

    matched_facts = []
    missing_facts = []

    for fact in answer_key:
        expected_keywords = extract_keywords(fact)

        matched_keywords = expected_keywords & answer_keywords
        missing_keywords = expected_keywords - answer_keywords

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