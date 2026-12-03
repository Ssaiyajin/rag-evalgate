import time
import logging
from functools import lru_cache

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from pydantic import BaseModel, Field, field_validator
from websockets import route

from src.generation.pipeline import RAGGenerationPipeline
from prometheus_client import CONTENT_TYPE_LATEST

from src.monitoring.metrics import record_request, get_metrics

logger = logging.getLogger(__name__)

app = FastAPI(
    title="RAG-EvalGate API",
    description="A RAG question-answering API with citation validation.",
    version="1.0.0",
)

@app.middleware("http")
async def prometheus_monitoring(request: Request, call_next):
    start_time = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        return response

    finally:
        route = request.scope.get("route")
        endpoint = route.path if route else "unmatched"

        if endpoint != "/metrics":
            duration = time.perf_counter() - start_time

            record_request(
                method=request.method,
                endpoint=endpoint,
                status=status_code,
                duration=duration,
            )
class AskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=2000,
        examples=["What does Docker port publishing do?"],
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty.")

        return value


class AskResponse(BaseModel):
    question: str
    answer: str
    provider: str | None
    retrieved_chunks: list[dict]
    citation_validation: dict


class HealthResponse(BaseModel):
    status: str


class ErrorResponse(BaseModel):
    detail: str


@lru_cache(maxsize=1)
def get_pipeline() -> RAGGenerationPipeline:
    """Create the pipeline only when needed."""
    return RAGGenerationPipeline()


@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "healthy"}

@app.get("/metrics", include_in_schema=False)
def metrics():
    content, content_type = get_metrics()

    return Response(
        content=content,
        media_type=content_type,
    )


@app.post(
    "/ask",
    response_model=AskResponse,
    responses={
        422: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
)
def ask(
    request: AskRequest,
    pipeline: RAGGenerationPipeline = Depends(get_pipeline),
):
    try:
        return pipeline.answer(request.question)

    except ValueError:
        logger.warning("event=rag_request_rejected reason=invalid_question")
        raise HTTPException(
            status_code=422,
            detail="Question could not be processed.",
        ) from None

    except Exception as exc:
        logger.error(
            "event=rag_request_failed exception_type=%s",
            type(exc).__name__,
        )
        raise HTTPException(
            status_code=503,
            detail="The question-answering service is currently unavailable.",
        ) from None
