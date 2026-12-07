import { API_URL } from "./config";

export const streamMessage = async (
  token,
  message,
  { onStart, onChunk, onEnd, onError }
) => {
  const controller = new AbortController();

  try {
    onStart?.();

    const response = await fetch(`${API_URL}/chat-stream`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ message }),
      signal: controller.signal,
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    if (!response.body) {
      throw new Error("Streaming not supported");
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");

    const contentType = response.headers.get("content-type") || "";
    const isSSE = contentType.includes("text/event-stream");

    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;

      const chunkText = decoder.decode(value, { stream: true });

      if (!isSSE) {
        onChunk?.(chunkText);
        continue;
      }

      buffer += chunkText;
      const lines = buffer.split("\n");
      buffer = lines.pop();

      for (const line of lines) {
        if (!line.trim()) continue;

        if (line.startsWith("data:")) {
          const data = line.replace("data:", "").trim();

          if (data === "[DONE]") {
            onEnd?.();
            return controller;
          }

          try {
            const parsed = JSON.parse(data);
            onChunk?.(parsed.token || parsed.text || "");
          } catch {
            onChunk?.(data);
          }
        } else {
          onChunk?.(line);
        }
      }
    }

    onEnd?.();
    return controller;
  } catch (err) {
    if (err.name !== "AbortError") {
      onError?.(err.message);
    }
    return controller;
  }
};
