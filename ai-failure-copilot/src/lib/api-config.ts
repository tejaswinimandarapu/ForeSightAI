/**
 * Backend API configuration
 * Set NEXT_PUBLIC_API_URL in your .env.local file
 * For local development: http://localhost:8081
 * For production: your Cloud Run URL
 */
export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8081";

export const API_ENDPOINTS = {
  upload: `${API_BASE_URL}/api/upload`,
  analyze: `${API_BASE_URL}/api/analyze`,
  embed: `${API_BASE_URL}/api/embed`,
  chat: `${API_BASE_URL}/api/chat`,
  predict: `${API_BASE_URL}/api/predict`,
} as const;

