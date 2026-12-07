/**
 * Shared API contract types aligned with the FastAPI backend Pydantic schemas.
 */

export interface UserCredentials {
  email: string;
  password: string;
}

export interface TokenResponse {
  token: string;
}

export interface ChatRequest {
  message: string;
}

export interface MessageResponse {
  response: string;
}

export interface ErrorResponse {
  error?: string;
  detail?: string | Array<{ msg: string; loc?: Array<string | number>; type?: string }>;
  message?: string;
}

export type ChatRole = "user" | "bot";

export interface ChatMessage {
  role: ChatRole;
  text: string;
  timestamp?: string;
  isError?: boolean;
}

export interface ChatSession {
  id: number;
  title: string;
  messages: ChatMessage[];
  createdAt: string;
}
