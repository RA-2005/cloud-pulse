// Shape of the JSON returned by GET /health on the backend.
export type HealthResponse = {
  status: string
  database: string
}

// Calls the backend through the Vite proxy (/api -> backend).
export async function fetchHealth(): Promise<HealthResponse> {
  const response = await fetch('/api/health')
  if (!response.ok) {
    throw new Error(`Health check failed with HTTP ${response.status}`)
  }
  return response.json()
}
