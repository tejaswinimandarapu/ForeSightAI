"use client";

import { useCallback, useEffect, useMemo, useState, type ReactNode } from "react";
import {
  Activity,
  AlertTriangle,
  Bot,
  Brain,
  ChartSpline,
  FileDown,
  Loader2,
  ShieldCheck,
  Sparkles,
  Upload,
} from "lucide-react";
import {
  Line,
  LineChart,
  PolarAngleAxis,
  PolarGrid,
  PolarRadiusAxis,
  Radar,
  RadarChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { AnalysisPackage } from "@/lib/types";
import { cn } from "@/lib/utils";
import {
  uploadFile,
  analyzeLogs,
  createEmbeddings,
  chatWithLogs,
  predictFailure,
  adaptAnalysisResponse,
} from "@/lib/api-service";

type ChatTurn = { role: "user" | "assistant"; content: string };

const SAMPLE_TELEMETRY = `timestamp,metric,value,subsystem,severity,message
2025-11-20T12:00:00Z,cpu_load,41,orchestrator,info,baseline
2025-11-20T12:05:00Z,cpu_load,55,orchestrator,warning,surge from batch
2025-11-20T12:10:00Z,cpu_load,79,orchestrator,critical,throttling risk
2025-11-20T12:10:00Z,latency_ms,110,api-gateway,warning,routing drift
2025-11-20T12:15:00Z,latency_ms,188,api-gateway,critical,user impact
2025-11-20T12:15:00Z,error_rate,0.9,orders,warning,retries elevated
2025-11-20T12:20:00Z,error_rate,1.3,orders,critical,downstream failures
2025-11-20T12:20:00Z,iops,460,storage,info,normal
2025-11-20T12:25:00Z,iops,870,storage,warning,burst detected
2025-11-20T12:30:00Z,iops,990,storage,critical,queue saturation`;

const heroStats = [
  { label: "Realtime Signals", value: "250K+/min" },
  { label: "Incident MTTR", value: "↓ 41%" },
  { label: "Automation Coverage", value: "87%" },
];

export default function Home() {
  const [analysisHistory, setAnalysisHistory] = useState<AnalysisPackage[]>([]);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [question, setQuestion] = useState("");
  const [chat, setChat] = useState<ChatTurn[]>([]);
  const [ragLoading, setRagLoading] = useState(false);

  const activeAnalysis = analysisHistory[0] ?? null;

  useEffect(() => {
    const cached = typeof window !== "undefined" ? localStorage.getItem("aicopilot:last-analysis") : null;
    if (cached) {
      try {
        setAnalysisHistory(JSON.parse(cached));
      } catch (err) {
        console.warn("Failed to parse cached analysis", err);
      }
    }
  }, []);

  useEffect(() => {
    if (analysisHistory.length) {
      localStorage.setItem("aicopilot:last-analysis", JSON.stringify(analysisHistory));
    }
  }, [analysisHistory]);

  const uploadFiles = useCallback(async (files: FileList | null) => {
    if (!files?.length) return;
    setIsAnalyzing(true);
    setError(null);
    try {
      const results: AnalysisPackage[] = [];
      for (const file of Array.from(files)) {
        // Step 1: Upload file to backend
        const uploadResponse = await uploadFile(file);
        
        // Step 2: Analyze with Gemini
        const chunks = uploadResponse.chunks.map((c) => c.text);
        const analyzeResponse = await analyzeLogs(uploadResponse.file_id, chunks);
        
        // Step 3: Create embeddings (optional, can be done async)
        try {
          await createEmbeddings(
            uploadResponse.file_id,
            uploadResponse.chunks.map((c) => ({
              chunk_id: c.chunk_id,
              text: c.text,
            }))
          );
        } catch (embedErr) {
          console.warn("Embedding creation failed:", embedErr);
        }
        
        // Step 4: Get predictions
        let predictResponse;
        try {
          predictResponse = await predictFailure(uploadResponse.file_id, {
            analysis: analyzeResponse.analyses,
          });
        } catch (predictErr) {
          console.warn("Prediction failed:", predictErr);
        }
        
        // Step 5: Adapt response to frontend format
        const adaptedAnalysis = adaptAnalysisResponse(
          uploadResponse,
          analyzeResponse,
          predictResponse
        );
        
        results.push(adaptedAnalysis);
      }
      setAnalysisHistory((prev) => [...results, ...prev].slice(0, 5));
    } catch (err) {
      console.error(err);
      setError("Unable to analyze payload. Ensure the file is CSV, JSON, or log text.");
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  const runSample = useCallback(async () => {
    setIsAnalyzing(true);
    setError(null);
    try {
      // Create a File object from sample data
      const blob = new Blob([SAMPLE_TELEMETRY], { type: "text/plain" });
      const file = new File([blob], "sample-telemetry.csv", { type: "text/csv" });
      
      // Use the same upload flow
      const uploadResponse = await uploadFile(file);
      const chunks = uploadResponse.chunks.map((c) => c.text);
      const analyzeResponse = await analyzeLogs(uploadResponse.file_id, chunks);
      
      let predictResponse;
      try {
        predictResponse = await predictFailure(uploadResponse.file_id, {
          analysis: analyzeResponse.analyses,
        });
      } catch (predictErr) {
        console.warn("Prediction failed:", predictErr);
      }
      
      const adaptedAnalysis = adaptAnalysisResponse(
        uploadResponse,
        analyzeResponse,
        predictResponse
      );
      
      setAnalysisHistory((prev) => [adaptedAnalysis, ...prev].slice(0, 5));
    } catch (err) {
      console.error(err);
      setError("Sample analysis failed. Try uploading your own telemetry.");
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  const askCopilot = useCallback(
    async (input: string) => {
      if (!input.trim()) return;
      setChat((prev) => [...prev, { role: "user", content: input }]);
      setQuestion("");
      setRagLoading(true);
      try {
        const fileId = activeAnalysis?.requestId;
        const chatResponse = await chatWithLogs(input, fileId, true, "pinecone");
        setChat((prev) => [...prev, { role: "assistant", content: chatResponse.answer }]);
      } catch (err) {
        console.error(err);
        setChat((prev) => [
          ...prev,
          { role: "assistant", content: "I couldn't process that question. Try again shortly." },
        ]);
      } finally {
        setRagLoading(false);
      }
    },
    [activeAnalysis],
  );

  const dashboard = activeAnalysis?.dashboard;

  const heroDescription = useMemo(
    () =>
      activeAnalysis
        ? activeAnalysis.summary
        : "Upload production logs, sensor telemetry, or reliability reports. The copilot ingests, spots anomalies, forecasts failures, drafts a playbook, and answers incident questions instantly.",
    [activeAnalysis],
  );

  return (
    <div className="relative min-h-screen w-full overflow-hidden bg-gradient-to-b from-slate-950 via-slate-900 to-slate-950 text-white">
      <div className="absolute inset-0 grid-overlay opacity-50" />
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_20%_20%,rgba(56,189,248,0.12),transparent_40%),radial-gradient(circle_at_80%_0%,rgba(139,92,246,0.18),transparent_35%)]" />

      <main className="relative z-10 mx-auto flex max-w-7xl flex-col gap-8 px-6 pb-24 pt-16">
        <section className="glass-panel gradient-border relative overflow-hidden p-10">
          <div className="absolute inset-y-0 right-[-40%] w-2/3 bg-gradient-to-l from-sky-500/20 via-transparent to-transparent blur-3xl" />
          <div className="flex flex-col gap-8 lg:flex-row lg:items-center lg:justify-between">
            <div className="space-y-6">
              <p className="inline-flex items-center rounded-full border border-white/20 px-4 py-1 text-xs uppercase tracking-[0.3em] text-sky-200">
                ForeSight
              </p>
              <h1 className="text-4xl font-semibold leading-tight text-white md:text-5xl">
                ForeSight
              </h1>
              <p className="text-lg text-slate-200">{heroDescription}</p>
              <div className="flex flex-wrap gap-4">
                <button
                  disabled={isAnalyzing}
                  onClick={runSample}
                  className="inline-flex items-center gap-2 rounded-2xl bg-sky-500/90 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-sky-500/40 transition hover:bg-sky-400 disabled:cursor-not-allowed disabled:opacity-70"
                >
                  {isAnalyzing ? <Loader2 className="h-4 w-4 animate-spin" /> : <Sparkles className="h-4 w-4" />}
                  Run Sample Analysis
                </button>
                <a
                  href="#ingest"
                  className="inline-flex items-center gap-2 rounded-2xl border border-white/30 px-6 py-3 text-sm font-semibold text-white/90 transition hover:border-white"
                >
                  <Upload className="h-4 w-4" />
                  Upload Telemetry
                </a>
              </div>
            </div>
            <div className="grid gap-4 sm:grid-cols-3">
              {heroStats.map((stat) => (
                <div key={stat.label} className="rounded-2xl border border-white/10 bg-white/5 p-4 text-center">
                  <p className="text-xs uppercase tracking-wide text-slate-300">{stat.label}</p>
                  <p className="mt-1 text-2xl font-semibold text-white">{stat.value}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section
          id="ingest"
          className="grid gap-6 lg:grid-cols-3"
        >
          <div className="glass-panel gradient-border col-span-2 p-8">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm uppercase tracking-[0.3em] text-slate-400">1. Upload</p>
                <h2 className="text-2xl font-semibold text-white">Ingest logs, reports, or sensor streams</h2>
              </div>
              <FileDown className="h-8 w-8 text-slate-300" />
            </div>
            <p className="mt-4 text-sm text-slate-300">
              Drag & drop CSV/JSON/log files, or stream text directly. The copilot automatically detects schemas.
            </p>

            <div className="mt-6 rounded-3xl border border-dashed border-white/20 p-8 text-center">
              <Upload className="mx-auto h-10 w-10 text-slate-300" />
              <p className="mt-4 text-base font-semibold text-white">Drop files here or select from device</p>
              <p className="text-sm text-slate-400">Multiple payloads supported, 10MB per file.</p>
              <div className="mt-6 flex flex-wrap items-center justify-center gap-4">
                <label className="inline-flex cursor-pointer items-center gap-2 rounded-full bg-white/10 px-5 py-2 text-sm font-medium text-white transition hover:bg-white/20">
                  <input
                    type="file"
                    multiple
                    className="hidden"
                    onChange={(event) => uploadFiles(event.target.files)}
                  />
                  <Upload className="h-4 w-4" />
                  Choose files
                </label>
                <button
                  onClick={runSample}
                  disabled={isAnalyzing}
                  className="inline-flex items-center gap-2 rounded-full border border-white/20 px-5 py-2 text-sm font-medium text-white/90 transition hover:border-white disabled:opacity-50"
                >
                  <Sparkles className="h-4 w-4" />
                  Use curated scenario
                </button>
              </div>
              {isAnalyzing && (
                <p className="mt-4 inline-flex items-center gap-2 text-sm text-slate-300">
                  <Loader2 className="h-4 w-4 animate-spin" />
                  Analyzing telemetry signals...
                </p>
              )}
              {error && <p className="mt-4 text-sm text-rose-300">{error}</p>}
            </div>
          </div>

          <div className="glass-panel gradient-border flex flex-col gap-4 p-8">
            <div className="flex items-center gap-3">
              <ShieldCheck className="h-10 w-10 text-emerald-300" />
              <div>
                <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Pipeline</p>
                <h3 className="text-xl font-semibold text-white">What happens next?</h3>
              </div>
            </div>
            <ul className="space-y-3 text-sm text-slate-200">
              <li>• Schema auto-detection & normalization</li>
              <li>• Statistical anomaly & drift detection</li>
              <li>• Failure probability forecasting</li>
              <li>• Root cause attribution per subsystem</li>
              <li>• Dynamic response playbook synthesis</li>
              <li>• RAG copilot powered Q&A</li>
            </ul>
          </div>
        </section>

        {activeAnalysis ? (
          <>
            <section className="grid gap-6 lg:grid-cols-3">
              <div className="glass-panel gradient-border col-span-2 flex flex-col gap-4 p-8">
                <div className="flex items-center gap-3">
                  <Activity className="h-8 w-8 text-sky-300" />
                  <div>
                    <p className="text-xs uppercase tracking-[0.3em] text-slate-400">Live intelligence</p>
                    <h2 className="text-2xl font-semibold text-white">Incident snapshot</h2>
                  </div>
                </div>
                <p className="text-slate-200">{activeAnalysis.summary}</p>
                <div className="flex flex-wrap gap-3">
                  {activeAnalysis.insights.map((insight) => (
                    <span key={insight} className="rounded-full bg-white/10 px-4 py-1 text-xs text-white">
                      {insight}
                    </span>
                  ))}
                </div>
                <div className="grid gap-4 sm:grid-cols-3">
                  <MetricCard
                    icon={<AlertTriangle className="h-5 w-5" />}
                    label="Failure likelihood"
                    value={`${activeAnalysis.failurePrediction.probability}%`}
                    sub={`within ${activeAnalysis.failurePrediction.horizonHours}h`}
                  />
                  <MetricCard
                    icon={<Brain className="h-5 w-5" />}
                    label="Root cause"
                    value={activeAnalysis.rootCause.subsystem}
                    sub={`${activeAnalysis.rootCause.confidence}% confidence`}
                  />
                  <MetricCard
                    icon={<ShieldCheck className="h-5 w-5" />}
                    label="Playbook severity"
                    value={activeAnalysis.playbook.severity.toUpperCase()}
                    sub={`${activeAnalysis.playbook.steps.length} automation steps`}
                  />
                </div>
              </div>

              <div className="glass-panel gradient-border flex flex-col justify-between gap-4 p-8">
                <div>
                  <p className="text-xs uppercase tracking-[0.4em] text-slate-400">Recent runs</p>
                  <h3 className="mt-2 text-xl font-semibold text-white">Analysis history</h3>
                </div>
                <div className="space-y-4">
                  {analysisHistory.map((analysis) => (
                    <div key={analysis.requestId} className="rounded-2xl border border-white/10 p-4 text-sm">
                      <p className="text-white">{analysis.summary}</p>
                      <p className="mt-2 text-xs text-slate-400">
                        {new Date(analysis.receivedAt).toLocaleString()} · {analysis.totalRecords} records
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            </section>

            <section className="grid gap-6 lg:grid-cols-3">
              <div className="glass-panel gradient-border col-span-2 p-8">
                <div className="flex items-center justify-between">
                  <h3 className="text-xl font-semibold text-white">Anomaly timeline</h3>
                  <ChartSpline className="h-6 w-6 text-slate-300" />
                </div>
                <div className="mt-6 h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={dashboard?.anomalyTrend ?? []}>
                      <XAxis dataKey="label" stroke="#94a3b8" hide />
                      <YAxis stroke="#94a3b8" />
                      <Tooltip contentStyle={{ background: "#0f172a", borderRadius: 16, border: "1px solid #1f2937" }} />
                      <Line type="monotone" dataKey="value" stroke="#38bdf8" strokeWidth={3} dot={false} />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
                <div className="mt-6 space-y-3">
                  {activeAnalysis.anomalies.slice(0, 4).map((anomaly) => (
                    <div key={anomaly.id} className="flex items-center justify-between rounded-2xl border border-white/10 px-4 py-3 text-sm">
                      <div>
                        <p className="text-white">{anomaly.metric}</p>
                        <p className="text-xs text-slate-400">{anomaly.evidence}</p>
                      </div>
                      <span
                        className={cn(
                          "rounded-full px-3 py-1 text-xs font-semibold",
                          anomaly.severity === "high"
                            ? "bg-rose-500/20 text-rose-200"
                            : anomaly.severity === "medium"
                              ? "bg-amber-500/20 text-amber-200"
                              : "bg-sky-500/20 text-sky-200",
                        )}
                      >
                        {anomaly.severity.toUpperCase()}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
              <div className="glass-panel gradient-border flex flex-col gap-6 p-8">
                <h3 className="text-xl font-semibold text-white">Subsystem risk radar</h3>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <RadarChart data={dashboard?.subsystemHealth ?? []}>
                      <PolarGrid stroke="#1e293b" />
                      <PolarAngleAxis dataKey="subsystem" stroke="#94a3b8" />
                      <PolarRadiusAxis stroke="#94a3b8" />
                      <Radar dataKey="score" stroke="#a855f7" fill="#a855f7" fillOpacity={0.5} />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>
                <div className="grid gap-3">
                  {dashboard?.kpis.map((kpi) => (
                    <div key={kpi.label} className="flex items-center justify-between rounded-2xl border border-white/10 px-4 py-3 text-sm">
                      <span className="text-slate-300">{kpi.label}</span>
                      <span className="text-white">{kpi.value}</span>
                    </div>
                  ))}
                  <div className="flex items-center justify-between rounded-2xl border border-white/10 px-4 py-3 text-sm">
                    <span className="text-slate-300">MTTR forecast</span>
                    <span className="text-white">{dashboard?.mttrGauge ?? 0} hrs</span>
                  </div>
                </div>
              </div>
            </section>

            <section className="grid gap-6 lg:grid-cols-3">
              <div className="glass-panel gradient-border col-span-2 p-8">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-xs uppercase tracking-[0.4em] text-slate-400">Response automation</p>
                    <h3 className="text-2xl font-semibold text-white">Dynamic playbook</h3>
                  </div>
                  <ShieldCheck className="h-7 w-7 text-emerald-300" />
                </div>
                <p className="mt-4 text-sm text-slate-300">
                  Severity {activeAnalysis.playbook.severity.toUpperCase()} · {activeAnalysis.playbook.objectives.join(" · ")}
                </p>
                <div className="mt-6 grid gap-4 sm:grid-cols-2">
                  {activeAnalysis.playbook.steps.map((step) => (
                    <div key={step.title} className="rounded-2xl border border-white/10 p-4">
                      <p className="text-xs uppercase tracking-[0.4em] text-slate-400">{step.owner}</p>
                      <p className="mt-2 text-lg font-semibold text-white">{step.title}</p>
                      <p className="mt-2 text-sm text-slate-300">{step.detail}</p>
                    </div>
                  ))}
                </div>
                <div className="mt-6 flex flex-wrap gap-3">
                  {activeAnalysis.playbook.guardrails.map((item) => (
                    <span key={item} className="rounded-full bg-white/10 px-4 py-1 text-xs text-white/80">
                      {item}
                    </span>
                  ))}
                </div>
              </div>

              <div className="glass-panel gradient-border flex flex-col gap-4 p-8">
                <div className="flex items-center gap-3">
                  <Bot className="h-7 w-7 text-indigo-300" />
                  <div>
                    <p className="text-xs uppercase tracking-[0.4em] text-slate-400">Copilot Q&A</p>
                    <h3 className="text-xl font-semibold text-white">Incident chat</h3>
                  </div>
                </div>
                <div className="flex-1 space-y-4 overflow-y-auto rounded-2xl border border-white/10 bg-black/20 p-4 text-sm">
                  {chat.length === 0 && (
                    <p className="text-slate-400">Ask about impact, next actions, or escalation guidance.</p>
                  )}
                  {chat.map((turn, index) => (
                    <div
                      key={`${turn.role}-${index}`}
                      className={cn(
                        "rounded-2xl px-4 py-3",
                        turn.role === "user" ? "bg-sky-500/20 text-sky-50" : "bg-white/10 text-white",
                      )}
                    >
                      <p className="text-xs uppercase tracking-wide text-slate-400">{turn.role}</p>
                      <p className="mt-1 whitespace-pre-line">{turn.content}</p>
                    </div>
                  ))}
                  {ragLoading && <p className="text-xs text-slate-400">Thinking...</p>}
                </div>
                <form
                  onSubmit={(event) => {
                    event.preventDefault();
                    askCopilot(question);
                  }}
                  className="flex gap-3"
                >
                  <input
                    value={question}
                    onChange={(event) => setQuestion(event.target.value)}
                    placeholder="Ask about impact, escalation, or mitigation..."
                    className="flex-1 rounded-2xl border border-white/10 bg-black/20 px-4 py-3 text-sm text-white outline-none placeholder:text-slate-500 focus:border-sky-400"
                  />
                  <button
                    type="submit"
                    disabled={ragLoading}
                    className="rounded-2xl bg-sky-500 px-4 py-3 text-sm font-semibold text-white transition hover:bg-sky-400 disabled:opacity-50"
                  >
                    Send
                  </button>
                </form>
              </div>
            </section>
          </>
        ) : (
          <section className="glass-panel gradient-border flex flex-col gap-6 p-10 text-center">
            <Activity className="mx-auto h-10 w-10 text-sky-300" />
            <h3 className="text-2xl font-semibold text-white">Awaiting telemetry</h3>
            <p className="text-slate-300">
              Upload production logs or run the sample to unlock anomaly timelines, failure predictions, playbooks, and
              the incident copilot.
            </p>
            <button
              onClick={runSample}
              className="mx-auto inline-flex items-center gap-2 rounded-full bg-sky-500 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-sky-500/40 transition hover:bg-sky-400"
            >
              <Sparkles className="h-4 w-4" />
              Generate sample insights
            </button>
          </section>
        )}
      </main>
    </div>
  );
}

function MetricCard({ label, value, sub, icon }: { label: string; value: string; sub?: string; icon: ReactNode }) {
  return (
    <div className="flex items-center gap-3 rounded-2xl border border-white/10 bg-black/20 px-4 py-3">
      <div className="rounded-2xl bg-white/10 p-3 text-white">{icon}</div>
      <div>
        <p className="text-xs uppercase tracking-wide text-slate-400">{label}</p>
        <p className="text-xl font-semibold text-white">{value}</p>
        {sub && <p className="text-xs text-slate-400">{sub}</p>}
      </div>
    </div>
  );
}
