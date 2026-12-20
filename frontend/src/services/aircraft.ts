import type { AircraftResponse } from '../types/aircraft'

const API_URL =
  import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function getNearbyAircraft(
  latitude: number,
  longitude: number,
  signal?: AbortSignal
): Promise<AircraftResponse> {
  const params = new URLSearchParams({
    latitude: String(latitude),
    longitude: String(longitude),
  })

  const response = await fetch(
    `${API_URL}/aircraft/nearby?${params}`,
    { signal }
  )

  if (!response.ok) {
    throw new Error(
      `Unable to retrieve aircraft (${response.status})`
    )
  }

  return response.json()
}
