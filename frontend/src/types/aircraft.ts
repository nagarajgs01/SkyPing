export type ViewingEvent =
  | 'overhead_now'
  | 'overhead_soon'
  | 'viewing_candidate_now'
  | 'upcoming_flyby'
  | 'possible_viewing'
  | 'none'

export interface Prediction {
  approaching: boolean
  closest_approach_seconds: number
  closest_approach_km: number
  closest_approach_within_horizon: boolean
  predicted_altitude_ft: number
  predicted_bearing: number
  prediction_horizon_seconds: number
}

export interface Weather {
  observer_elevation_m: number | null
  temperature_c: number | null
  is_day: number | null
  cloud_cover: number | null
  visibility_m: number | null
  precipitation_mm: number | null
  weather_code: number | null
  observed_time: string | null
  source: string
}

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

  aircraft_name: string | null
  slant_distance_km: number
  elevation_deg: number
  angular_size_arcmin: number | null

  visibility_status:
    | 'strong_candidate'
    | 'possible'
    | 'unlikely'
    | 'unknown'

  visibility_reason: string
  viewing_event: ViewingEvent
  overhead_now: boolean
  overhead_soon: boolean
  upcoming_candidate: boolean
  predicted_elevation_deg: number | null
  predicted_angular_size_arcmin: number | null
  prediction: Prediction | null

  weather_evaluated: boolean
  atmospheric_status:
    | 'favorable'
    | 'uncertain'
    | 'unfavorable'
    | 'unknown'

  atmospheric_reasons: string[]
  viewing_mode: string
  alert_candidate: boolean
}

export interface AircraftResponse {
  source: string
  total: number
  aircraft: Aircraft[]
  strong_candidates: number
  possible_candidates: number
  overhead_now: number
  overhead_soon: number
  upcoming_candidates: number
  alert_candidates: number
  visibility_model: string
  weather_evaluated: boolean
  weather: Weather | null
  observer_elevation_m: number
  elevation_source: string
}
