import { aircraftColor } from '../utils/visibility'
import type { Aircraft } from '../types/aircraft'

interface Props {
  aircraft: Aircraft[]
  selectedId: string | null
  onSelect: (aircraft: Aircraft) => void
}

export default function AircraftRadar({
  aircraft,
  selectedId,
  onSelect,
}: Props) {
  const center = 160
  const radarRadius = 130

  const maxDistance = Math.max(
    10,
    ...aircraft.map(plane => plane.distance_km)
  )

  return (
    <div className="rounded-2xl border border-slate-800
      bg-slate-900/40 p-3">

      <svg
        viewBox="0 0 320 320"
        className="mx-auto w-full max-w-sm"
        aria-label="Nearby aircraft radar"
      >
        {[0.25, 0.5, 0.75, 1].map(fraction => (
          <g key={fraction}>
            <circle
              cx={center}
              cy={center}
              r={radarRadius * fraction}
              fill="none"
              stroke="#23486a"
              strokeWidth="0.8"
            />

            <text
              x={center + 5}
              y={center - radarRadius * fraction + 12}
              fill="#64748b"
              fontSize="8"
            >
              {Math.round(maxDistance * fraction)} km
            </text>
          </g>
        ))}

        <path
          d="M160 30 V290 M30 160 H290"
          stroke="#23486a"
          strokeWidth="0.8"
        />

        {[
          ['N', 160, 18],
          ['S', 160, 310],
          ['W', 15, 164],
          ['E', 305, 164],
        ].map(([label, x, y]) => (
          <text
            key={label}
            x={x}
            y={y}
            textAnchor="middle"
            fill="#94a3b8"
            fontSize="11"
          >
            {label}
          </text>
        ))}

        {aircraft.map(plane => {
          const angle = plane.bearing * Math.PI / 180

          const radius =
            plane.distance_km / maxDistance * radarRadius

          const x = center + radius * Math.sin(angle)
          const y = center - radius * Math.cos(angle)

          const selected = selectedId === plane.id

          return (
            <g
              key={plane.id}
              transform={`translate(${x}, ${y})`}
              onClick={() => onSelect(plane)}
              onKeyDown={event => {
                if (event.key === 'Enter' || event.key === ' ') {
                  event.preventDefault()
                  onSelect(plane)
                }
              }}
              role="button"
              tabIndex={0}
              aria-label={plane.flight || plane.registration || 'Aircraft'}
              className="cursor-pointer"
            >
              <circle r="11" fill="transparent" />

              {selected && (
                <circle
                  r="12"
                  fill="#60a5fa"
                  opacity="0.2"
                  stroke="#60a5fa"
                />
              )}

              <g transform={`rotate(${plane.track ?? 0})`}>
                <path
                  d="M0 -10 L2 -3 L10 3 L10 6
                     L2 3 L2 8 L5 10 L-5 10
                     L-2 8 L-2 3 L-10 6 L-10 3
                     L-2 -3 Z"
                  fill={selected ? '#60a5fa' : aircraftColor(plane)}
                  stroke="#07111f"
                  strokeWidth="0.5"
                />
              </g>

              {selected && (
                <text
                  y="-16"
                  textAnchor="middle"
                  fill="#93c5fd"
                  fontSize="10"
                >
                  {plane.flight || plane.registration}
                </text>
              )}
            </g>
          )
        })}

        <circle
          cx={center}
          cy={center}
          r="12"
          fill="#60a5fa"
          opacity="0.2"
          pointerEvents="none"
        />

        <circle
          cx={center}
          cy={center}
          r="5"
          fill="#60a5fa"
          pointerEvents="none"
        />

        <text
          x={center}
          y={center + 23}
          textAnchor="middle"
          fontSize="10"
          fill="#93c5fd"
          pointerEvents="none"
        >
          YOU
        </text>
      </svg>

      <p className="text-center text-xs text-slate-500">
        {aircraft.length} aircraft detected
      </p>
    </div>
  )
}
