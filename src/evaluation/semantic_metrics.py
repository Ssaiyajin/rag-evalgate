
from sentence_transformers import SentenceTransformer

from src.retrieval.embedder import MODEL_NAME


import re


NEGATION_WORDS = {
    "no",
    "not",
    "never",
    "without",
    "neither",
    "nor",
    "cannot",
    "can't",
    "don't",
    "doesn't",
    "didn't",
    "isn't",
    "aren't",
    "wasn't",
    "weren't",
    "won't",
    "wouldn't",
    "shouldn't",
    "couldn't",
}


def has_negation(text: str) -> bool:
    """Check whether text contains a negation term."""

    words = re.findall(r"\b[\w']+\b", text.lower())

    return any(word in NEGATION_WORDS for word in words)

class SemanticEvaluator:
    """Compare generated answers with expected facts using embeddings."""

    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME, device="cpu")

    
    def similarity(self, answer: str, expected_fact: str) -> float:
        """Return cosine similarity, rejecting mismatched negation."""

        if not isinstance(answer, str):
            raise TypeError("Answer must be a string.")

        if not isinstance(expected_fact, str):
            raise TypeError("Expected fact must be a string.")

        if not answer.strip() or not expected_fact.strip():
            raise ValueError("Answer and expected fact cannot be empty.")

        if has_negation(answer) != has_negation(expected_fact):
            return 0.0

        embeddings = self.model.encode(
            [answer, expected_fact],
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        score = float(embeddings[0] @ embeddings[1])

        return max(0.0, min(1.0, score))


    def evaluate(self, answer: str, answer_key: list[str]) -> dict:
        """Calculate similarity between an answer and every expected fact."""

        if not isinstance(answer, str):
            raise TypeError("Answer must be a string.")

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

        scores = [
            {
                "fact": fact,
                "similarity": self.similarity(answer, fact),
            }
            for fact in answer_key
        ]

        return {
            "average_similarity": sum(
                item["similarity"] for item in scores
            ) / len(scores),
            "fact_scores": scores,
        }
