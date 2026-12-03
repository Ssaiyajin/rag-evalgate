---
title: RAG-EvalGate
emoji: 📚
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
---

# RAG-EvalGate

[![RAG-EvalGate CI and Evaluation](https://github.com/Ssaiyajin/rag-evalgate/actions/workflows/rag-evaluation.yml/badge.svg?branch=main)](https://github.com/Ssaiyajin/rag-evalgate/actions/workflows/rag-evaluation.yml)

**A locally runnable Retrieval-Augmented Generation (RAG) system with automated retrieval and answer-quality evaluation gates.**

RAG-EvalGate is an end-to-end RAG application designed to evaluate retrieval quality, answer coverage, and citation validity. It combines semantic search, FAISS vector retrieval, Groq-hosted LLM generation, automated evaluation, FastAPI, Prometheus, Grafana, and containerized deployment.

The project is designed to be cloned and run locally. It does not require a hosted application deployment.

## Features

- **Document ingestion:** Markdown loading, text cleaning, and paragraph-aware chunking.
- **Semantic retrieval:** Sentence Transformers embeddings with FAISS cosine-similarity search.
- **Answer generation:** Groq-hosted LLM through an OpenAI-compatible API, with an optional Ollama adapter.
- **Source citations:** Generated answers reference retrieved chunks; citation references are structurally validated.
- **Evaluation:** Hit Rate@K, Mean Reciprocal Rank (MRR), lexical answer coverage, semantic similarity, and citation validity.
- **Quality gates:** Configurable evaluation thresholds.
- **API:** FastAPI question-answering and health endpoints.
- **Monitoring:** Prometheus request counters and latency histograms.
- **Observability dashboard:** Grafana dashboard with API traffic, latency, and application resource panels.
- **Containerization:** Docker and Docker Compose, with Podman support and persistent model caching.
- **CI:** GitHub Actions runs tests, ingestion, embedding generation, and retrieval evaluation.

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

## **Application Workflow**

```mermaid
flowchart LR
    DOC["Markdown Documents"] --> ING["Clean and Chunk Text"]
    ING --> EMB["Generate Embeddings"]
    EMB --> FAISS[("FAISS Vector Index")]
    USER["User Question"] --> API["FastAPI"]
    API --> RET["Retrieve Top-K Chunks"]
    FAISS --> RET
    RET --> PROMPT["Build Context Prompt"]
    PROMPT --> LLM["Groq Hosted LLM"]
    LLM --> VALIDATE["Validate Citations"]
    VALIDATE --> ANSWER["Answer and Sources"]
    ANSWER --> USER

    API --> METRICS["Prometheus Metrics"]
    METRICS --> GRAFANA["Grafana Dashboard"]

    DATA["Evaluation Questions"] --> EVAL["Retrieval and Answer Evaluation"]
    EVAL --> GATES["Quality Thresholds"]
    GATES --> RESULT["Pass or Fail"]
```

## **Grafana Observability Dashboard**

RAG-EvalGate includes a Grafana dashboard for monitoring API traffic, request latency, and application resource usage.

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
Prometheus collects metrics from the FastAPI `/metrics` endpoint. Grafana visualizes the collected data.

## **Technology Stack**

Area | Technologies

Language | Python

API | FastAPI, Uvicorn

Embeddings | Sentence Transformers

Vector search | FAISS, NumPy

LLM | Groq API

Optional local provider | Ollama

Evaluation | Custom retrieval and answer metrics

Monitoring | Prometheus Client, Prometheus

Visualization | Grafana

Containers | Docker, Docker Compose, Podman

CI | GitHub Actions

Testing | Python unittest

## **Run Locally with Docker Compose**

### **Prerequisites**

- Docker Desktop with Docker Compose.
- A Groq API key for hosted answer generation.

### **1. Clone the repository**

```
git clone https://github.com/Ssaiyajin/rag-evalgate.git
cd rag-evalgate
```

### **2. Configure the API key**
Create your local environment file using Windows PowerShell:

```
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your Groq API key:

```
RAG_HOSTED_API_KEY=your_actual_groq_api_key
```

**Keep **`.env`** private.** It is excluded from Git and must never be committed.

### **3. Start the application**

```
docker compose up -d --build
```

Docker builds the application image and starts the API container.

On first startup, Sentence Transformers downloads the embedding model into a persistent Docker volume. Subsequent container runs reuse the cached model.

### **4. Access the API**

Endpoint | Purpose

`http://localhost:8000/health` | Health check

`http://localhost:8000/docs` | Interactive API documentation

`http://localhost:8000/ask` | RAG question-answering endpoint

`http://localhost:8000/metrics` | Prometheus metrics

Example request:

```
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "How does Docker port publishing work?"}'
```

The response includes the generated answer, provider, retrieved evidence, and citation-validation results.

### **5. Start monitoring (optional)**
Start Prometheus and Grafana alongside the API:

```
docker compose --profile monitoring up -d
```

Configure a strong local Grafana administrator password using `GRAFANA_ADMIN_PASSWORD` in `.env`.

Monitoring endpoints:

Service | URL

Grafana | `http://localhost:3000`

Prometheus | `http://localhost:9090`

Prometheus targets | `http://localhost:9090/targets`

Grafana login:

- Username: `admin`
- Password: The configured Grafana administrator password.
The dashboard and Prometheus datasource are automatically provisioned from the repository configuration.

### **6. Manage the application**

```
# View running services
docker compose ps

# View application logs
docker compose logs -f

# Stop and remove containers and networks
docker compose down

# Restart the application
docker compose up -d
```

The named model-cache volume is retained when running `docker compose down`. To remove it as well, use:

```
docker compose down --volumes
```

## **Run Locally with Podman**
Podman is supported as an alternative container runtime.

### **Prerequisites**

- Podman Desktop installed.
- A running Podman machine.
- Podman Compose available.
On Windows, start the Podman machine if necessary:

```
podman machine start
```

### **Start the application**
Use the same `.env` file created for Docker. Do not overwrite an existing `.env` containing your API key.

```
podman compose up -d --build
```

Check the containers:

```
podman compose ps
```

Check application health:

```
Invoke-RestMethod http://localhost:8000/health
```

Open API documentation:

[http://localhost:8000/docs](http://localhost:8000/docs?utm_source=chatgpt.com)

### **Start monitoring**

```
podman compose --profile monitoring up -d
```

Monitoring endpoints:

- Grafana: [http://localhost:3000](http://localhost:3000?utm_source=chatgpt.com)
- Prometheus: [http://localhost:9090](http://localhost:9090?utm_source=chatgpt.com)
- Prometheus targets: [http://localhost:9090/targets](http://localhost:9090/targets?utm_source=chatgpt.com)
Stop the application:

```
podman compose down
```

The named model-cache volume is retained when the application is stopped.

## **Evaluation**
The project uses a curated dataset of **36 evaluation questions** across **9 technical documents**.

### **Retrieval metrics**

- **Hit Rate@K:** Whether the expected source document appears in the top K retrieved results.
- **MRR:** Rewards retrieving the expected source document closer to the top of the result list.
Current retrieval evaluation:

Metric | Result

Evaluation questions | 36

Hit Rate@5 | 1.0000

MRR | 0.9861

### **Chunk-size experiment**

Chunk size | Chunks generated | Hit Rate@5 | MRR

400 characters | 124 | 1.0000 | 0.9861

800 characters | 57 | 1.0000 | 0.9861

1200 characters | 38 | 1.0000 | 1.0000

These results are specific to the current corpus and evaluation questions. They should not be interpreted as evidence of equivalent performance on arbitrary external datasets.

### **Answer evaluation**
Generated answers are assessed using:

- Lexical answer coverage against expected facts.
- Embedding-based semantic similarity.
- Structural citation validity.
These are evaluation signals, not proof of factual correctness. Lexical overlap and embedding similarity can fail to detect unsupported claims or subtle contradictions. Citation validation checks whether cited source identifiers exist; it does not prove that a source entails the associated statement.

## **Run Tests and Evaluations Locally**
Create and activate a Python virtual environment, then install dependencies:

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run the unit tests:

```
python -m unittest discover -s tests -v
```

Run ingestion and retrieval evaluation:

```
python -m src.ingest.pipeline
python -m src.retrieval.embedder
python -m src.evaluation.evaluate_retrieval
python -m src.evaluation.evaluate_answers
```

Hosted generation evaluation requires `RAG_HOSTED_API_KEY` to be set in the environment:

```
python -m src.evaluation.evaluate_generation
```

Evaluation reports are generated under `evals/results/` and are excluded from Git.

## **Configuration**

- `configs/generation.json` controls provider selection, generation settings, and citation requirements.
- `configs/evaluation.json` defines retrieval and generation quality thresholds.
- `.env` supplies the hosted API key and optional Grafana administrator password at runtime.
- `prometheus/prometheus.yml` configures Prometheus scraping.
- `grafana/provisioning/datasources/prometheus.yml` provisions the Prometheus datasource.
- `grafana/provisioning/dashboards/provider.yml` provisions the Grafana dashboard.
- `grafana/dashboards/rag-evalgate-overview.json` defines the dashboard panels.
The local Ollama adapter is optional and disabled by default.

## **CI Pipeline**
GitHub Actions runs the automated test suite and retrieval evaluation on repository changes.

The CI workflow includes:

1. Dependency installation.
2. Unit tests.
3. Document ingestion.
4. Embedding generation.
5. Retrieval evaluation and threshold enforcement.
6. Lexical answer-coverage evaluation.
7. Evaluation report upload as a workflow artifact.
Hosted generation evaluation is not part of CI because it requires an external API key and consumes hosted inference quota.

## **Limitations**

- The evaluation corpus contains only nine curated technical documents and 36 questions.
- Retrieval relevance is evaluated at the source-document level.
- Answer coverage is primarily lexical and does not establish factual correctness.
- Semantic similarity is an approximate signal, not a factuality metric.
- Citation validation checks reference structure rather than semantic entailment.
- Hosted answer generation requires an internet connection and a valid Groq API key.
- The embedding model runs locally on CPU by default.

## **Future Improvements**

- Expand and diversify the evaluation dataset.
- Add stronger answer faithfulness and factual-consistency evaluation.
- Evaluate retrieval across additional embedding models and vector indexes.
- Improve chunking and retrieval strategies.
- Add more comprehensive performance and load testing.
- Improve local LLM configuration and provider fallback testing.

## **Author**
**Nihar Sawant** — DevOps & Software Engineer, interested in automation, cloud, and machine learning.

GitHub: [Ssaiyajin](https://github.com/Ssaiyajin?utm_source=chatgpt.com)