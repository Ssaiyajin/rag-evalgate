
from src.retrieval.search import Retriever

from .citations import validate_citations
from .config import load_generation_config
from .prompt import build_messages
from .router import GenerationRouter


class RAGGenerationPipeline:
    """Connect retrieval, generation, and citation validation."""

    def __init__(
        self,
        config: dict | None = None,
        retriever=None,
        router=None,
    ):
        self.config = (
            config if config is not None else load_generation_config()
        )

        self.retriever = (
            retriever if retriever is not None else Retriever()
        )
        self.router = (
            router if router is not None else GenerationRouter(self.config)
        )

    def answer(self, question: str) -> dict:
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        generation_config = self.config["generation"]

        top_k = generation_config.get("top_k", 5)
        require_citations = generation_config.get(
            "require_citations", True
        )
        abstain_without_evidence = generation_config.get(
            "abstain_without_evidence", True
        )

        retrieved_chunks = self.retriever.search(
            question,
            top_k=top_k,
        )

        messages = build_messages(
            question=question,
            retrieved_chunks=retrieved_chunks,
            require_citations=require_citations,
            abstain_without_evidence=abstain_without_evidence,
        )

        answer = self.router.generate(messages)

        citation_validation = validate_citations(
            answer=answer,
            retrieved_chunks=retrieved_chunks,
            require_citations=require_citations,
        )

        return {
            "question": question,
            "answer": answer,
            "provider": self.router.last_provider,
            "retrieved_chunks": retrieved_chunks,
            "citation_validation": citation_validation,
        }
