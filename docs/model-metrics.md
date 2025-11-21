## Model Evaluation Metrics

This document defines how we evaluate the **predictive components** of the AI Failure Copilot, including:
- The heuristic failure risk model in the frontend (`analyzers.ts`)
- The Gemini-based prediction pipeline in the backend (`predict` + `analyze` flows)

The goal is to make it clear **what “good” means** for predictions and how we can measure it over time.

---

### 1. Core Outcome Metrics

When we have labeled incident data (true failures / near‑misses), we evaluate the model using:

- **Accuracy**: Overall fraction of correctly classified windows (failure vs non‑failure).
- **Precision@Failure**: Of all windows flagged as “high risk”, how many actually led to failures.
- **Recall@Failure (Sensitivity)**: Of all failures that occurred, how many were preceded by a high‑risk prediction.
- **F1 Score**: Harmonic mean of precision and recall; useful when failures are rare.
- **ROC‑AUC**: Discrimination power of the risk score across thresholds.
- **Calibration Error (ECE)**: Whether predicted probabilities match observed frequencies (e.g., 70% risk ≈ 70% of those cases fail).

These metrics are computed offline on **hold‑out data** and/or rolling backtests.

---

### 2. Lead Time and Operational Metrics

For incident management, **when** we predict matters as much as **whether** we are correct:

- **Average Lead Time**: Mean time between a high‑risk signal and the actual failure.
- **P95 Lead Time**: “SLO” style metric; 95% of correctly predicted failures should have at least X minutes/hours of lead time.
- **False Positive Rate per Day**: Number of high‑risk predictions that did *not* lead to failures, normalized by time.
- **Alert Fatigue Index**: Qualitative measure based on on‑call feedback and number of non‑actionable alerts.

These metrics should be reviewed with SRE/operations teams.

---

### 3. BigQuery Logging for Evaluation

The backend already supports **optional BigQuery logging** via `BigQueryService`:

- Upload events (`write_upload_metric`)
- Analysis events (`write_analysis_metric`)
- Prediction events (`write_prediction_metric`)

We recommend:

- Enabling a dedicated **evaluation dataset/table** (e.g., `ai_eval.predictions`) alongside the existing analytics table.
- Storing, for each prediction:
  - `file_id`
  - `risk_score`
  - `time_to_failure` (predicted)
  - `confidence`
  - `event_time` (when prediction was made)
  - `label` (eventual outcome: `failure`, `near_miss`, `no_issue`) when available

Offline jobs or notebooks can then compute the metrics in sections 1 and 2 directly from BigQuery.

---

### 4. Evaluation Protocol

When evaluating a new version of the predictive logic:

1. **Freeze a dataset** covering multiple systems / industries.
2. **Split** into train / validation / test (or use time‑based splits for backtesting).
3. **Run predictions** using the exact inference pipeline (no peeking at labels).
4. **Log** predictions and labels into BigQuery or a separate store.
5. **Compute metrics** listed above.
6. **Compare** against previous version(s) and a simple baseline (e.g., constant risk, or rules‑only).

This protocol should be repeated when making significant changes to `analyzers.ts`, Gemini prompts, or prediction thresholds.


