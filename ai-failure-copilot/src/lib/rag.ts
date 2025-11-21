import stringSimilarity from "string-similarity";
import { clamp, hashString } from "./utils";
import type { RagAnswer, RagDocument } from "./types";

type Embedding = {
  id: string;
  vector: number[];
  doc: RagDocument;
};

function tokenize(text: string) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, " ")
    .split(/\s+/)
    .filter(Boolean);
}

function buildVector(text: string, vocab: string[]): number[] {
  const tokens = tokenize(text);
  return vocab.map((token) => tokens.filter((t) => t === token).length);
}

function cosineSimilarity(a: number[], b: number[]) {
  const dot = a.reduce((sum, value, index) => sum + value * b[index], 0);
  const magA = Math.sqrt(a.reduce((sum, value) => sum + value * value, 0));
  const magB = Math.sqrt(b.reduce((sum, value) => sum + value * value, 0));
  if (magA === 0 || magB === 0) return 0;
  return dot / (magA * magB);
}

function buildEmbeddings(documents: RagDocument[]): { vocab: string[]; embeddings: Embedding[] } {
  const vocab = Array.from(new Set(documents.flatMap((doc) => tokenize(doc.content))));
  const embeddings = documents.map((doc) => ({
    id: doc.id ?? `doc-${hashString(doc.title + doc.content)}`,
    vector: buildVector(doc.content, vocab),
    doc,
  }));
  return { vocab, embeddings };
}

export function answerQuestion(question: string, documents: RagDocument[]): RagAnswer {
  if (!documents.length) {
    return {
      answer:
        "No knowledge sources were provided. Upload telemetry or select an analysis before asking incident questions.",
      supportingDocs: [],
      confidence: "low",
    };
  }
  const { vocab, embeddings } = buildEmbeddings(documents);
  const questionVector = buildVector(question, vocab);
  const scored = embeddings
    .map((embedding) => ({
      doc: embedding.doc,
      score: cosineSimilarity(questionVector, embedding.vector),
    }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 3);

  const fallback = documents.slice(0, 1);
  const topDocs = scored.filter((entry) => entry.score > 0).map((entry) => entry.doc);
  const supportingDocs = topDocs.length ? topDocs : fallback;
  const stitchedContext = supportingDocs
    .map((doc) => `From ${doc.title}: ${doc.content}`)
    .join("\n---\n")
    .slice(0, 2000);

  const similarityScore = scored[0]?.score ?? 0.1;
  const confidence = similarityScore > 0.6 ? "high" : similarityScore > 0.3 ? "medium" : "low";

  const answer =
    supportingDocs.length === 0
      ? "No relevant documents found."
      : [
          `Grounded Assessment: ${stringSimilarity.findBestMatch(question, supportingDocs.map((doc) => doc.content))
            .bestMatch
            .target.slice(0, 400)}`,
          "",
          "Source context:",
          stitchedContext,
          "",
          "Actionable Guidance:",
          "- Cross-check anomaly timeline with subsystem runbook.",
          "- Execute the recommended playbook steps in order.",
          "- Validate MTTR expectations against live telemetry.",
          "",
          `Confidence: ${confidence.toUpperCase()} (similarity ${clamp(similarityScore * 100, 5, 99).toFixed(0)}%)`,
        ].join("\n");

  return {
    answer,
    supportingDocs,
    confidence,
  };
}


