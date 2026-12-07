/**
 * Shared frontend utility functions.
 */

export function formatTime(iso) {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return "";
  }
}

export function detectMessageType(text) {
  if (!text) return "paragraph";
  if (text.includes("•")) return "list";
  if (text.includes("Title") && text.includes("Definition")) return "structured";
  return "paragraph";
}

export function stripStreamingCursor(text) {
  return (text || "").replace(/▋$/, "");
}

export function extractApiErrorMessage(err, fallback = "Request failed") {
  if (err?.response?.data?.detail) {
    const detail = err.response.data.detail;
    return Array.isArray(detail) ? detail[0]?.msg || fallback : detail;
  }
  if (err?.response?.data?.message) {
    return err.response.data.message;
  }
  if (err?.message) {
    return err.message;
  }
  return fallback;
}
