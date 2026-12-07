import test from "node:test";
import assert from "node:assert/strict";
import {
  detectMessageType,
  stripStreamingCursor,
  extractApiErrorMessage,
} from "./index.js";

test("detectMessageType identifies structured, list, and paragraph messages", () => {
  assert.equal(detectMessageType("Title\nAI\nDefinition\nModel"), "structured");
  assert.equal(detectMessageType("• Point one\n• Point two"), "list");
  assert.equal(detectMessageType("Hello world"), "paragraph");
});

test("stripStreamingCursor removes trailing cursor character", () => {
  assert.equal(stripStreamingCursor("Hello▋"), "Hello");
  assert.equal(stripStreamingCursor("Hello"), "Hello");
});

test("extractApiErrorMessage extracts FastAPI detail or fallback", () => {
  assert.equal(
    extractApiErrorMessage({ response: { data: { detail: "Invalid credentials" } } }),
    "Invalid credentials"
  );
  assert.equal(
    extractApiErrorMessage({ response: { data: { detail: [{ msg: "Field required" }] } } }),
    "Field required"
  );
  assert.equal(extractApiErrorMessage({}, "Fallback"), "Fallback");
});
