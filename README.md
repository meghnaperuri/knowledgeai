# KnowledgeAI

A local-first document question-answering application demonstrating retrieval-augmented generation (RAG), REST APIs, persistence, containerization and CI.

## Architecture

Browser → FastAPI → overlapping text chunks → SQLite → sparse term-frequency cosine retrieval → optional LLM generation → answer and source excerpts.

The default extractive mode requires no API key or paid service. Optional generation sends retrieved excerpts and the question to OpenAI. Retrieval is lexical, not dense semantic embedding search; citations are returned as chunk IDs and excerpts, not independently verified model claims.

## Run locally

```sh
docker compose up --build
```

Open http://localhost:8000 (stop CareerFlow first if it uses port 8000). API documentation: http://localhost:8000/docs.

Paste a document named `cloud-guide` containing `Terraform defines infrastructure as code. ECS Fargate runs containers without managing servers.` Then ask `What does Terraform do?`.

Optional: create a local `.env` containing `OPENAI_API_KEY=your-key` before starting Compose. API usage may cost money. Never commit keys or confidential documents.

## Development

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
uvicorn app.main:app --reload
```

## API

- GET /health: health check
- POST /documents: JSON `{"source":"name","text":"document"}` (replaces existing source)
- POST /ask: JSON `{"question":"query"}`

## Limitations

Local demo only: no authentication, tenant isolation, rate limits, PDF parsing or production deployment. Do not expose publicly. Retrieval scans stored chunks; larger collections would benefit from indexed vector retrieval. Optional LLM answers can be incorrect and should be checked against sources. CI tests retrieval and builds the container.
