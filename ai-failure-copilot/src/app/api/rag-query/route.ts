import { NextResponse } from "next/server";
import { answerQuestion } from "@/lib/rag";
import type { RagDocument } from "@/lib/types";

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const question: string = body.question;
    const documents: RagDocument[] = body.documents ?? [];

    if (!question?.trim()) {
      return NextResponse.json({ error: "Question is required." }, { status: 400 });
    }

    const result = answerQuestion(question, documents);
    return NextResponse.json(result);
  } catch (error) {
    console.error("rag-query error", error);
    return NextResponse.json({ error: "Failed to process question." }, { status: 500 });
  }
}


