import {
  CloudSun,
  Moon,
  Cloud,
  Eye,
} from 'lucide-react'

import type { Weather } from '../types/aircraft'

interface Props {
  weather: Weather | null
}

export default function WeatherCard({ weather }: Props) {
  if (!weather) {
    return (
      <div className="mt-6 rounded-xl border
        border-slate-800 p-4 text-sm text-slate-400">
        Weather information unavailable.
      </div>
    )
  }

  const WeatherIcon = weather.is_day === 0
    ? Moon
    : CloudSun

  return (
    <section className="mt-6 rounded-2xl border
      border-slate-800 bg-slate-900/60 p-5">

      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <WeatherIcon className="h-8 w-8 text-amber-300" />

          <div>
            <h2 className="font-semibold">Sky conditions</h2>

            <p className="text-xs text-slate-400">
              {weather.is_day === 0
                ? 'Nighttime viewing'
                : weather.is_day === 1
                  ? 'Daylight viewing'
                  : 'Lighting unknown'}
            </p>
          </div>
        </div>

        <p className="text-2xl font-semibold">
          {weather.temperature_c !== null
            ? `${weather.temperature_c}°C`
            : '—'}
        </p>
      </div>

      <div className="mt-5 grid grid-cols-2 gap-3">
        <div className="rounded-xl bg-slate-800/60 p-3">
          <Cloud className="h-5 w-5 text-blue-400" />

          <p className="mt-2 text-xs text-slate-400">
            Cloud coverage
          </p>

          <p className="font-semibold">
            {weather.cloud_cover !== null
              ? `${weather.cloud_cover}%`
              : 'Unknown'}
          </p>
        </div>

        <div className="rounded-xl bg-slate-800/60 p-3">
          <Eye className="h-5 w-5 text-blue-400" />

          <p className="mt-2 text-xs text-slate-400">
            Surface visibility
          </p>

          <p className="font-semibold">
            {weather.visibility_m !== null
              ? `${(weather.visibility_m / 1000).toFixed(1)} km`
              : 'Unknown'}
          </p>
        </div>
      </div>

      <p className="mt-3 text-xs text-slate-500">
        Source: {weather.source}. Actual aircraft visibility
        may differ from local weather estimates.
      </p>
    </section>
  )
}
