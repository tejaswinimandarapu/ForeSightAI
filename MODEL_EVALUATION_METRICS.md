## Predictive Model Evaluation Metrics

This document defines how ForeSight evaluates the quality of its predictive analytics so that we can make objective go/no-go decisions before shipping new logic or tuning parameters.

### 1. Core Metrics
- **Precision (Alert Quality):** fraction of predicted failures that actually occur within the predicted horizon. Target ≥0.75 for production.
- **Recall (Coverage):** fraction of real failures that were predicted in advance. Target ≥0.70 to keep false negatives low.
- **F1 Score:** harmonic mean of precision/recall to balance quality vs. coverage when tuning sensitivity.
- **PR-AUC:** area under the precision–recall curve across different probability thresholds; preferred over ROC when failures are rare.
- **Lead-Time Accuracy:** difference between predicted horizon and actual failure time. We track MAE (mean absolute error) in hours and require ≤6h on average.
- **Calibration Error:** compare predicted probability buckets (0-20%, 20-40%, etc.) against actual outcome frequency to ensure scores are trustworthy.

### 2. Data Collection
1. Every prediction response already includes `risk_score`, `time_to_failure`, and `confidence`.
2. Run `sql/create_model_metrics_tables.sql` to provision the required tables.
3. Store historical ground truth outcomes in BigQuery table `model_evaluations` (dataset `ai_failure_ops` by default). Each row contains:
   - `prediction_id`
   - `file_id`
   - `predicted_probability`
   - `predicted_horizon_hours`
   - `actual_failure` (boolean)
   - `actual_time_to_failure_hours`
   - `failure_category`
3. A scheduled Cloud Function at the end of each day matches predictions to outcomes and inserts rows.

### 3. Evaluation Workflow
1. **Data pull:** run `bq query --use_legacy_sql=false <sql/evaluation_metrics.sql>` to aggregate the last 30 days.
2. **Metric computation:** use the notebook `notebooks/model_metrics.ipynb` to compute precision, recall, F1, PR-AUC, calibration plots, and lead-time MAE, then append to `model_metric_rollups`.
3. **Acceptance gates:**
   - If precision or recall drops by >10% week over week → open an incident.
   - If calibration error exceeds 0.1 → retrain or retune anomaly thresholds.
   - If lead-time MAE >8h → flag playbook owners for manual review.

### 4. Reporting
- Weekly snapshot written to BigQuery table `model_metric_rollups`.
- Grafana dashboard “AI Failure Copilot – Prediction Quality” displays trends for stakeholders.
- Include a summary slide in the Friday ops review referencing latest metrics and open action items.

### 5. Ownership
- **Signal Integrity:** Data Engineering validates the evaluation dataset ingestion.
- **Metric Computation:** Applied AI team maintains notebooks and SQL.
- **Decision Making:** SRE + Product jointly decide when to ship/rollback based on these gates.


