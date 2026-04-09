# sentence-transformer-test

A full-stack food search app. The backend exposes a FastAPI REST API over a SQLite database of food items (BLS nutrition data). Food names are also embedded into a ChromaDB vector store using a multilingual sentence-transformer for semantic search. The frontend is a React/TypeScript app built with Vite.

## Project layout

```
backend/    Python backend (FastAPI + SQLAlchemy + ChromaDB)
frontend/   React/TypeScript frontend (Vite + pnpm)
```

## Backend

**Stack:** Python 3.12, FastAPI, SQLAlchemy, Alembic, ChromaDB, sentence-transformers, uv

**Run from `backend/`.**

```bash
# Install dependencies
uv sync

# Install dev dependencies (scikit-learn, plotly)
uv sync --group dev

# Start the API server
uv run uvicorn app.main:app --reload
# → http://localhost:8000
```

### Database

SQLite database at `backend/foods.db`. Schema managed by Alembic.

```bash
# Apply migrations
uv run alembic upgrade head

# Import food data from a BLS xlsx/zip file or URL
uv run python scripts/import_foods.py <path-or-url>
```

### ChromaDB vector store

Persisted at `backend/chroma_db/`. Food names are embedded with `paraphrase-multilingual-MiniLM-L12-v2`. The `bls_code` is stored as metadata alongside the vector.

```bash
# Populate ChromaDB from the SQLite database
uv run python scripts/embed_foods_to_chroma.py

# 3D t-SNE visualisation of the embeddings (opens browser)
uv run python scripts/visualize_chroma_tsne.py
```

### API

`GET /foods?q=<query>` — full-text search over food names (SQL ILIKE).

## Frontend

**Stack:** React 18, TypeScript, Vite, pnpm

```bash
cd frontend
pnpm install
pnpm dev
# → http://localhost:5173
```
