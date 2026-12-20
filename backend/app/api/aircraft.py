import httpx

from fastapi import APIRouter, Query, HTTPException

from app.services.aircraft import (
    fetch_aircraft,
    normalize_aircraft
)

router = APIRouter(
    prefix="/aircraft",
    tags=["Aircraft"]
)


@router.get("/nearby")
async def nearby_aircraft(
    latitude: float = Query(ge=-90, le=90),
    longitude: float = Query(ge=-180, le=180)
):
    try:
        raw_aircraft = await fetch_aircraft(
            latitude,
            longitude
        )

        aircraft = []

        for item in raw_aircraft:
            normalized = normalize_aircraft(
                item,
                latitude,
                longitude
            )

            if normalized is not None:
                aircraft.append(normalized)

        aircraft.sort(
            key=lambda item: item["distance_km"]
        )

        return {
            "source": "ADSB.lol",
            "total": len(aircraft),
            "aircraft": aircraft
        }

    except (httpx.HTTPError, ValueError):
        raise HTTPException(
            status_code=502,
            detail="Aircraft data provider unavailable."
        )
