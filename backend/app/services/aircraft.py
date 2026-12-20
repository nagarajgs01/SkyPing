import math
import time
import asyncio
import httpx

BASE_URL = "https://api.adsb.lol/v2"

CACHE_TTL = 15
CACHE = {}
CACHE_LOCK = asyncio.Lock()


async def fetch_aircraft(
    latitude: float,
    longitude: float,
    distance: int = 100
):
    key = (
        round(latitude, 2),
        round(longitude, 2),
        distance
    )

    async with CACHE_LOCK:
        cached = CACHE.get(key)

        if cached and time.monotonic() - cached["time"] < CACHE_TTL:
            return cached["data"]

        url = (
            f"{BASE_URL}/lat/{key[0]}"
            f"/lon/{key[1]}/dist/{distance}"
        )

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(url)
            response.raise_for_status()
            data = response.json()

        aircraft = data.get("ac", [])

        if not isinstance(aircraft, list):
            raise ValueError("Invalid aircraft response")

        if len(CACHE) >= 100:
            CACHE.clear()

        CACHE[key] = {
            "time": time.monotonic(),
            "data": aircraft
        }

        return aircraft


def haversine_distance(lat1, lon1, lat2, lon2):
    radius = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)

    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1)
        * math.cos(phi2)
        * math.sin(delta_lambda / 2) ** 2
    )

    a = min(1.0, max(0.0, a))

    return radius * 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )


def calculate_bearing(lat1, lon1, lat2, lon2):
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_lon = math.radians(lon2 - lon1)

    x = math.sin(delta_lon) * math.cos(phi2)

    y = (
        math.cos(phi1) * math.sin(phi2)
        - math.sin(phi1)
        * math.cos(phi2)
        * math.cos(delta_lon)
    )

    bearing = math.degrees(math.atan2(x, y))

    return (bearing + 360) % 360


def compass_direction(bearing):
    directions = [
        "North",
        "Northeast",
        "East",
        "Southeast",
        "South",
        "Southwest",
        "West",
        "Northwest"
    ]

    index = int((bearing + 22.5) / 45) % 8

    return directions[index]


def normalize_aircraft(aircraft, latitude, longitude):
    lat = aircraft.get("lat")
    lon = aircraft.get("lon")

    if lat is None or lon is None:
        return None

    if aircraft.get("alt_baro") == "ground":
        return None

    position_age = aircraft.get("seen_pos")

    if position_age is None or position_age > 30:
        return None

    altitude = aircraft.get("alt_geom")

    if not isinstance(altitude, (int, float)):
        altitude = aircraft.get("alt_baro")

    if not isinstance(altitude, (int, float)):
        return None

    distance = haversine_distance(
        latitude,
        longitude,
        lat,
        lon
    )

    bearing = calculate_bearing(
        latitude,
        longitude,
        lat,
        lon
    )

    return {
        "id": aircraft.get("hex"),
        "flight": (aircraft.get("flight") or "").strip(),
        "registration": aircraft.get("r"),
        "aircraft_type": aircraft.get("t"),
        "description": aircraft.get("desc"),
        "latitude": lat,
        "longitude": lon,
        "altitude_ft": altitude,
        "ground_speed_kt": aircraft.get("gs"),
        "track": aircraft.get("track"),
        "vertical_speed_fpm": aircraft.get("baro_rate"),
        "distance_km": round(distance, 2),
        "bearing": round(bearing, 2),
        "direction": compass_direction(bearing),
        "position_age_seconds": position_age
    }
