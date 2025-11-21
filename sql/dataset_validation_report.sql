-- Summarizes dataset validation outcomes for the past N hours.
-- Usage:
--   bq query --use_legacy_sql=false < sql/dataset_validation_report.sql

DECLARE window_hours INT64 DEFAULT 168; -- last 7 days

WITH recent_runs AS (
  SELECT *
  FROM `ai_failure_ops.dataset_validation_runs`
  WHERE completed_at >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL window_hours HOUR)
),
failure_examples AS (
  SELECT
    r.run_id,
    ARRAY_AGG(l.message ORDER BY l.recorded_at LIMIT 3) AS sample_messages
  FROM recent_runs r
  JOIN `ai_failure_ops.dataset_validation_logs` l
    ON r.run_id = l.run_id
  WHERE r.passed = FALSE
  GROUP BY r.run_id
)
SELECT
  COUNTIF(passed) AS runs_passed,
  COUNTIF(NOT passed) AS runs_failed,
  AVG(dropped_rows) AS avg_dropped_rows,
  AVG(critical_severity_pct) AS avg_critical_pct,
  COUNTIF(imbalance_flag) AS imbalance_alerts,
  ARRAY_AGG(STRUCT(r.run_id, r.batch_id, r.failed_checks, failure_examples.sample_messages)
            ORDER BY r.completed_at DESC LIMIT 10) AS recent_failures
FROM recent_runs r
LEFT JOIN failure_examples
  ON r.run_id = failure_examples.run_id;

