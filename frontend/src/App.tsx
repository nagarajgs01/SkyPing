import WeatherCard from './components/WeatherCard'
import ViewingList from './components/ViewingList'
import { viewingCategory } from './utils/visibility'
import type { Weather } from './types/aircraft'
import { subscribeToPush } from './services/push'
import { useState } from 'react'
import AircraftRadar from './components/AircraftRadar'
import AircraftCard from './components/AircraftCard'
import { getNearbyAircraft } from './services/aircraft'
import type { Aircraft } from './types/aircraft'
import {
  sendTestNotification
} from './services/notifications'
import {
  Radar,
  MapPin,
  Bell,
  Plane,
  Eye,
  ShieldCheck,
  BatteryCharging,
} from 'lucide-react'

function App() {
  const [weather, setWeather] = useState<Weather | null>(null)
  const [showAll, setShowAll] = useState(false)

  const [aircraft, setAircraft] = useState<Aircraft[]>([])
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [flightStatus, setFlightStatus] = useState('Waiting for location')
  const [fetchingFlights, setFetchingFlights] = useState(false)
  const [lastUpdated, setLastUpdated] = useState<string | null>(null)

  const currentCandidates = aircraft.filter(
    plane => viewingCategory(plane) === 'now'
  )

  const upcomingCandidates = aircraft.filter(
    plane => viewingCategory(plane) === 'upcoming'
  )

  const possibleCandidates = aircraft.filter(
    plane => viewingCategory(plane) === 'possible'
  )

  const displayedAircraft = showAll
    ? aircraft
    : [...currentCandidates, ...upcomingCandidates]

  const selectedAircraft =
    aircraft.find(plane => plane.id === selectedId) ?? null

  async function loadAircraft(latitude: number, longitude: number) {
    setFetchingFlights(true)
    setFlightStatus('Retrieving aircraft...')

    try {
      const data = await getNearbyAircraft(latitude, longitude)

      setAircraft(data.aircraft)
      setWeather(data.weather ?? null)
      setLastUpdated(new Date().toLocaleTimeString())
      setFlightStatus(`${data.total} aircraft detected`)
    } catch (error) {
      setFlightStatus(
        error instanceof Error ? error.message : 'Flight data unavailable'
      )
    } finally {
      setFetchingFlights(false)
    }
  }

  const [notificationStatus, setNotificationStatus] =
    useState('Not enabled')

  async function activateNotifications() {
    try {
      await subscribeToPush()
      setNotificationStatus('Remote notifications enabled')
    } catch (error) {
      setNotificationStatus(
        error instanceof Error ? error.message : 'Unable to enable'
      )
    }
  }

  async function testNotification() {
    try {
      await sendTestNotification()
      setNotificationStatus('Test notification sent')
    } catch (error) {
      setNotificationStatus(
        error instanceof Error ? error.message : 'Notification failed'
      )
    }
  }

  const [location, setLocation] = useState<{
    latitude: number
    longitude: number
  } | null>(null)

  const [status, setStatus] = useState('Not configured')
  const [loading, setLoading] = useState(false)

  function getLocation() {
    if (!navigator.geolocation) {
      setStatus('Geolocation is not supported')
      return
    }

    setLoading(true)
    setStatus('Getting your location...')

    navigator.geolocation.getCurrentPosition(
      (position) => {
        setLocation({
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
        })
        setStatus('Location acquired')

        void loadAircraft(
          position.coords.latitude,
          position.coords.longitude
        )
        setLoading(false)
      },
      (error) => {
        setStatus(error.message)
        setLoading(false)
      },
      {
        enableHighAccuracy: false,
        timeout: 15000,
        maximumAge: 300000,
      }
    )
  }

  return (
    <main className="min-h-dvh bg-[#07111f]">
      <div className="mx-auto max-w-lg px-5 py-8">

        <header className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Radar className="h-9 w-9 text-blue-400" />
            <div>
              <h1 className="text-2xl font-bold">SkyPing</h1>
              <p className="text-xs text-slate-400">
                Never miss a plane overhead
              </p>
            </div>
          </div>
          <Bell className="h-6 w-6 text-slate-400" />
        </header>

        <section className="mt-8 rounded-2xl border
          border-slate-800 bg-slate-900/60 p-5">

          <div className="flex items-center gap-2">
            <MapPin className="h-5 w-5 text-blue-400" />
            <h2 className="font-semibold">
              Observation location
            </h2>
          </div>

          <p className="mt-3 text-sm text-slate-400">
            {status}
          </p>

          {location && (
            <div className="mt-3 text-sm text-slate-300">
              <p>Latitude: {location.latitude.toFixed(5)}</p>
              <p>Longitude: {location.longitude.toFixed(5)}</p>
            </div>
          )}

          <button
            onClick={getLocation}
            disabled={loading}
            className="mt-4 w-full rounded-xl bg-blue-600
              px-4 py-3 font-semibold hover:bg-blue-500
              disabled:opacity-50"
          >
            {loading ? 'Locating...' : 'Use my location'}
          </button>
        </section>

        
        <div className="mt-6">

          <div className="mb-3 flex items-center justify-between gap-2">
            <div>
              <h2 className="font-semibold">Aircraft radar</h2>
              <p className="text-xs text-slate-400">
                {flightStatus}
              </p>
            </div>

            <button
              disabled={!location || fetchingFlights || loading}
              onClick={() => {
                if (location) {
                  void loadAircraft(
                    location.latitude,
                    location.longitude
                  )
                }
              }}
              className="rounded-lg bg-slate-800 px-4 py-2
                text-sm disabled:opacity-40"
            >
              {fetchingFlights ? 'Loading...' : 'Refresh'}
            </button>
          </div>

          <div className="mb-3 grid grid-cols-2 gap-2">
            <button
              onClick={() => setShowAll(false)}
              className={`rounded-lg px-3 py-2 text-sm ${
                !showAll ? 'bg-blue-600' : 'bg-slate-800'
              }`}
            >
              Viewing candidates
            </button>

            <button
              onClick={() => setShowAll(true)}
              className={`rounded-lg px-3 py-2 text-sm ${
                showAll ? 'bg-blue-600' : 'bg-slate-800'
              }`}
            >
              All aircraft
            </button>
          </div>

          <AircraftRadar
            aircraft={displayedAircraft}
            selectedId={selectedId}
            onSelect={plane => setSelectedId(plane.id)}
          />

          {lastUpdated && (
            <p className="mt-2 text-xs text-slate-500">
              Last updated: {lastUpdated}
            </p>
          )}

          {selectedAircraft && (
            <AircraftCard
              aircraft={selectedAircraft}
              onClose={() => setSelectedId(null)}
            />
          )}

        </div>


        {lastUpdated && (
          <>
            <WeatherCard weather={weather} />

            <ViewingList
              title="Look up now"
              aircraft={currentCandidates}
              onSelect={plane => setSelectedId(plane.id)}
            />

            <ViewingList
              title="Upcoming flyovers"
              aircraft={upcomingCandidates}
              onSelect={plane => setSelectedId(plane.id)}
            />

            <details className="mt-6">
              <summary className="cursor-pointer text-sm text-slate-400">
                Other possible sightings ({possibleCandidates.length})
              </summary>

              <ViewingList
                title="Possible sightings"
                aircraft={possibleCandidates}
                onSelect={plane => setSelectedId(plane.id)}
              />
            </details>
          </>
        )}

        <section className="mt-6 grid grid-cols-3 gap-3">
          {[
            { label: 'Nearby', Icon: Plane },
            { label: 'Candidates', Icon: Eye },
            { label: 'Alerts', Icon: Bell },
          ].map(({ label, Icon }) => (
            <div
              key={label}
              className="rounded-xl border border-slate-800
                bg-slate-900/60 p-4"
            >
              <Icon className="h-5 w-5 text-blue-400" />
              <p className="mt-2 text-2xl font-bold">
                {lastUpdated
                  ? label === 'Nearby'
                    ? aircraft.length
                    : label === 'Candidates'
                      ? currentCandidates.length
                      : '—'
                  : '—'}
              </p>
              <p className="text-xs text-slate-400">{label}</p>
            </div>
          ))}
        </section>

        <section className="mt-6 rounded-xl border
          border-slate-800 p-4">

          <div className="flex items-center gap-3">
            <BatteryCharging className="h-5 w-5 text-green-400" />
            <span className="text-sm">
              No continuous GPS tracking
            </span>
          </div>

          <div className="mt-3 flex items-center gap-3">
            <ShieldCheck className="h-5 w-5 text-green-400" />
            <span className="text-sm">
              Location accessed only on request
            </span>
          </div>
        </section>

        
        <section className="mt-6 rounded-2xl border
          border-slate-800 bg-slate-900/60 p-5">

          <div className="flex items-center gap-2">
            <Bell className="h-5 w-5 text-blue-400" />
            <h2 className="font-semibold">Flight notifications</h2>
          </div>

          <p className="mt-3 text-sm text-slate-400">
            {notificationStatus}
          </p>

          <button
            onClick={activateNotifications}
            className="mt-4 w-full rounded-xl bg-blue-600
              px-4 py-3 font-semibold hover:bg-blue-500"
          >
            Enable notifications
          </button>

          <button
            onClick={testNotification}
            className="mt-3 w-full rounded-xl border
              border-slate-700 px-4 py-3 font-semibold"
          >
            Send test notification
          </button>
        </section>

        <footer className="mt-8 text-center text-xs
          text-slate-500">
          SkyPing v0.1.0 · Development preview
        </footer>

      </div>
    </main>
  )
}

export default App
