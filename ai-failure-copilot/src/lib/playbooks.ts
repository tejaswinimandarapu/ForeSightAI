import type { AnomalyInsight, FailurePrediction, Playbook } from "./types";

const baseSteps = [
  {
    title: "Stabilize service",
    owner: "SRE on-call",
    detail: "Engage circuit breakers, scale safe capacity, and capture golden signals.",
  },
  {
    title: "Triangulate telemetry",
    owner: "Observability",
    detail: "Correlate traces, metrics, and logs for impacted subsystems and confirm blast radius.",
  },
  {
    title: "Mitigate risk",
    owner: "Incident commander",
    detail: "Apply feature flags, reroute traffic, and engage rollback/runbook overrides if needed.",
  },
  {
    title: "Validate recovery",
    owner: "QA lead",
    detail: "Run automated health checks and synthetic probes to confirm SLO conformance.",
  },
];

const guardrailsBySeverity: Record<string, string[]> = {
  low: [
    "Keep stakeholders informed in Slack #ops-updates every 30 minutes.",
    "Log mitigation steps in incident timeline for auditability.",
  ],
  medium: [
    "Escalate to duty manager if service remains degraded for >20 minutes.",
    "Freeze risky deployments in affected region until mitigation completes.",
  ],
  high: [
    "Initiate disaster recovery bridge and invite product + security owners.",
    "Trigger failover simulations if MTTR exceeds forecast by 50%.",
  ],
};

export function buildPlaybook(
  subsystem: string,
  prediction: FailurePrediction,
  anomalies: AnomalyInsight[],
): Playbook {
  const severity = prediction.probability > 70 ? "high" : prediction.probability > 40 ? "medium" : "low";
  const objectives = [
    `Contain blast radius within ${prediction.horizonHours}h horizon.`,
    `Restore ${subsystem} availability to green within SLA.`,
    `Capture forensic evidence from ${anomalies.length || 1} anomaly signals.`,
  ];

  const validationChecks = [
    "Golden signals back within ±5% of baseline.",
    "Alert volume trending down for 3 consecutive intervals.",
    "Customer-impacting errors <1% for 30 minutes.",
  ];

  return {
    title: `${subsystem} Incident Response`,
    severity,
    objectives,
    steps: baseSteps.map((step, index) => ({
      title: `${step.title} (${index + 1})`,
      detail: `${step.detail} Focus on ${subsystem} metrics: ${
        anomalies[index]?.metric ?? "latest signal"
      }.`,
      owner: step.owner,
    })),
    validationChecks,
    guardrails: guardrailsBySeverity[severity],
  };
}


