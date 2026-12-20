import { Plane, Compass, ChevronRight } from 'lucide-react'

import type { Aircraft } from '../types/aircraft'

import {
  aircraftColor,
  viewingLabel,
} from '../utils/visibility'

interface Props {
  title: string
  aircraft: Aircraft[]
  onSelect: (plane: Aircraft) => void
}

export default function ViewingList({
  title,
  aircraft,
  onSelect,
}: Props) {
  return (
    <section className="mt-6">
      <div className="mb-3 flex items-center justify-between">
        <h2 className="font-semibold">{title}</h2>

        <span className="text-sm text-slate-400">
          {aircraft.length}
        </span>
      </div>

      {aircraft.length === 0 && (
        <p className="rounded-xl border border-slate-800
          p-4 text-sm text-slate-400">
          No candidates detected in this category.
        </p>
      )}

      <div className="space-y-2">
        {aircraft.map(plane => (
          <button
            key={plane.id}
            onClick={() => onSelect(plane)}
            className="flex w-full items-center gap-3
              rounded-xl border border-slate-800
              bg-slate-900/60 p-4 text-left
              hover:bg-slate-800"
          >
            <Plane
              className="h-7 w-7 shrink-0"
              style={{ color: aircraftColor(plane) }}
            />

            <div className="min-w-0 flex-1">
              <p className="font-semibold">
                {plane.flight ||
                  plane.registration ||
                  'Unknown aircraft'}
              </p>

              <p className="text-sm text-slate-400">
                {plane.aircraft_name ||
                  plane.description ||
                  plane.aircraft_type ||
                  'Unknown type'}
              </p>

              <p
                className="mt-1 text-xs"
                style={{ color: aircraftColor(plane) }}
              >
                {viewingLabel(plane)}
              </p>

              <div className="mt-2 flex items-center
                gap-1 text-xs text-slate-300">
                <Compass className="h-3 w-3" />
                Look {plane.direction}
                {' · '}
                {Math.round(plane.elevation_deg)}°
              </div>

              {plane.prediction?.approaching &&
                plane.prediction.closest_approach_within_horizon && (
                <p className="mt-1 text-xs text-slate-400">
                  Closest approach in approximately{' '}
                  {plane.prediction.closest_approach_seconds}s
                </p>
              )}
            </div>

            <ChevronRight className="h-5 w-5 text-slate-500" />
          </button>
        ))}
      </div>
    </section>
  )
}
