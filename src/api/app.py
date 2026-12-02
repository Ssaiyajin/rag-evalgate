
from functools import lru_cache

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.generation.pipeline import RAGGenerationPipeline

import logging

app = FastAPI(
    title="RAG-EvalGate API",
    description="A RAG question-answering API with citation validation.",
    version="1.0.0",
)


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class AskResponse(BaseModel):
    question: str
    answer: str
    provider: str | None
    retrieved_chunks: list[dict]
    citation_validation: dict


@lru_cache(maxsize=1)
def get_pipeline() -> RAGGenerationPipeline:
    """Create the pipeline only when the first question is submitted."""
    return RAGGenerationPipeline()


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask", response_model=AskResponse)
def ask(
    request: AskRequest,
    pipeline: RAGGenerationPipeline = Depends(get_pipeline),
    ):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=422,
            detail="Question cannot be empty.",
        )

    try:
        result = pipeline.answer(question)
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        logging.exception("RAG API request failed")
        raise HTTPException(
            status_code=503,
            detail="The question-answering service is currently unavailable.",
        ) from exc