export interface Aircraft {
  id: string
  flight: string
  registration: string | null
  aircraft_type: string | null
  description: string | null
  latitude: number
  longitude: number
  altitude_ft: number
  ground_speed_kt: number | null
  track: number | null
  vertical_speed_fpm: number | null
  distance_km: number
  bearing: number
  direction: string
  position_age_seconds: number
}

export interface AircraftResponse {
  source: string
  total: number
  aircraft: Aircraft[]
}
