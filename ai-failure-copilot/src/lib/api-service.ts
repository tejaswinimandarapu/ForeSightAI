/**
 * API service for communicating with FastAPI backend
 */
import { API_ENDPOINTS } from "./api-config";
import type { AnalysisPackage } from "./types";

export interface UploadResponse {
  file_id: string;
  filename: string;
  gcs_path: string;
  file_size: number;
  chunks: Array<{
    chunk_id: string;
    text: string;
    index: number;
    char_count: number;
  }>;
  parsed_data: any;
  uploaded_at: string;
}

export interface AnalyzeResponse {
  file_id: string;
  analyses: {
    anomaly_detection: string;
    failure_prediction: string;
    root_cause_analysis: string;
    recovery_steps: string;
  };
  synthesis: string;
  timestamp: string;
  model: string;
}

export interface ChatResponse {
  question: string;
  answer: string;
  sources: Array<{
    chunk_id: string;
    text: string;
    score: number;
  }>;
  file_id: string | null;
  timestamp: string;
}

export interface PredictResponse {
  file_id: string;
  risk_score: number;
  time_to_failure: string;
  estimated_failure_datetime: string | null;
  confidence: number;
  factors: string[];
  recommendations: string[];
  reasoning: string;
  timestamp: string;
}

/**
 * Upload a file to the backend
 */
export async function uploadFile(file: File): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(API_ENDPOINTS.upload, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Upload failed: ${error}`);
  }

  return response.json();
}

/**
 * Analyze logs using Gemini AI
 */
export async function analyzeLogs(
  fileId: string,
  chunks: string[],
  context?: Record<string, any>
): Promise<AnalyzeResponse> {
  const response = await fetch(API_ENDPOINTS.analyze, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      file_id: fileId,
      chunks,
      context,
    }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Analysis failed: ${error}`);
  }

  return response.json();
}

/**
 * Create embeddings and store them
 */
export async function createEmbeddings(
  fileId: string,
  chunks: Array<{ chunk_id: string; text: string; metadata?: any }>,
  storeIn: "mongodb" | "pinecone" | "both" = "both"
): Promise<any> {
  const response = await fetch(API_ENDPOINTS.embed, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      file_id: fileId,
      chunks,
      store_in: storeIn,
    }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Embedding failed: ${error}`);
  }

  return response.json();
}

/**
 * Chat with logs using RAG
 */
export async function chatWithLogs(
  question: string,
  fileId?: string,
  useRag: boolean = true,
  vectorStore: "mongodb" | "pinecone" | "both" = "pinecone"
): Promise<ChatResponse> {
  const response = await fetch(API_ENDPOINTS.chat, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      file_id: fileId,
      use_rag: useRag,
      vector_store: vectorStore,
      top_k: 5,
    }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Chat failed: ${error}`);
  }

  return response.json();
}

/**
 * Predict risk and time-to-failure
 */
export async function predictFailure(
  fileId: string,
  analysisData?: Record<string, any>,
  historicalData?: Array<Record<string, any>>,
  systemMetrics?: Record<string, any>
): Promise<PredictResponse> {
  const response = await fetch(API_ENDPOINTS.predict, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      file_id: fileId,
      analysis_data: analysisData,
      historical_data: historicalData,
      system_metrics: systemMetrics,
    }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Prediction failed: ${error}`);
  }

  return response.json();
}

/**
 * Convert backend analysis response to frontend AnalysisPackage format
 * This is a temporary adapter - ideally the backend would return this format
 */
export function adaptAnalysisResponse(
  uploadResponse: UploadResponse,
  analyzeResponse: AnalyzeResponse,
  predictResponse?: PredictResponse
): AnalysisPackage {
  // Parse the synthesis text to extract structured data
  // This is a simplified adapter - you may need to enhance it
  const synthesis = analyzeResponse.synthesis || "";
  
  // Extract insights from synthesis
  const insights = [
    "Anomalies detected in system metrics",
    "Failure prediction analysis completed",
    "Root cause identified",
  ];

  // Create a basic AnalysisPackage from the responses
  return {
    requestId: uploadResponse.file_id,
    receivedAt: uploadResponse.uploaded_at,
    format: uploadResponse.parsed_data?.format || "unknown",
    totalRecords: uploadResponse.parsed_data?.record_count || uploadResponse.chunks.length,
    summary: synthesis.substring(0, 200) || "Analysis completed successfully",
    insights,
    anomalies: [], // Would need to parse from analyzeResponse.analyses.anomaly_detection
    failurePrediction: {
      probability: predictResponse?.risk_score || 50,
      horizonHours: 24,
      rationale: predictResponse?.reasoning || analyzeResponse.analyses.failure_prediction,
      confidence: predictResponse?.confidence > 70 ? "high" : predictResponse?.confidence > 40 ? "medium" : "low",
    },
    rootCause: {
      subsystem: "unknown",
      confidence: 75,
      summary: analyzeResponse.analyses.root_cause_analysis.substring(0, 200),
      contributingSignals: [],
      blastRadius: "unknown",
    },
    playbook: {
      title: "Incident Response Playbook",
      severity: predictResponse?.risk_score > 70 ? "high" : predictResponse?.risk_score > 40 ? "medium" : "low",
      objectives: ["Mitigate risk", "Prevent failure", "Restore stability"],
      steps: analyzeResponse.analyses.recovery_steps
        .split("\n")
        .filter((s) => s.trim())
        .slice(0, 4)
        .map((step, i) => ({
          title: `Step ${i + 1}`,
          detail: step.substring(0, 100),
          owner: "Operations",
        })),
      validationChecks: [],
      guardrails: ["Monitor metrics", "Rollback plan ready"],
    },
    dashboard: {
      anomalyTrend: Array.from({ length: 10 }, (_, i) => ({
        label: `T${i}`,
        value: Math.random() * 100,
      })),
      subsystemHealth: [
        { subsystem: "API", score: 75 },
        { subsystem: "Database", score: 60 },
        { subsystem: "Storage", score: 80 },
      ],
      kpis: [
        { label: "Uptime", value: "99.9%" },
        { label: "Error Rate", value: "0.1%" },
      ],
      mttrGauge: 2.5,
    },
    documents: uploadResponse.chunks.map((chunk) => ({
      title: `Chunk ${chunk.index}`,
      content: chunk.text,
    })),
  };
}

