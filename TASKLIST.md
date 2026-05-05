# VectorScope — Task Checklist

> Mark items as done at the end of each milestone. Decisions default to the lightest local-runnable option.

---

## Milestone 0 — Branding & Repo Foundation
- [x] `README.md` with strong branding, architecture diagram, tech table, API reference
- [x] `.gitignore` (Python, Node, Docker, ML model cache)
- [x] `LICENSE` (MIT)
- [x] `.env.example` with all required variables

---

## Milestone 1 — Project Scaffolding & Docker Compose
- [x] `docker-compose.yml` (services: api, worker, db, redis)
- [x] `backend/Dockerfile` (multi-stage Python 3.11-slim)
- [x] `frontend/Dockerfile` (Node 20-slim, Vite dev server)
- [x] `backend/` directory structure
- [x] `frontend/` directory structure (Vite + React + TypeScript)
- [x] `docker/postgres/init.sql` (enable pgvector extension)

---

## Milestone 2 — Django Backend Base
- [x] Django project setup (`core/` package: settings, urls, wsgi, asgi)
- [x] `settings.py` — env-based config via `python-decouple`
- [x] `requirements.txt` pinned
- [x] Apps: `documents`, `search`, `ml`
- [x] Model `Document` (id, title, content, status, created_at)
- [x] Model `DocumentEmbedding` (document_id FK, vector via pgvector)
- [x] Migration enabling pgvector + creating tables
- [x] `GET /api/health/` — returns `{"status": "ok"}`
- [x] Django admin registered for Document
- [x] Superuser created via env on startup (entrypoint.sh)

---

## Milestone 3 — ML Service (PyTorch Embeddings)
- [x] `apps/ml/embedding_service.py` — `EmbeddingService` singleton
- [x] Model: `all-MiniLM-L6-v2` via `sentence-transformers` (PyTorch backend, ~80MB)
- [x] `encode(text: str) -> list[float]` method
- [x] Model loaded once per process (module-level singleton)
- [x] `apps/ml/tests/test_embedding_service.py` — unit tests

---

## Milestone 4 — Async Indexing Pipeline (Celery)
- [x] `core/celery.py` — Celery app setup
- [x] `apps/documents/tasks.py` — `generate_embedding(document_id)` task
  - [x] Fetch document from DB
  - [x] Call `EmbeddingService.encode()`
  - [x] Save `DocumentEmbedding`
  - [x] Update `document.status = 'indexed'` (or `'failed'`)
- [x] `apps/documents/signals.py` — `post_save` dispatch on Document creation
- [x] Status state machine: `pending → indexing → indexed | failed`

---

## Milestone 5 — REST API Endpoints
- [x] `POST /api/documents/` — create document, returns `{id, status: "pending"}`
- [x] `GET /api/documents/` — list with status + pagination
- [x] `GET /api/search/?q=` — semantic search
  - [x] Convert query to embedding
  - [x] Cosine similarity via pgvector `<=>` operator
  - [x] Cache result in Redis (TTL 60s, key = `search:{sha256(q)}`)
  - [x] Return `{query, cached, results: [{id, title, excerpt, score}]}`
- [x] Structured logging per request: `duration_ms`, `cache_hit`, `result_count`
- [x] CORS configured for frontend origin

---

## Milestone 6 — React Frontend (Vite + TypeScript)
- [x] Vite project bootstrapped (`react-ts` template)
- [x] Tailwind CSS configured
- [x] API client (`src/api/client.ts`) — typed fetch wrapper
- [x] Components:
  - [x] `SearchBar` — input + submit, controlled
  - [x] `ResultsList` — list container
  - [x] `ResultItem` — title, excerpt, score badge
  - [x] `UploadForm` — title + content textarea + submit
  - [x] `StatusBadge` — `pending | indexing | indexed | failed`
- [x] Pages:
  - [x] `/` — search page (idle/loading/success/error states)
  - [x] `/upload` — upload page with feedback
- [x] React Router for navigation
- [x] Loading skeletons on search
- [x] Error and empty-state handling

---

## Milestone 7 — Tests & Observability
- [x] `pytest` + `pytest-django` setup (`pytest.ini`)
- [x] Unit tests: `EmbeddingService`
- [x] Unit tests: search query logic (mock pgvector)
- [x] Integration test: `POST /api/documents/` → Celery task → `GET /api/search/`
- [x] Structured JSON log fields: `request_id`, `duration_ms`, `cache_hit`, `result_count`
- [x] Log cache hit/miss in search endpoint

---

## Milestone 8 — Polish & Portfolio Extras
- [x] Management command `seed_documents` — inserts 20 sample docs and dispatches indexing tasks
- [x] Relevance score displayed in `ResultItem`
- [x] Document count shown in search page header
- [x] README: finalize with exact run instructions verified against Docker Compose
- [ ] Git tags: `v0.1.0` after Milestone 5, `v1.0.0` after Milestone 8 (blocked in this environment: no `.git` directory available)

---

## API Documentation (Swagger)
- [x] OpenAPI schema endpoint available at `/api/schema/`
- [x] Swagger UI available at `/api/docs/`
