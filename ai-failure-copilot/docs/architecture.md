# ForeSight

## High-Level Architecture

1. **Client (Next.js App Router UI)**
   - React server components for fast initial load.
   - Client components for interactive widgets (file upload, chat, dashboards).
   - TailwindCSS design system + utility `cn()` helpers.
2. **Edge-friendly API Routes**
   - `/api/analyze` handles file ingestion, parsing, anomaly detection, and playbook generation.
   - `/api/rag-query` powers retrieval-augmented incident Q&A.
   - Implemented with Next.js Route Handlers using TypeScript-only dependencies (no system Python).
3. **In-Memory Intelligence Layer**
   - Deterministic heuristics + lightweight statistical models (z-score anomaly detection, trending deltas).
   - Keyword taxonomies for root-cause hypotheses.
   - Synthetic playbook generator with severity-aware runbooks.
   - Lightweight text embeddings (hashed bag-of-words) for RAG similarity scoring.
4. **Visualization & State**
   - Client stores recent analyses in Zustand-like reducer (React `useReducer`) to drive dashboards.
   - Recharts-based widgets for anomaly trend, subsystem risk radar, MTTR gauges.
   - Persistent browser storage (localStorage) keeps latest analysis snapshot.

## Data Flow

1. **Upload**
   - User uploads CSV/JSON/log text via drag-and-drop or file picker.
   - Client converts to `FormData` and POSTs to `/api/analyze`.
2. **Processing**
   - Route normalizes data into structured `ParsedRecord[]`.
   - Statistical analyzers compute anomalies, failure probability, subsystem health, KPIs.
   - Response returns `AnalysisPackage` containing summaries, tactics, dashboards, structured insights.
3. **Storage + Visualization**
   - Client merges response into local `analysisHistory`.
   - Dashboard cards + charts render from derived selectors.
4. **RAG Q&A**
   - User question + current analysis artifacts POST to `/api/rag-query`.
   - Server builds synthetic vector store from provided documents, retrieves top passages, and crafts grounded answer template.

## Key Modules

| Module | Purpose |
| --- | --- |
| `lib/parsers.ts` | Detects CSV/JSON/log formats, normalizes into metric records. |
| `lib/analyzers.ts` | Contains anomaly detection, trend scoring, failure prediction. |
| `lib/playbooks.ts` | Generates adaptive incident response runbooks. |
| `lib/rag.ts` | Hash-based embeddings and deterministic answer composer. |
| `app/api/analyze/route.ts` | HTTP endpoint orchestrating ingestion + AI pipeline. |
| `app/api/rag-query/route.ts` | RAG question answering endpoint. |
| `components/ui/*` | Reusable layout, inputs, cards, charts. |

## Non-Functional Considerations

- **Security:** Input size capped, mime validation, streaming parsing, sanitized text.
- **Reliability:** Graceful fallbacks when parsing fails; deterministic outputs for reproducibility.
- **Performance:** Heavy work runs server-side; client uses suspense-friendly data fetching patterns.
- **Extensibility:** Modular libs allow swapping heuristics with real ML/LLM services later (Azure OpenAI, Snowflake Cortex, etc.).

## Future Enhancements

- Persist analyses & documents in durable DB (Postgres + Prisma).
- Plug-in hardware telemetry connectors (MQTT, OPC-UA).
- Replace heuristic AI with managed LLM + vector DB (Pinecone, pgvector).
- Add alerting integrations (PagerDuty, ServiceNow) plus RBAC & audit logging.


