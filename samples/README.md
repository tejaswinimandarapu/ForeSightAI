## Sample Real-Time Detection Data

Use these files to demo the ingestion → analysis → playbook workflow without exposing customer data. Each file mimics a real telemetry capture and maps to one of the supported formats.

### Files
| File | Format | Scenario | Notes |
| --- | --- | --- | --- |
| `edge_factory_incident.csv` | CSV | Industrial IoT sensors detecting thermal drift and vibration spikes on an edge manufacturing cell. | Contains subsystem identifiers (`press_line`, `cooling_loop`) plus severity labels. |
| `app_gateway.log` | Log text | SaaS API gateway experiencing latency and error bursts leading to failover risk. | Structured log lines compatible with `parseLog()`. |
| `multidomain_dataset.json` | JSON | Cross-industry batch combining manufacturing + fintech metrics, including failure labels. | Demonstrates `ParsedRecord` fields per `DATASET_VALIDATION_PLAN.md`. |

### Usage
1. Start the backend (`uvicorn main:app --reload --port 8080`).
2. Upload a file via the frontend or `curl`:
   ```powershell
   curl -X POST http://localhost:8080/api/upload -F "file=@samples/edge_factory_incident.csv"
   ```
3. Run `/api/analyze`, `/api/predict`, and `/api/chat` flows using the returned `file_id`.

### License & Provenance
- All values are synthetic but shaped to resemble real telemetry distributions.
- Safe to share in demos and GitHub; no customer data.

### Extending
- Append additional scenarios (energy grid, autonomous vehicles) following the same column/field conventions.
- Update this README with contributors and validation status when new datasets are added.


