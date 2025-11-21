## Cross-Industry Dataset Validation Plan

The cross-industry dataset powers benchmarking, model tuning, and demo scenarios. It combines telemetry from manufacturing, fintech, SaaS, and energy domains. This plan guarantees that every batch we ingest meets minimum quality bars.

### 1. Schema Expectations
Every record must include:
- `timestamp` (ISO 8601)
- `source_system` (enum: `manufacturing`, `payments`, `saas`, `grid`)
- `subsystem`
- `metric`
- `value` (float)
- `severity` (info/warning/critical)
- `failure_event_id` (nullable; populated when a downstream failure actually occurred)
- Optional: `site_id`, `sensor_id`, `region`, `tags[]`

### 2. Validation Stages
| Stage | Description | Tooling |
| --- | --- | --- |
| **Ingestion Checks** | Validate file names, checksum, and schema headers on upload. | Cloud Storage trigger + Cloud Functions |
| **Schema Conformance** | Use `pydantic` models inside `backend/services/parser.py` (upcoming) to coerce types and reject missing required fields. | Python validation layer |
| **Statistical Profiling** | For each batch compute min/mean/max/std per metric, count of missing values, and severity distribution. | BigQuery stored procedure `sp_profile_dataset` |
| **Label Integrity** | Ensure every `failure_event_id` references a row in `dataset_failures` table with start/end timestamps to avoid orphan labels. | BigQuery foreign key emulation |
| **Cross-Domain Balance** | Verify no single domain exceeds 45% of total samples in a training window; alert if imbalance occurs. | Scheduled SQL job |
| **Reporting** | Surface pass/fail counts plus sample errors for the last week. | `sql/dataset_validation_report.sql` |

### 3. Acceptance Criteria
- <1% rows dropped due to schema errors.
- No null `timestamp`, `metric`, or `value` fields.
- Severity distribution must contain at least 5% `critical` rows per domain to keep recall meaningful.
- Latency between source ingestion and validation completion <15 minutes.

### 4. Audit Trail
- Validation results stored in BigQuery table `dataset_validation_runs`.
- Each run logs: `run_id`, `batch_id`, counts of passed/failed checks, sample errors, operator, and timestamp.
- Cloud Logging sink retains validation logs for 30 days; critical failures trigger PagerDuty alert “Dataset Validation Failed”.
- Run `sql/create_dataset_validation_tables.sql` once to provision `dataset_batches`, `dataset_validation_runs`, `dataset_failures`, and `dataset_validation_logs`.

### 5. Manual Spot Checks
Once per sprint the Data QA analyst:
1. Downloads a random 1% sample via `sql/dataset_validation_report.sql` + `bq extract`.
2. Opens `notebooks/dataset_spotcheck.ipynb` to inspect severity and domain balance.
3. Confirms metrics align with source SLAs and that labels match actual incidents documented by domain SMEs, logging findings with `log_issue()` helper if needed.

### 6. Next Steps
- Automate schema validation by reusing `ai-failure-copilot/src/lib/parsers.ts` logic inside backend ingestion service.
- Add unit tests under `backend/tests/` to simulate corrupted files.
- Maintain a playbook entry describing how to handle validation failures and data backfills.


