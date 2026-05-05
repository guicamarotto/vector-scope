# VectorScope

> **VectorScope is a semantic search engine designed to simulate production-grade ML-powered retrieval systems.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.x-green?logo=django)](https://djangoproject.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-red?logo=pytorch)](https://pytorch.org)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)](https://react.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-336791?logo=postgresql)](https://github.com/pgvector/pgvector)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker)](https://docker.com)

---

## What is VectorScope?

VectorScope is a **full-stack semantic search application** built as a hands-on lab to study these stacks and architecture patterns across ML, backend, and frontend.

Instead of matching keywords, VectorScope converts documents and queries into **dense vector embeddings** using a PyTorch-backed transformer model, then retrieves the most semantically similar documents using **cosine similarity** over a PostgreSQL vector index.

This project intentionally mirrors patterns found in production ML systems:

- **Asynchronous indexing** via Celery + Redis (documents are indexed in the background, not blocking uploads)
- **Vector storage** via `pgvector`, a first-class PostgreSQL extension for similarity search
- **Caching layer** on hot search queries, with cache hit/miss observability
- **Structured logging** with request IDs and duration metrics per stage
- **Containerized** end-to-end via Docker Compose — one command to run the full stack

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                        Browser                          │
│              React + TypeScript (Vite)                  │
└──────────────────────┬──────────────────────────────────┘
                       │ REST API
┌──────────────────────▼──────────────────────────────────┐
│              Django REST Framework (API)                 │
│   /api/documents/    /api/search/?q=   /api/health/     │
└────────┬─────────────────────────┬───────────────────────┘
         │ post_save signal        │ search query
         ▼                         ▼
┌────────────────┐      ┌──────────────────────────────────┐
│  Celery Worker │      │         Redis Cache               │
│  (indexing)    │      │   TTL 60s · key = hash(query)    │
└───────┬────────┘      └──────────────────────────────────┘
        │ generate_embedding(doc_id)
        ▼
┌────────────────────────────────────┐
│  EmbeddingService (PyTorch)        │
│  model: all-MiniLM-L6-v2          │
│  output: float32[384]              │
└───────────────┬────────────────────┘
                │
                ▼
┌────────────────────────────────────┐
│  PostgreSQL + pgvector             │
│  documents · document_embeddings   │
│  cosine similarity search          │
└────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Backend | Django 5 + DRF | Battle-tested, explicit ORM, great for APIs |
| ML | PyTorch + sentence-transformers | Runs locally, model isolation pattern |
| Vector DB | PostgreSQL + pgvector | No extra infra, proves extension knowledge |
| Queue | Celery + Redis | Production-grade async, familiar to ML teams |
| Cache | Redis | Shared with Celery, TTL-based query cache |
| Frontend | React 18 + TypeScript + Vite | Modern SPA stack, fast iteration |
| Styling | Tailwind CSS | Utility-first, no runtime overhead |
| Infra | Docker Compose | Reproducible, mirrors multi-service deploys |

---

## Getting Started

### Prerequisites

- Docker & Docker Compose
- 1.5GB disk (model download on first run)

### Run

```bash
git clone https://github.com/guicamarotto/vector-scope.git
cd vector-scope
cp .env.example .env
docker compose up --build -d
```

Validation checks used in this lab:

```bash
curl http://localhost:8000/api/health/
curl -I http://localhost:5173
curl -I http://localhost:8000/admin/login/
curl -I http://localhost:8000/api/docs/
```

- Frontend: http://localhost:5173
- API: http://localhost:8000/api/
- Django Admin: http://localhost:8000/admin/
- Swagger UI: http://localhost:8000/api/docs/
- OpenAPI schema: http://localhost:8000/api/schema/

### Seed sample documents

```bash
docker compose exec api python manage.py seed_documents
```

---

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/health/` | Service health check |
| `GET` | `/api/docs/` | Swagger UI |
| `GET` | `/api/schema/` | OpenAPI schema |
| `POST` | `/api/documents/` | Upload a document (triggers async indexing) |
| `GET` | `/api/documents/` | List documents with indexing status |
| `GET` | `/api/search/?q=<query>` | Semantic search — returns ranked results |

### POST /api/documents/

```json
{
  "title": "Introduction to Transformers",
  "content": "Transformers are a type of neural network architecture..."
}
```

### GET /api/search/?q=neural+networks

```json
{
  "query": "neural networks",
  "cached": false,
  "results": [
    {
      "id": 1,
      "title": "Introduction to Transformers",
      "excerpt": "Transformers are a type of neural network...",
      "score": 0.923
    }
  ]
}
```

---

## Project Structure

```
vector-scope/
├── backend/
│   ├── apps/
│   │   ├── documents/       # Document model, API views, serializers
│   │   ├── search/          # Semantic search logic, pgvector queries
│   │   └── ml/              # EmbeddingService (PyTorch singleton)
│   ├── core/                # Django project settings, URLs, celery
│   ├── manage.py
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/      # SearchBar, ResultsList, UploadForm...
│   │   └── pages/           # Home (search), Upload
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
└── PRD.md
```

---

## Engineering Highlights

- **Singleton ML model loading** — model loads once per worker process, not per request
- **pgvector cosine ops** — `<=>` operator with HNSW index for sub-linear ANN search
- **Cache-aside pattern** — Redis cache checked before hitting Postgres, with structured hit/miss logs
- **Status state machine** — documents go through `pending → indexing → indexed | failed`
- **Structured JSON logs** — every request emits `request_id`, `duration_ms`, `cache_hit`, `result_count`

---

## Roadmap

- [ ] Hybrid search (BM25 + vector re-rank)
- [ ] Document chunking for long texts
- [ ] Filter by metadata (tags, date range)
- [ ] Streaming results via SSE
- [ ] Cloud deploy (GCP / Railway)
