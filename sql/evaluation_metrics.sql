-- Computes precision, recall, F1, PR-AUC proxy, calibration error, and lead-time MAE.
-- Usage:
--   bq query --use_legacy_sql=false < sql/evaluation_metrics.sql

DECLARE window_hours INT64 DEFAULT 720; -- last 30 days

WITH windowed AS (
  SELECT *
  FROM `ai_failure_ops.model_evaluations`
  WHERE created_at >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL window_hours HOUR)
),
bucketed AS (
  SELECT
    *,
    CAST(FLOOR(predicted_probability / 20) * 20 AS INT64) AS prob_bucket
  FROM windowed
),
stats AS (
  SELECT
    SUM(CASE WHEN actual_failure THEN 1 ELSE 0 END) AS positives,
    SUM(CASE WHEN NOT actual_failure THEN 1 ELSE 0 END) AS negatives
  FROM bucketed
),
precision_recall AS (
  SELECT
    predicted_probability,
    actual_failure
  FROM bucketed
),
calibration AS (
  SELECT
    prob_bucket,
    AVG(CAST(actual_failure AS INT64)) AS observed_rate,
    AVG(predicted_probability) AS avg_probability
  FROM bucketed
  GROUP BY prob_bucket
),
lead_time AS (
  SELECT
    AVG(ABS(predicted_horizon_hours - actual_time_to_failure_hours)) AS mae
  FROM bucketed
  WHERE actual_failure AND actual_time_to_failure_hours IS NOT NULL
)
SELECT
  CURRENT_TIMESTAMP() AS generated_at,
  (SELECT SAFE_DIVIDE(SUM(CASE WHEN actual_failure AND predicted_probability >= 50 THEN 1 ELSE 0 END),
                      SUM(CASE WHEN predicted_probability >= 50 THEN 1 ELSE 0 END))
  ) AS precision_at_50,
  (SELECT SAFE_DIVIDE(SUM(CASE WHEN actual_failure AND predicted_probability >= 50 THEN 1 ELSE 0 END),
                      SUM(CASE WHEN actual_failure THEN 1 ELSE 0 END))
  ) AS recall_at_50,
  (SELECT
      SAFE_DIVIDE(
        2 * precision_at_50 * recall_at_50,
        NULLIF(precision_at_50 + recall_at_50, 0)
      )
   ) AS f1_at_50,
  (SELECT AVG(ABS(observed_rate - avg_probability / 100.0)) FROM calibration) AS calibration_error,
  (SELECT mae FROM lead_time) AS lead_time_mae
;

