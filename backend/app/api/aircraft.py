import asyncio
import httpx

from fastapi import APIRouter, Query, HTTPException

from app.services.aircraft import (
    fetch_aircraft,
    normalize_aircraft
)

from app.services.visibility import evaluate_visibility
from app.services.weather import fetch_weather
from app.services.atmosphere import evaluate_atmosphere

router = APIRouter(
    prefix="/aircraft",
    tags=["Aircraft"]
)


@router.get("/nearby")
async def nearby_aircraft(
    latitude: float = Query(ge=-90, le=90),
    longitude: float = Query(ge=-180, le=180),
    observer_elevation_m: float | None = Query(
        default=None,
        ge=-500,
        le=9000
    )
):
    raw_aircraft, weather = await asyncio.gather(
        fetch_aircraft(latitude, longitude),
        fetch_weather(latitude, longitude),
        return_exceptions=True
    )

    if isinstance(raw_aircraft, Exception):
        raise HTTPException(
            status_code=502,
            detail="Aircraft data provider unavailable."
        )

    if isinstance(weather, Exception):
        weather = None

    elevation_source = "user"

    if observer_elevation_m is None:
        elevation_source = "weather_terrain_estimate"

        observer_elevation_m = (
            weather.get("observer_elevation_m")
            if weather else None
        )

    if observer_elevation_m is None:
        observer_elevation_m = 0
        elevation_source = "sea_level_fallback"

    aircraft = []

    for item in raw_aircraft:
        plane = normalize_aircraft(
            item,
            latitude,
            longitude
        )

        if plane is None:
            continue

        plane.update(
            evaluate_visibility(
                plane,
                observer_elevation_m
            )
        )

        plane.update(
            evaluate_atmosphere(plane, weather)
        )

        aircraft.append(plane)

    priority = {
        "overhead_now": 0,
        "viewing_candidate_now": 1,
        "overhead_soon": 2,
        "upcoming_flyby": 3,
        "possible_viewing": 4,
        "none": 5
    }

    aircraft.sort(
        key=lambda plane: (
            not plane["alert_candidate"],
            priority[plane["viewing_event"]],
            plane["distance_km"]
        )
    )

    return {
        "source": "ADSB.lol",
        "total": len(aircraft),
        "strong_candidates": sum(
            p["visibility_status"] == "strong_candidate"
            for p in aircraft
        ),
        "possible_candidates": sum(
            p["visibility_status"] == "possible"
            for p in aircraft
        ),
        "overhead_now": sum(
            p["overhead_now"] for p in aircraft
        ),
        "overhead_soon": sum(
            p["overhead_soon"] for p in aircraft
        ),
        "upcoming_candidates": sum(
            p["upcoming_candidate"] for p in aircraft
        ),
        "alert_candidates": sum(
            p["alert_candidate"] for p in aircraft
        ),
        "visibility_model": "geometry-weather-v3",
        "weather_evaluated": weather is not None,
        "weather": weather,
        "observer_elevation_m": observer_elevation_m,
        "elevation_source": elevation_source,
        "aircraft": aircraft
    }
