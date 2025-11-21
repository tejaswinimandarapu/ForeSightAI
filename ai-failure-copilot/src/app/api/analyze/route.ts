import { NextResponse } from "next/server";
import { parseContent } from "@/lib/parsers";
import { synthesizeAnalysis } from "@/lib/analyzers";

export async function POST(request: Request) {
  try {
    const contentType = request.headers.get("content-type") ?? "";
    let payloadText = "";

    if (contentType.includes("multipart/form-data")) {
      const formData = await request.formData();
      const fileEntry = formData.get("file") ?? formData.get("data");
      if (!fileEntry || !(fileEntry instanceof File)) {
        return NextResponse.json({ error: "No file provided." }, { status: 400 });
      }
      payloadText = await fileEntry.text();
    } else {
      payloadText = await request.text();
    }

    if (!payloadText?.trim()) {
      return NextResponse.json({ error: "Payload is empty." }, { status: 400 });
    }

    const { format, records } = parseContent(payloadText);
    if (!records.length) {
      return NextResponse.json({ error: "Unable to parse telemetry content." }, { status: 422 });
    }

    const analysis = synthesizeAnalysis(format, records);
    return NextResponse.json(analysis);
  } catch (error) {
    console.error("analyze route error", error);
    return NextResponse.json({ error: "Failed to analyze telemetry payload." }, { status: 500 });
  }
}


