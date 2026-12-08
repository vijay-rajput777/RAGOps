# RAGOps

RAGOps is an MVP for operating and evaluating Retrieval-Augmented Generation (RAG) pipelines. It captures traces from RAG runs, stores them, scores them with an evaluation engine, and shows the results in a dashboard.

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/be0239ee-c520-4f2a-aecd-7e288b36934e" />


## Features

- **Python SDK & tracing** – log queries, retrieved chunks, prompts, responses, and latency
- **FastAPI backend** – ingest traces and query runs over HTTP
- **PostgreSQL data model** – projects, runs, traces, chunks, and evaluation results
- **RAG evaluation engine** – score runs on retrieval relevance, faithfulness, and answer relevance
- **React dashboard** – browse traces, review evaluation scores, and filter by project, date, and score
- **Deployment** – containerized services with Docker

See [ROADMAP.md](ROADMAP.md) for the phased build plan.

## Architecture

```
SDK (Python) ──> FastAPI backend ──> PostgreSQL
                       │
                       ├──> Evaluation engine
                       │
React dashboard <──────┘
```

## Getting started

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Docker (optional, for containerized setup)

### Setup

```bash
# Clone the repository
git clone https://github.com/<your-username>/RAGOps.git
cd RAGOps

# Python SDK and backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ./sdk -e ./backend

# Dashboard
cd dashboard
npm install
```

### Configuration

Copy the example environment file and fill in your values:

```bash
cp .env.example .env
```

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection string |
| `RAGOPS_API_URL` | Backend URL used by the SDK and dashboard |

### Run

```bash
# Backend
uvicorn app.main:app --reload

# Dashboard
npm run dev
```

## Usage

```python
from ragops import trace

@trace(project="my-rag-app")
def answer(query: str) -> str:
    chunks = retrieve(query)
    return generate(query, chunks)
```

## Project structure

```
RAGOps/
├── sdk/          # Python SDK and tracing
├── backend/      # FastAPI application
├── dashboard/    # React dashboard
├── evaluation/   # RAG evaluation engine
├── ROADMAP.md
└── README.md
```

## Development

```bash
pytest           # Python tests
npm test         # Dashboard tests
```

## Contributing

1. Fork the repository and create a feature branch.
2. Make your changes with tests.
3. Open a pull request describing the change.

## License

Add a license here (for example, MIT) before publishing.
