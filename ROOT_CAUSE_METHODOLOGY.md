## Root Cause Analysis Methodology

ForeSight blends deterministic telemetry heuristics with Gemini-assisted reasoning to explain incidents quickly and consistently.

### 1. Signal Sources
1. **Structured Telemetry:** Parsed from CSV/JSON/log uploads into `ParsedRecord` objects (see `ai-failure-copilot/src/lib/types.ts`).
2. **Anomaly Insights:** `detectAnomalies()` computes z-scores and delta percentages to highlight the most recent outliers.
3. **Contextual Metadata:** Optional fields such as subsystem, severity, sensor/site IDs, and user-provided context payload.

### 2. Heuristic Pipeline (frontend analyzers)
1. Group records per metric and compute rolling statistics.
2. Rank anomalies by absolute z-score and severity, keeping top signals for RCA.
3. Weighted vote on subsystems: critical events count triple, warnings count once.
4. Compose a preliminary hypothesis:
   - `subsystem` with highest weighted vote.
   - `contributingSignals`: top three anomaly summaries.
   - `blastRadius`: “multi-service” if >1 high-severity anomalies exist.
5. Confidence is proportional to anomaly volume (clamped 35–92%).

### 3. LLM Augmentation (backend)
When the backend `/api/analyze` route runs, Gemini receives:
- Concatenated chunks of the uploaded logs.
- The heuristic findings (optional context payload).
- A dedicated prompt for root cause analysis requesting causal chains, contributing factors, and system dependencies.

Gemini’s narrative is returned under `analyses.root_cause_analysis`, which the UI surfaces alongside heuristic results. This dual-path provides both deterministic transparency and richer reasoning.

### 4. Validation and Feedback
1. **Consistency Checks:** If Gemini’s identified subsystem differs from heuristics, flag the analysis with `confidence="low"` and surface both hypotheses.
2. **BigQuery Telemetry:** Store mismatches in `root_cause_disagreements` table with severity, subsystem pair, and timestamps.
3. **Human Feedback Loop:** During incident reviews, SREs select the correct subsystem; we log that selection to improve subsystem weighting and future Gemini prompts.

### 5. Extensibility
- Swap heuristic logic for a learned classifier by plugging into `synthesizeAnalysis()` returning the same `RootCause` object.
- Add domain-specific taxonomies by enriching `subsystemCounts` with prior weights based on asset criticality.
- Incorporate graph relationships (service dependencies) to improve blast radius estimation.


