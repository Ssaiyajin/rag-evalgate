# RAG-EvalGate

[![CI and evaluation](https://github.com/Ssaiyajin/rag-evalgate/actions/workflows/rag-evaluation.yml/badge.svg?branch=main)](https://github.com/Ssaiyajin/rag-evalgate/actions/workflows/rag-evaluation.yml)

RAG-EvalGate is a local Retrieval-Augmented Generation (RAG) application for evaluating document retrieval and generated answers. It indexes Markdown documents with Sentence Transformers and FAISS, exposes a FastAPI question-answering API, and supports Groq-hosted generation with an optional Ollama provider.

The repository also includes retrieval and answer evaluations, Prometheus metrics, and optional Grafana monitoring.

## Features

- Markdown document ingestion, text cleaning, and paragraph-aware chunking.
- Semantic search using Sentence Transformers embeddings and FAISS.
- Answer generation through Groq or the optional Ollama adapter.
- Retrieved-source citations with structural citation validation.
- Retrieval and answer-quality evaluation with configurable thresholds.
- FastAPI question-answering, health, and metrics endpoints.
- Optional Prometheus and Grafana monitoring.
- Docker Compose and Podman support with persistent model caching.
- GitHub Actions tests and evaluation workflow.

## Architecture

The architecture separates document ingestion, retrieval, generation, evaluation, and monitoring.

```mermaid
flowchart TB
    DOC["Technical Markdown Documents"]

    subgraph ING["Document Ingestion"]
        CLEAN["Text Cleaning"]
        CHUNK["Paragraph-Aware Chunking"]
        EMBED["Sentence Transformer Embeddings"]
        FAISS[("FAISS Vector Index")]
        DOC --> CLEAN --> CHUNK --> EMBED --> FAISS
    end

    subgraph RAG["RAG Application"]
        USER["User / Client"]
        API["FastAPI"]
        RET["Semantic Retrieval"]
        PROMPT["Prompt Construction"]
        LLM["Groq Hosted LLM"]
        CIT["Citation Validation"]
        ANSWER["Answer + Citations"]

        USER --> API --> RET
        RET --> PROMPT --> LLM --> CIT --> ANSWER
        ANSWER --> USER
    end

    FAISS --> RET

    subgraph EVAL["Evaluation and Quality Gates"]
        DATA["Evaluation Dataset"]
        METRICS["Retrieval and Answer Metrics"]
        GATES["Configurable Thresholds"]
        DATA --> METRICS --> GATES
    end

    subgraph OBS["Observability"]
        PROM["Prometheus"]
        GRAF["Grafana"]
        API --> PROM --> GRAF
    end
```

## Grafana dashboard

The optional Grafana dashboard visualizes API traffic, latency, and process metrics.

![RAG-EvalGate Grafana dashboard](./docs/dashboard.png)

Dashboard panels include:

- Total API requests.
- Successful requests (2xx).
- Server errors (5xx).
- Active endpoints.
- Requests per second.
- HTTP responses by status.
- API latency p95.
- Average API latency.
- Process memory.
- Process CPU usage.

Prometheus collects metrics from the FastAPI `/metrics` endpoint.

## Technology stack

| Area | Technologies |
|---|---|
| Language | Python |
| API | FastAPI, Uvicorn |
| Embeddings | Sentence Transformers |
| Vector search | FAISS, NumPy |
| Hosted LLM | Groq API |
| Optional local LLM | Ollama |
| Evaluation | Retrieval and answer metrics |
| Monitoring | Prometheus Client, Prometheus, Grafana |
| Containers | Docker, Docker Compose, Podman |
| CI and tests | GitHub Actions, Python `unittest` |

## Run locally with Docker Compose

### Prerequisites

- Docker with the Compose plugin.
- A Groq API key for hosted answer generation.

### Clone and configure

```sh
git clone https://github.com/Ssaiyajin/rag-evalgate.git
cd rag-evalgate
cp .env.example .env
```

In Windows PowerShell, use:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set the Groq API key and a unique, strong Grafana password:

```dotenv
RAG_HOSTED_API_KEY=your_actual_groq_api_key
GRAFANA_ADMIN_PASSWORD=your_unique_strong_password
```

Compose requires `GRAFANA_ADMIN_PASSWORD` even when you do not start the monitoring profile. Keep `.env` private; it is excluded from Git. Never commit API keys or passwords.

### Start the application

```sh
docker compose up -d --build
```

The first startup downloads the embedding model into a persistent Docker volume. Later runs reuse the cache.

### API endpoints

| Endpoint | Purpose |
|---|---|
| `http://localhost:8000/health` | Health check |
| `http://localhost:8000/docs` | Interactive API documentation |
| `http://localhost:8000/ask` | Question-answering endpoint |
| `http://localhost:8000/metrics` | Prometheus metrics |

Example request:

```sh
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "How does Docker port publishing work?"}'
```

The response contains the answer, selected provider, retrieved chunks, and citation-validation result.

### Optional monitoring

```sh
docker compose --profile monitoring up -d
```

| Service | URL |
|---|---|
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| Prometheus targets | `http://localhost:9090/targets` |

Grafana username is `admin`; use the password configured in `.env`. The dashboard and Prometheus datasource are provisioned automatically.

### Manage the application

```sh
docker compose ps
docker compose logs -f
docker compose down
```

`docker compose down` retains named volumes. To remove cached model and monitoring data as well:

```sh
docker compose down --volumes
```

## Run with Podman

Podman Compose can be used in place of Docker Compose.

On Windows, start the Podman machine if it is not already running:

```powershell
podman machine start
```

Use the `.env` file configured above, then start the application:

```sh
podman compose up -d --build
```

Check status and health:

```powershell
podman compose ps
Invoke-RestMethod http://localhost:8000/health
```

Open the [API documentation](http://localhost:8000/docs). To start monitoring:

```sh
podman compose --profile monitoring up -d
```

Monitoring is available at [Grafana](http://localhost:3000) and [Prometheus](http://localhost:9090). Stop the services with:

```sh
podman compose down
```

## Evaluation

The evaluation dataset contains 36 questions covering 9 technical documents.

### Retrieval metrics

- **Hit Rate@K:** The fraction of questions for which the expected source is in the top K results.
- **Mean Reciprocal Rank (MRR):** Rewards ranking the expected source higher in the results.

The recorded corpus-specific baseline is:

| Metric | Result |
|---|---:|
| Questions | 36 |
| Hit Rate@5 | 1.0000 |
| MRR | 0.9861 |

Chunk-size experiment:

| Chunk size | Chunks | Hit Rate@5 | MRR |
|---:|---:|---:|---:|
| 400 characters | 124 | 1.0000 | 0.9861 |
| 800 characters | 57 | 1.0000 | 0.9861 |
| 1200 characters | 38 | 1.0000 | 1.0000 |

These results apply only to this corpus and dataset; they do not establish performance on other collections.

### Answer evaluation

Answer evaluation uses lexical coverage, embedding similarity, and citation structure. These metrics do not establish factual correctness: lexical or semantic similarity can miss unsupported claims, and citation validation does not test whether a source supports a statement.

## Development and testing

Create and activate a virtual environment, then install dependencies. In Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

Run the unit tests:

```sh
python -m unittest discover -s tests -v
```

Run ingestion, embedding generation, and evaluations:

```sh
python -m src.ingest.pipeline
python -m src.retrieval.embedder
python -m src.evaluation.evaluate_retrieval
python -m src.evaluation.evaluate_answers
```

Hosted generation evaluation also requires `RAG_HOSTED_API_KEY`:

```sh
python -m src.evaluation.evaluate_generation
```

Evaluation reports are written to `evals/results/` and are excluded from Git.

## Configuration

| File | Purpose |
|---|---|
| `configs/generation.json` | Provider selection, generation settings, and citation requirements |
| `configs/evaluation.json` | Retrieval and answer-quality thresholds |
| `.env` | Hosted API key and local Grafana administrator password |
| `prometheus/prometheus.yml` | Prometheus scrape configuration |
| `grafana/provisioning/datasources/prometheus.yml` | Grafana Prometheus datasource |
| `grafana/provisioning/dashboards/provider.yml` | Dashboard provisioning |
| `grafana/dashboards/rag-evalgate-overview.json` | Grafana dashboard definition |

The Ollama adapter is optional and disabled by default.

## Security and privacy

- Compose publishes the API, Prometheus, and Grafana ports on `127.0.0.1` only.
- The API and Prometheus metrics endpoint do not provide authentication. This configuration is for local development; do not expose the services directly to the internet or an untrusted network.
- Set a unique, strong `GRAFANA_ADMIN_PASSWORD` in `.env` before starting Compose; there is no default Grafana password. Never commit `.env` or send API keys in issue reports.
- With hosted generation enabled, prompts and retrieved document context are sent to Groq. Do not use confidential documents unless that data handling is approved for your use case.

For a public deployment, add an authenticated access layer, TLS, network restrictions, rate limiting, and managed secret storage before exposing the API or monitoring endpoints.

## CI

The GitHub Actions workflow runs on pushes, pull requests, and manual dispatch. It installs dependencies, runs the unit tests, ingests documents, generates embeddings, enforces retrieval thresholds, evaluates lexical answer coverage, and uploads evaluation reports.

Hosted generation evaluation is not run in CI because it requires an API key and uses hosted inference.

## Limitations

- The evaluation corpus consists of 9 technical documents and 36 questions; results may not generalize to other datasets.
- Retrieval relevance is measured at the source-document level.
- Lexical coverage and embedding similarity do not establish factual correctness.
- Citation validation checks reference structure, not whether the source entails the answer.
- Hosted generation requires an internet connection and a valid Groq API key.
- Embeddings run locally on CPU by default.

## Maintainer

[Nihar Sawant on GitHub](https://github.com/Ssaiyajin)
