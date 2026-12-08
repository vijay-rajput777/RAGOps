# RAGOps MVP – Skill Roadmap

## Overall roadmap

**MVP scope:** 6 phases
**Suggested duration:** 15–20 days, depending on your daily availability.

| # | Phase | Days |
|---|-------|------|
| 01 | Python SDK & tracing | Days 1–3 |
| 02 | FastAPI backend | Days 4–6 |
| 03 | PostgreSQL & data modeling | Days 7–8 |
| 04 | RAG evaluation engine | Days 9–12 |
| 05 | React dashboard | Days 13–16 |
| 06 | Integration & deployment | Days 17–20 |

## Phase details

### 01 – Python SDK & tracing (Days 1–3)
- [ ] Define the SDK surface for logging RAG runs (query, retrieved chunks, prompt, response, latency)
- [ ] Implement tracing decorators/context managers
- [ ] Write unit tests for the trace capture

### 02 – FastAPI backend (Days 4–6)
- [ ] Expose ingestion endpoint for trace data
- [ ] Expose query endpoints for traces and runs
- [ ] Add request validation and error handling

### 03 – PostgreSQL & data modeling (Days 7–8)
- [ ] Design schema for projects, runs, traces, chunks, and evaluations
- [ ] Write migrations
- [ ] Add indexes for common dashboard queries

### 04 – RAG evaluation engine (Days 9–12)
- [ ] Implement core metrics (e.g., retrieval relevance, faithfulness, answer relevance)
- [ ] Support running evaluations over stored traces
- [ ] Persist evaluation results and scores

### 05 – React dashboard (Days 13–16)
- [ ] Trace list and run detail views
- [ ] Evaluation score summaries and trends
- [ ] Basic filtering by project, date, and score

### 06 – Integration & deployment (Days 17–20)
- [ ] End-to-end test: SDK → API → DB → evaluation → dashboard
- [ ] Containerize services (Docker)
- [ ] Deploy and document setup steps
