// Empty by default: requests go to the same origin and are proxied to the backend.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ''

export async function predictSentiment(text) {
  const response = await fetch(`${API_BASE_URL}/api/predict`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text }),
  })

  if (!response.ok) {
    throw new Error(`Prediction request failed with status ${response.status}`)
  }

  return response.json()
}
