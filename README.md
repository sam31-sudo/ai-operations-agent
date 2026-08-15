# ops-agent

A LangGraph-based incident investigation agent for on-call operations teams. Given an incident ID, the agent retrieves the case, reconstructs a timeline of what happened, produces a severity analysis, and drafts a post-incident report — pausing for human approval on any run flagged as high severity.

![Human-in-the-loop approval flow](assets/ops_agent_hitl.gif)

## What it does

- **Investigate an incident on demand.** A ReAct-style planner picks tools one step at a time (fetch incident, load duration, load timeline) and stops as soon as it has what it needs.
- **Build structured facts, analysis, and a report.** A LangGraph workflow moves the run through discrete `facts → analysis → report` nodes, each with typed Pydantic outputs.
- **Pause for human approval on high-severity runs.** The workflow calls `interrupt()` after analysis; approvers resume the run (approve or reject with a reason) from the dashboard or the API.
- **Survive process restarts.** State is persisted through a Postgres-backed LangGraph checkpointer, so an interrupted run can be resumed hours later with full context intact.
- **Ship with an operator UI and an evaluation harness.** A Next.js dashboard lists runs, renders facts / analysis / report artifacts, and exposes the approval dialog. An eval runner compares agent outputs against expected facts and reports a pass rate.

## Architecture

```
                ┌─────────────────────┐
                │  Next.js dashboard  │
                └──────────┬──────────┘
                           │  HTTP
                ┌──────────▼──────────┐
                │  FastAPI (api/)     │
                └──────────┬──────────┘
                           │
     ┌─────────────────────┼─────────────────────┐
     │                     │                     │
┌────▼─────┐        ┌──────▼──────┐       ┌──────▼──────┐
│  Agent   │        │  LangGraph  │       │   Evals     │
│ runtime  │        │  workflow   │       │  harness    │
│ (ReAct)  │        │ + interrupt │       │             │
└────┬─────┘        └──────┬──────┘       └─────────────┘
     │                     │
     │              ┌──────▼──────────┐
     │              │ Postgres        │
     └──────────────► checkpointer +  │
                    │ workflow_runs   │
                    └─────────────────┘
```

- **`agent/`** — ReAct planner, runtime loop, tool registry, and the three services the workflow calls into (`facts_extractor`, `analyzer`, `report_generator`).
- **`orchestration/`** — LangGraph state, nodes, and graph builder; the Postgres checkpointer wiring and the workflow-runs repository/service split.
- **`api/`** — FastAPI app exposing `/agent`, `/workflows`, `/evals`, and `/health` routes.
- **`evals/`** — Regression suite comparing extracted facts against expectations, invocable via CLI or the API.
- **`nextjs/`** — Operator dashboard (App Router, Tailwind, shadcn/ui).
- **`database/`** — Postgres connection helper and setup scripts for the `workflow_runs` table and the LangGraph checkpointer schema.

## Tech stack

- Python 3.10, LangGraph, LangChain, Anthropic SDK, FastAPI, Pydantic
- Postgres (via `psycopg`) for checkpointing and run tracking
- Next.js 15 (App Router), React, Tailwind, shadcn/ui
- Docker for both the API and the dashboard

## Getting started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Postgres 14+ (local or containerised)
- An Anthropic API key

### Environment

Copy `.env.example` to `.env` and fill in:

```bash
DB_HOST=localhost
ANTHROPIC_API_KEY=sk-ant-...
```

For the dashboard, copy `nextjs/.env.example` to `nextjs/.env.local`:

```bash
BACKEND_API_BASE_URL=http://127.0.0.1:8000
```

### Database setup

```bash
# Create the workflow_runs table
python database/scripts/create_workflow_runs_table.py

# Provision the LangGraph checkpointer schema
python database/scripts/setup_postgres_checkpointer.py
```

### Run the API

```bash
pip install -r requirements.txt
uvicorn api.main:app --reload --port 8000
```

Or via Docker:

```bash
docker build -t ops-agent-api .
docker run --rm -p 8000:8000 --env-file .env ops-agent-api
```

### Run the dashboard

```bash
cd nextjs
npm install
npm run dev
```

The dashboard runs on `http://localhost:3000` and talks to the API at `BACKEND_API_BASE_URL`.

### Run the evals

```bash
python evals/run_evals.py
```

Or trigger from the dashboard's Evaluations page (backed by `POST /evals/run`).

## Project layout

```
agent/          # ReAct planner, runtime, tools, services, schemas
api/            # FastAPI routes and request/response schemas
database/       # Postgres connection + setup scripts
evals/          # Regression suite for facts extraction
nextjs/         # Operator dashboard
orchestration/  # LangGraph state, nodes, graph, checkpointer wiring
```

## License

MIT. See [LICENSE](LICENSE).
