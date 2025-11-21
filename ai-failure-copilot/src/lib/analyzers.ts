import { clamp, hashString, zScore } from "./utils";
import type {
  AnalysisPackage,
  AnomalyInsight,
  DashboardPayload,
  DataFormat,
  FailurePrediction,
  ParsedRecord,
  Playbook,
  RootCause,
} from "./types";
import { buildPlaybook } from "./playbooks";

type MetricStats = {
  metric: string;
  values: number[];
  timestamps: string[];
  subsystems: (string | undefined)[];
};

function aggregateMetrics(records: ParsedRecord[]): MetricStats[] {
  const map = new Map<string, MetricStats>();
  for (const record of records) {
    const entry = map.get(record.metric) ?? {
      metric: record.metric,
      values: [],
      timestamps: [],
      subsystems: [],
    };
    entry.values.push(record.value);
    entry.timestamps.push(record.timestamp);
    entry.subsystems.push(record.subsystem);
    map.set(record.metric, entry);
  }
  return [...map.values()];
}

function detectAnomalies(records: ParsedRecord[]): AnomalyInsight[] {
  const stats = aggregateMetrics(records);
  const insights: AnomalyInsight[] = [];

  for (const metric of stats) {
    if (metric.values.length < 3) continue;
    const mean = metric.values.reduce((sum, value) => sum + value, 0) / metric.values.length;
    const variance =
      metric.values.reduce((sum, value) => sum + Math.pow(value - mean, 2), 0) / metric.values.length;
    const stdDev = Math.sqrt(variance);
    const lastIndex = metric.values.length - 1;
    const lastValue = metric.values[lastIndex];
    const score = zScore(lastValue, mean, stdDev);
    const deltaPercent = ((lastValue - metric.values[Math.max(0, lastIndex - 1)]) / mean) * 100;

    if (Math.abs(score) >= 2 || Math.abs(deltaPercent) > 25) {
      insights.push({
        id: `${metric.metric}-${metric.timestamps[lastIndex]}`,
        metric: metric.metric,
        timestamp: metric.timestamps[lastIndex],
        severity: Math.abs(score) > 3.5 ? "high" : Math.abs(score) > 2.5 ? "medium" : "low",
        zScore: Number(score.toFixed(2)),
        deltaPercent: Number(deltaPercent.toFixed(1)),
        evidence: `Latest reading ${lastValue.toFixed(
          2,
        )} vs mean ${mean.toFixed(2)} (σ=${stdDev.toFixed(2)})`,
      });
    }
  }

  return insights.sort((a, b) => Math.abs(b.zScore) - Math.abs(a.zScore));
}

function predictFailure(anomalies: AnomalyInsight[], records: ParsedRecord[]): FailurePrediction {
  if (!records.length) {
    return {
      probability: 5,
      horizonHours: 72,
      confidence: "low",
      rationale: "No data provided; defaulting to low risk.",
    };
  }
  const severityWeight = anomalies.reduce((sum, anomaly) => {
    const weight = anomaly.severity === "high" ? 1 : anomaly.severity === "medium" ? 0.6 : 0.3;
    return sum + weight * Math.abs(anomaly.zScore);
  }, 0);
  const rawProbability = clamp(severityWeight * 12 + anomalies.length * 3, 5, 97);
  const horizon = clamp(96 - rawProbability, 6, 96);
  return {
    probability: Number(rawProbability.toFixed(1)),
    horizonHours: Math.round(horizon),
    confidence: rawProbability > 70 ? "high" : rawProbability > 35 ? "medium" : "low",
    rationale: `Derived from ${anomalies.length} anomaly signals across ${
      new Set(anomalies.map((a) => a.metric)).size || 1
    } metrics.`,
  };
}

function inferRootCause(records: ParsedRecord[], anomalies: AnomalyInsight[]): RootCause {
  const subsystemCounts = new Map<string, number>();
  for (const record of records) {
    if (!record.subsystem) continue;
    const existing = subsystemCounts.get(record.subsystem) ?? 0;
    subsystemCounts.set(record.subsystem, existing + (record.severity === "critical" ? 3 : 1));
  }
  const candidate =
    [...subsystemCounts.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] ?? anomalies[0]?.metric ?? "Core";

  const contributingSignals = anomalies.slice(0, 3).map((anomaly) => {
    return `${anomaly.metric} (${anomaly.severity} / Δ${anomaly.deltaPercent}%)`;
  });

  return {
    subsystem: candidate,
    confidence: Number(clamp(anomalies.length * 7, 35, 92).toFixed(1)),
    summary: `Subsystem ${candidate} shows correlated anomalies aligned with recent telemetry.`,
    contributingSignals: contributingSignals.length ? contributingSignals : ["Insufficient telemetry"],
    blastRadius:
      anomalies.filter((a) => a.severity === "high").length > 1
        ? "Potential multi-service impact"
        : "Localized to single service",
  };
}

function buildDashboard(records: ParsedRecord[], anomalies: AnomalyInsight[]): DashboardPayload {
  const groupedByHour = new Map<string, number>();
  for (const record of records) {
    const hour = record.timestamp.slice(0, 13) + ":00";
    groupedByHour.set(hour, (groupedByHour.get(hour) ?? 0) + 1);
  }

  const anomalyTrend = [...groupedByHour.entries()]
    .sort()
    .map(([label, value]) => ({ label, value }));

  const subsystemHealth = [...new Set(records.map((r) => r.subsystem ?? "unknown"))].map((subsystem) => {
    const relevant = records.filter((r) => (r.subsystem ?? "unknown") === subsystem);
    const criticalCount = relevant.filter((r) => r.severity === "critical").length;
    const anomalyPenalty = anomalies.filter((a) =>
      relevant.some((r) => r.metric === a.metric && r.timestamp === a.timestamp),
    ).length;
    const score = clamp(100 - criticalCount * 12 - anomalyPenalty * 8, 20, 100);
    return { subsystem, score };
  });

  const mttrGauge = clamp(4 + anomalies.length * 2, 2, 36);

  return {
    anomalyTrend,
    subsystemHealth,
    mttrGauge,
    kpis: [
      { label: "Signals Processed", value: records.length.toLocaleString() },
      { label: "Critical Alerts", value: String(records.filter((r) => r.severity === "critical").length) },
      { label: "Anomaly Density", value: `${anomalies.length}/${records.length || 1}` },
    ],
  };
}

export function synthesizeAnalysis(format: DataFormat, records: ParsedRecord[]): AnalysisPackage {
  const anomalies = detectAnomalies(records);
  const failurePrediction = predictFailure(anomalies, records);
  const rootCause = inferRootCause(records, anomalies);
  const playbook: Playbook = buildPlaybook(rootCause.subsystem, failurePrediction, anomalies);
  const dashboard = buildDashboard(records, anomalies);

  const summary = anomalies.length
    ? `Detected ${anomalies.length} anomaly ${anomalies.length === 1 ? "signal" : "signals"} with ${
        failurePrediction.probability
      }% likelihood of failure within ${failurePrediction.horizonHours}h.`
    : "No statistically significant anomalies detected—system operating within expected thresholds.";

  const insights: string[] = [
    summary,
    `Root-cause hypothesis: ${rootCause.subsystem} (${rootCause.confidence}% confidence).`,
    `Recommended playbook severity ${playbook.severity.toUpperCase()} with ${playbook.steps.length} steps.`,
  ];

  return {
    requestId: `req_${hashString(JSON.stringify(records)).toString(36)}`,
    receivedAt: new Date().toISOString(),
    format,
    totalRecords: records.length,
    summary,
    insights,
    anomalies,
    failurePrediction,
    rootCause,
    playbook,
    dashboard,
    documents: [
      {
        title: "Executive Summary",
        content: `${summary} Root cause indicators point to ${rootCause.subsystem}.`,
      },
      {
        title: "Playbook",
        content: playbook.steps.map((step, index) => `${index + 1}. ${step.title}: ${step.detail}`).join("\n"),
      },
      {
        title: "Telemetry Insights",
        content: anomalies.map((a) => `${a.metric} at ${a.timestamp}: ${a.evidence}`).join("\n"),
      },
    ],
  };
}


