-- BigQuery DDL for dataset validation telemetry.
-- Usage:
--   bq query --use_legacy_sql=false < sql/create_dataset_validation_tables.sql

CREATE SCHEMA IF NOT EXISTS `ai_failure_ops`
OPTIONS(location = "US");

--------------------------------------------------------------------------------
-- Table: dataset_batches
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.dataset_batches` (
  batch_id STRING NOT NULL,
  source_system STRING NOT NULL,
  file_uri STRING NOT NULL,
  row_count INT64,
  checksum STRING,
  ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(ingested_at);

--------------------------------------------------------------------------------
-- Table: dataset_validation_runs
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.dataset_validation_runs` (
  run_id STRING NOT NULL,
  batch_id STRING NOT NULL,
  validator STRING,
  passed BOOL NOT NULL,
  failed_checks ARRAY<STRING>,
  dropped_rows INT64,
  critical_severity_pct FLOAT64,
  imbalance_flag BOOL,
  completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(completed_at);

--------------------------------------------------------------------------------
-- Table: dataset_failures
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.dataset_failures` (
  failure_event_id STRING NOT NULL,
  subsystem STRING NOT NULL,
  source_system STRING NOT NULL,
  start_timestamp TIMESTAMP NOT NULL,
  end_timestamp TIMESTAMP,
  description STRING,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(created_at);

--------------------------------------------------------------------------------
-- Table: dataset_validation_logs
--------------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ai_failure_ops.dataset_validation_logs` (
  log_id STRING NOT NULL,
  run_id STRING NOT NULL,
  level STRING,
  message STRING,
  sample_record JSON,
  recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
PARTITION BY DATE(recorded_at);


