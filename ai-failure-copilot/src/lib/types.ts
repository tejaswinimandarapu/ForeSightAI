export type DataFormat = "csv" | "json" | "log" | "unknown";

export type ParsedRecord = {
  timestamp: string;
  metric: string;
  value: number;
  subsystem?: string;
  severity?: "info" | "warning" | "critical";
  message?: string;
  sensorId?: string;
  tags?: string[];
};

export type AnomalyInsight = {
  id: string;
  metric: string;
  timestamp: string;
  severity: "low" | "medium" | "high";
  zScore: number;
  deltaPercent: number;
  evidence: string;
};

export type FailurePrediction = {
  probability: number;
  horizonHours: number;
  rationale: string;
  confidence: "low" | "medium" | "high";
};

export type RootCause = {
  subsystem: string;
  confidence: number;
  summary: string;
  contributingSignals: string[];
  blastRadius: string;
};

export type Playbook = {
  title: string;
  severity: "low" | "medium" | "high";
  objectives: string[];
  steps: { title: string; detail: string; owner: string }[];
  validationChecks: string[];
  guardrails: string[];
};

export type DashboardPayload = {
  anomalyTrend: { label: string; value: number }[];
  subsystemHealth: { subsystem: string; score: number }[];
  kpis: { label: string; value: string; delta?: string }[];
  mttrGauge: number;
};

export type AnalysisPackage = {
  requestId: string;
  receivedAt: string;
  format: DataFormat;
  totalRecords: number;
  summary: string;
  insights: string[];
  anomalies: AnomalyInsight[];
  failurePrediction: FailurePrediction;
  rootCause: RootCause;
  playbook: Playbook;
  dashboard: DashboardPayload;
  documents: { title: string; content: string }[];
};

export type RagDocument = {
  id: string;
  title: string;
  content: string;
};

export type RagAnswer = {
  answer: string;
  supportingDocs: RagDocument[];
  confidence: "low" | "medium" | "high";
};


