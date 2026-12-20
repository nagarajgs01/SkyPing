import {
  Plane,
  Compass,
  Gauge,
  ArrowUp,
  Navigation,
  X,
} from 'lucide-react'

import type { Aircraft } from '../types/aircraft'

interface Props {
  aircraft: Aircraft
  onClose: () => void
}

export default function AircraftCard({
  aircraft,
  onClose,
}: Props) {
  const details = [
    {
      label: 'Altitude',
      value: `${aircraft.altitude_ft.toLocaleString()} ft`,
      Icon: ArrowUp,
    },
    {
      label: 'Ground speed',
      value: aircraft.ground_speed_kt !== null
        ? `${Math.round(aircraft.ground_speed_kt)} kt`
        : 'Unavailable',
      Icon: Gauge,
    },
    {
      label: 'Horizontal distance',
      value: `${aircraft.distance_km.toFixed(1)} km`,
      Icon: Navigation,
    },
    {
      label: 'Look towards',
      value: aircraft.direction,
      Icon: Compass,
    },
  ]

  return (
    <section className="mt-4 rounded-2xl border
      border-blue-500/30 bg-slate-900/70 p-5">

      <div className="flex items-start justify-between">
        <div className="flex items-center gap-3">
          <Plane className="h-8 w-8 text-blue-400" />

          <div>
            <h2 className="text-xl font-bold">
              {aircraft.flight ||
                aircraft.registration ||
                'Unknown flight'}
            </h2>

            <p className="text-sm text-slate-400">
              {aircraft.description ||
                aircraft.aircraft_type ||
                'Unknown aircraft type'}
            </p>
          </div>
        </div>

        <button
          onClick={onClose}
          aria-label="Close aircraft details"
        >
          <X className="h-5 w-5 text-slate-400" />
        </button>
      </div>

      <div className="mt-4 flex flex-wrap gap-2 text-xs">
        <span className="rounded-lg bg-slate-800 px-3 py-2">
          {aircraft.registration || 'Registration unavailable'}
        </span>

        <span className="rounded-lg bg-slate-800 px-3 py-2">
          {aircraft.aircraft_type || 'Unknown type'}
        </span>
      </div>

      <div className="mt-5 grid grid-cols-2 gap-3">
        {details.map(({ label, value, Icon }) => (
          <div
            key={label}
            className="rounded-xl bg-slate-800/60 p-3"
          >
            <Icon className="h-4 w-4 text-blue-400" />

            <p className="mt-2 text-xs text-slate-400">
              {label}
            </p>

            <p className="mt-1 font-semibold">{value}</p>
          </div>
        ))}
      </div>

      <p className="mt-4 text-xs text-slate-500">
        Visibility has not been evaluated yet.
        Aircraft position is based on received ADS-B telemetry.
      </p>
    </section>
  )
}
