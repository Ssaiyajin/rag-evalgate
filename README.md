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
#chatgpt-mermaid-_r_7j9_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_7j9_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_7j9_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_7j9_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-_r_7j9_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_7j9_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_7j9_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_7j9_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_7j9_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_7j9_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_7j9_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_7j9_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_7j9_ p{margin:0;}#chatgpt-mermaid-_r_7j9_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_7j9_ .label text,#chatgpt-mermaid-_r_7j9_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .node rect,#chatgpt-mermaid-_r_7j9_ .node circle,#chatgpt-mermaid-_r_7j9_ .node ellipse,#chatgpt-mermaid-_r_7j9_ .node polygon,#chatgpt-mermaid-_r_7j9_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .rough-node .label text,#chatgpt-mermaid-_r_7j9_ .node .label text,#chatgpt-mermaid-_r_7j9_ .image-shape .label,#chatgpt-mermaid-_r_7j9_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_7j9_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .rough-node .label,#chatgpt-mermaid-_r_7j9_ .node .label,#chatgpt-mermaid-_r_7j9_ .image-shape .label,#chatgpt-mermaid-_r_7j9_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_7j9_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_7j9_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_7j9_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-_r_7j9_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-_r_7j9_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_7j9_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-_r_7j9_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_7j9_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-_r_7j9_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_7j9_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_7j9_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_7j9_ .icon-shape,#chatgpt-mermaid-_r_7j9_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_7j9_ .icon-shape p,#chatgpt-mermaid-_r_7j9_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-_r_7j9_ .icon-shape .label rect,#chatgpt-mermaid-_r_7j9_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_7j9_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_7j9_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_7j9_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_7j9_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_7j9_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_7j9_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_7j9_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_7j9_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_7j9_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_7j9_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_7j9_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_7j9_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_7j9_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_7j9_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_7j9_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .node rect,#chatgpt-mermaid-_r_7j9_ .node circle,#chatgpt-mermaid-_r_7j9_ .node ellipse,#chatgpt-mermaid-_r_7j9_ .node polygon,#chatgpt-mermaid-_r_7j9_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_7j9_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_7j9_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_7j9_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_7j9_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_7j9_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}StartLoad Markdown DocumentsClean and Split TextGenerate EmbeddingsStore Vectors in FAISSReceive User QuestionEmbed QuestionRetrieve Top-K RelevantChunksConstruct Context-AwarePromptGenerate Answer with GroqValidate Citation ReferencesReturn Answer and SourcesEvaluation QuestionsRun Retrieval and AnswerEvaluationCalculate Evaluation MetricsApply Quality ThresholdsPass / Fail Evaluation GateFastAPI MetricsPrometheusGrafana Dashboard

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