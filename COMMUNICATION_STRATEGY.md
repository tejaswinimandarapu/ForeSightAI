## Failure Prediction Communication Strategy

This guide defines who is notified, how quickly, and via which channels when ForeSight predicts an upcoming failure. The goal is to keep stakeholders aligned while avoiding alert fatigue.

### 1. Severity Mapping
| Prediction Severity | Probability Range | Definition |
| --- | --- | --- |
| **Informational** | <40% | Low-confidence signal, advisory only. |
| **Warning** | 40–70% | Medium risk; action required within horizon. |
| **Critical** | >70% | Imminent or high-confidence failure; immediate response. |

The severity derives from `failurePrediction.probability` or backend `risk_score`.

### 2. Channels & Cadence
- **Slack**
  - Informational: `#ops-notifications`, async updates once per incident.
  - Warning: `#incident-bridge`, updates every 30 minutes until resolved.
  - Critical: dedicated Slack huddle + pinned checklist, updates every 15 minutes or significant change.
- **PagerDuty**
  - Auto-triggered for Critical predictions if on-call runbook indicates user-facing impact.
  - Warning-level alerts become PagerDuty incidents only if subsystem is customer-facing or redundancy is low.
- **Email / Status Page**
  - Product & customer success receive templated email when prediction severity ≥Warning and blast radius includes customer-facing components.
  - Public status page updated when Critical predictions cross 80% probability with <6h horizon.

### 3. Roles & Responsibilities
- **Incident Commander (IC):** Owns communication cadence, records updates in incident timeline, ensures stakeholders acknowledged.
- **SRE On-Call:** Executes mitigation playbook steps, feeds telemetry deltas back to IC.
- **Comms Liaison:** Crafts customer-facing wording, coordinates with marketing/legal for Critical events.
- **Product Owner:** Confirms user impact and prioritizes feature rollbacks if needed.

### 4. Playbook Integration
`buildPlaybook()` automatically embeds guardrails such as:
- “Keep stakeholders informed in Slack #ops-updates every 30 minutes.”
- “Escalate to duty manager if service remains degraded for >20 minutes.”
- “Initiate disaster recovery bridge and invite product + security owners.”

These steps are severity-aware; Critical responses include DR bridge and failover validation, while Warning responses focus on stakeholder updates and mitigation tracking.

### 5. Messaging Templates
1. **Slack Warning Template**
   ```
   :warning: ForeSight predicts {probability}% failure risk for {subsystem} within {horizon}h.
   Key signals: {top_signals}
   Action: Run playbook {playbook_title} step 1-3. Next update at {time}.
   ```
2. **Slack Critical Template**
   ```
   :rotating_light: Critical failure risk detected!
   Probability {probability}%, ETA {horizon}h, blast radius {blast_radius}.
   IC: {name}. Bridge Link: {zoom/huddle}.
   Immediate tasks: {step_list}
   ```
3. **Customer Email Template**
   - Summary of risk, customer impact, mitigation steps, and expected next update time.

### 6. Tooling
- Automate Slack notifications via backend hook after `/api/predict` when severity ≥Warning.
- PagerDuty integration script listens to BigQuery `prediction` events and creates incidents on thresholds.
- Store communication events in BigQuery `prediction_comms` table for audit coverage.


