# AGENTS.md

## Project Background

Refer to `./ProjectDescription.md` and `./docs/plans/2026-07-09-mvp-plan.md`

## Commands

```bash
# Backend
cd backend && uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend && npm run dev
```

## Architecture

- **Backend**: Python 3.11+ / FastAPI / LangChain ReAct Agent
- **MCP Server (FastMCP)**: Deferred post-MVP
- **Frontend**: React 18 + TypeScript + Tailwind CSS / Vite
- **Streaming**: SSE (Server-Sent Events) via `agent.astream_events()`
- **Knowledge Base**: JSON files, keyword-based search with jieba — **no vector DB**

## Design Principles

### Extensibility

- Code must be designed with extensibility in mind
- Use abstraction layers and interfaces for components that may need extension
- Avoid hard-coded values; use configuration instead
- Design components to be loosely coupled and easily testable

### MVP Decisions

- **No database**: All data stored as JSON files under `backend/data/`
- **No MCP**: Tool calling uses LangChain native `BaseTool`
- **Session-only memory**: `ConversationBufferMemory`, no cross-session persistence
- **Admin auth**: HTTP Basic Auth, password in `config.py`
- **Mock data only**: Orders, tickets, handoff — no external API integration

## Code Style Guidelines

Refer to `./CodeStyleGuidelines.md`

## Conventions

- Backend code lives under `backend/app/`, entry point is `app/main.py`
- Runtime data (KB, config) lives under `backend/data/`, NOT inside `app/`
- Each LangChain Tool is a standalone file in `app/tools/`
- Frontend pages in `src/pages/`, reusable components in `src/components/`
- State management: `useState`/`useReducer` only, no Redux

## Gotchas

- SSE response must set `Content-Type: text/event-stream` header
- Agent events must be formatted as SSE `data:` lines, not raw JSON
- Admin endpoints require Basic Auth middleware; do NOT forget to apply it
- System prompt is loaded from `data/config/agent_config.json` at runtime (hot-reload)
- `agent.astream_events()` yields intermediate steps — filter for `on_chat_model_stream` events for token streaming
- Error messages in SSE must be user-friendly — never expose raw exceptions to the client
- Validate empty/whitespace-only messages on both frontend and backend
- Handle `json.JSONDecodeError` when reading config/KB files — fall back to defaults gracefully
- `sse-starlette` package is in `requirements.txt` but NOT used — SSE is hand-rolled via `StreamingResponse`
- LangGraph `InMemorySaver` checkpointer persists memory across calls per `thread_id` — it's NOT `ConversationBufferMemory`
- Memory is session-only (lost on restart), with no TTL/cleanup (acceptable for MVP)
- Frontend SSE uses `fetch()` + `ReadableStream` (not `EventSource`) because chat API needs POST
- `tool_end` for `handoff_to_human` must emit `type="handoff"` (not `type="tool_end"`)
