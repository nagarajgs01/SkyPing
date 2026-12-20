import time
import asyncio
import httpx

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

CACHE_TTL = 600
CACHE = {}
CACHE_LOCK = asyncio.Lock()


async def fetch_weather(latitude, longitude):
    key = (
        round(latitude, 2),
        round(longitude, 2)
    )

    async with CACHE_LOCK:
        cached = CACHE.get(key)

        if cached:
            age = time.monotonic() - cached["time"]

            if age < CACHE_TTL:
                return cached["data"]

        params = {
            "latitude": key[0],
            "longitude": key[1],
            "current": (
                "temperature_2m,is_day,precipitation,"
                "rain,snowfall,weather_code,cloud_cover,"
                "cloud_cover_low,cloud_cover_mid,"
                "cloud_cover_high"
            ),
            "hourly": "visibility",
            "forecast_days": 1,
            "timezone": "auto"
        }

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(
                WEATHER_URL,
                params=params
            )

            response.raise_for_status()
            raw = response.json()

        current = raw.get("current", {})
        hourly = raw.get("hourly", {})

        visibility_m = None

        current_time = current.get("time")

        if current_time:
            current_hour = current_time[:13] + ":00"
            hourly_times = hourly.get("time", [])
            values = hourly.get("visibility", [])

            if current_hour in hourly_times:
                index = hourly_times.index(current_hour)

                if index < len(values):
                    visibility_m = values[index]

        result = {
            "observer_elevation_m": raw.get("elevation"),
            "temperature_c": current.get("temperature_2m"),
            "is_day": current.get("is_day"),
            "precipitation_mm": current.get("precipitation"),
            "rain_mm": current.get("rain"),
            "snowfall_cm": current.get("snowfall"),
            "weather_code": current.get("weather_code"),
            "cloud_cover": current.get("cloud_cover"),
            "cloud_cover_low": current.get("cloud_cover_low"),
            "cloud_cover_mid": current.get("cloud_cover_mid"),
            "cloud_cover_high": current.get("cloud_cover_high"),
            "visibility_m": visibility_m,
            "observed_time": current_time,
            "source": "Open-Meteo"
        }

        if len(CACHE) >= 200:
            CACHE.clear()

        CACHE[key] = {
            "time": time.monotonic(),
            "data": result
        }

        return result
