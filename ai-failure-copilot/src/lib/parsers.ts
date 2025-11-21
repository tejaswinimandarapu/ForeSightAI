import Papa from "papaparse";
import { parseISO, isValid } from "date-fns";
import { type DataFormat, type ParsedRecord } from "./types";

function ensureTimestamp(value: string | undefined) {
  if (!value) return new Date().toISOString();
  const parsed = parseISO(value);
  if (isValid(parsed)) return parsed.toISOString();
  const fallback = new Date(value);
  return isNaN(fallback.getTime()) ? new Date().toISOString() : fallback.toISOString();
}

function normalizeSeverity(value?: string): "info" | "warning" | "critical" | undefined {
  if (!value) return undefined;
  const normalized = value.toLowerCase();
  if (normalized.includes("crit") || normalized.includes("severe")) return "critical";
  if (normalized.includes("warn") || normalized.includes("major")) return "warning";
  if (normalized.includes("info") || normalized.includes("minor")) return "info";
  return undefined;
}

function coerceNumber(value: unknown): number | undefined {
  if (typeof value === "number") return value;
  if (typeof value === "string") {
    const numeric = Number(value.replace(/[^\d.-]/g, ""));
    return Number.isFinite(numeric) ? numeric : undefined;
  }
  return undefined;
}

function parseJson(content: string): ParsedRecord[] | null {
  try {
    const payload = JSON.parse(content);
    const array = Array.isArray(payload) ? payload : payload.events ?? payload.records;
    if (!Array.isArray(array)) return null;
    return array
      .map((row) => {
        if (typeof row !== "object" || row === null) return null;
        const metric = String(row.metric ?? row.sensor ?? row.name ?? "signal");
        const value = coerceNumber(row.value ?? row.reading ?? row.metricValue);
        if (value === undefined) return null;
        return {
          timestamp: ensureTimestamp(row.timestamp ?? row.time ?? row.observed_at),
          metric,
          value,
          subsystem: row.subsystem ?? row.system ?? row.component,
          severity: normalizeSeverity(row.severity ?? row.level),
          message: row.message ?? row.description,
          sensorId: row.sensorId ?? row.sensor_id,
          tags: Array.isArray(row.tags) ? row.tags.map(String) : undefined,
        } satisfies ParsedRecord;
      })
      .filter(Boolean) as ParsedRecord[];
  } catch {
    return null;
  }
}

function parseCsv(content: string): ParsedRecord[] | null {
  const { data } = Papa.parse<Record<string, string>>(content, { header: true, skipEmptyLines: true });
  if (!data.length) return null;
  const parsed = data
    .map((row) => {
      const value = coerceNumber(row.value ?? row.metric_value ?? row.reading);
      if (value === undefined) return null;
      const metric = row.metric ?? row.signal ?? row.name ?? "signal";
      return {
        timestamp: ensureTimestamp(row.timestamp ?? row.time ?? row.ts),
        metric,
        value,
        subsystem: row.subsystem ?? row.system ?? row.component,
        severity: normalizeSeverity(row.severity ?? row.level),
        message: row.message,
        sensorId: row.sensorId ?? row.sensor_id,
        tags: row.tags ? row.tags.split(/[;,]/).map((token) => token.trim()).filter(Boolean) : undefined,
      } satisfies ParsedRecord;
    })
    .filter(Boolean) as ParsedRecord[];
  return parsed.length ? parsed : null;
}

function parseLog(content: string): ParsedRecord[] | null {
  const lines = content.split(/\r?\n/).filter(Boolean);
  if (!lines.length) return null;
  const results: ParsedRecord[] = [];
  for (const line of lines) {
    const match = line.match(/\[(?<timestamp>.+?)\]\s+(?<level>\w+)\s+(?<subsystem>\w+)\s+-\s+(?<message>.+)/);
    const metricMatch = line.match(/(\w+)=(-?\d+(\.\d+)?)/);
    if (!match || !metricMatch) continue;
    const value = Number(metricMatch[2]);
    if (!Number.isFinite(value)) continue;
    results.push({
      timestamp: ensureTimestamp(match.groups?.timestamp),
      metric: metricMatch[1],
      value,
      subsystem: match.groups?.subsystem,
      severity: normalizeSeverity(match.groups?.level),
      message: match.groups?.message,
    });
  }
  return results.length ? results : null;
}

export function detectFormat(content: string): DataFormat {
  try {
    JSON.parse(content);
    return "json";
  } catch {
    /* ignore */
  }
  if (content.includes(",") && content.split(/\r?\n/)[0].includes(",")) return "csv";
  if (content.includes("[") && content.includes("]")) return "log";
  return "unknown";
}

export function parseContent(content: string): { format: DataFormat; records: ParsedRecord[] } {
  const parsers: Array<[DataFormat, (input: string) => ParsedRecord[] | null]> = [
    ["json", parseJson],
    ["csv", parseCsv],
    ["log", parseLog],
  ];

  for (const [format, parser] of parsers) {
    const parsed = parser(content);
    if (parsed && parsed.length) {
      return { format, records: parsed };
    }
  }

  // fallback: treat as whitespace separated "metric value"
  const fallback = content
    .split(/\r?\n/)
    .map((line) => line.trim().split(/\s+/))
    .filter((parts) => parts.length >= 2)
    .map((parts) => {
      const value = Number(parts.at(-1));
      if (!Number.isFinite(value)) return null;
      return {
        timestamp: ensureTimestamp(parts[0].includes("T") ? parts[0] : undefined),
        metric: parts[0].includes("T") ? parts[1] : parts[0],
        value,
      } satisfies ParsedRecord;
    })
    .filter(Boolean) as ParsedRecord[];

  return { format: "unknown", records: fallback };
}


