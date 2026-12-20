import type { Aircraft } from '../types/aircraft'

export function viewingCategory(plane: Aircraft) {
  if (!plane.alert_candidate) {
    return 'other'
  }

  if (
    plane.overhead_now ||
    plane.visibility_status === 'strong_candidate'
  ) {
    return 'now'
  }

  if (
    plane.overhead_soon ||
    plane.upcoming_candidate
  ) {
    return 'upcoming'
  }

  return 'possible'
}

export function aircraftColor(plane: Aircraft) {
  switch (viewingCategory(plane)) {
    case 'now':
      return '#4ade80'
    case 'upcoming':
      return '#fbbf24'
    case 'possible':
      return '#a78bfa'
    default:
      return '#64748b'
  }
}

export function viewingLabel(plane: Aircraft) {
  if (!plane.alert_candidate) {
    return 'Visibility uncertain or unfavorable'
  }

  if (plane.overhead_now) {
    return 'Overhead now'
  }

  switch (viewingCategory(plane)) {
    case 'now':
      return 'Current viewing candidate'
    case 'upcoming':
      return plane.overhead_soon
        ? 'Predicted overhead crossing'
        : 'Upcoming viewing opportunity'
    case 'possible':
      return 'Possibly visible'
    default:
      return 'Not evaluated'
  }
}
