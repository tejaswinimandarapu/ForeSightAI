-- BigQuery DDL for predictive quality reporting.
-- Usage:
--   bq query --use_legacy_sql=false < sql/create_model_metrics_tables.sql

CREATE SCHEMA IF NOT EXISTS `ai_failure_ops`
OPTIONS(location = "US");

--------------------------------------------------------------------------------
-- Table: model_evaluations
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.model_evaluations` (
  prediction_id STRING NOT NULL,
  file_id STRING,
  predicted_probability FLOAT64 NOT NULL,
  predicted_horizon_hours INT64 NOT NULL,
  actual_failure BOOL NOT NULL,
  actual_time_to_failure_hours FLOAT64,
  failure_category STRING,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(created_at);

--------------------------------------------------------------------------------
-- Table: model_metric_rollups
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.model_metric_rollups` (
  window_start TIMESTAMP NOT NULL,
  window_end TIMESTAMP NOT NULL,
  precision FLOAT64,
  recall FLOAT64,
  f1_score FLOAT64,
  pr_auc FLOAT64,
  calibration_error FLOAT64,
  lead_time_mae FLOAT64,
  generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(generated_at);

--------------------------------------------------------------------------------
-- Table: root_cause_disagreements
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.root_cause_disagreements` (
  run_id STRING NOT NULL,
  file_id STRING,
  heuristic_subsystem STRING,
  llm_subsystem STRING,
  severity STRING,
  probability FLOAT64,
  recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(recorded_at);

--------------------------------------------------------------------------------
-- Table: prediction_comms
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.prediction_comms` (
  comm_id STRING NOT NULL,
  file_id STRING,
  severity STRING,
  channel STRING,
  recipient_group STRING,
  sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  metadata JSON
)
PARTITION BY DATE(sent_at);


