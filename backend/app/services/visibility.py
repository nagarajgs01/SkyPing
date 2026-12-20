import math

from app.services.aircraft_specs import get_aircraft_specs
from app.services.trajectory import predict_closest_approach

EARTH_RADIUS_M = 6371000
FEET_TO_METERS = 0.3048


def calculate_geometry(
    horizontal_distance_km,
    aircraft_altitude_ft,
    observer_elevation_m=0
):
    surface_distance = horizontal_distance_km * 1000

    aircraft_radius = (
        EARTH_RADIUS_M
        + aircraft_altitude_ft * FEET_TO_METERS
    )

    observer_radius = (
        EARTH_RADIUS_M + observer_elevation_m
    )

    central_angle = surface_distance / EARTH_RADIUS_M

    horizontal = aircraft_radius * math.sin(central_angle)

    vertical = (
        aircraft_radius * math.cos(central_angle)
        - observer_radius
    )

    slant_distance = math.hypot(horizontal, vertical)

    elevation = math.degrees(
        math.atan2(vertical, horizontal)
    )

    return slant_distance, elevation


def angular_size_arcmin(size_m, distance_m):
    if size_m is None:
        return None

    return math.degrees(
        2 * math.atan(
            size_m / (2 * max(distance_m, 1))
        )
    ) * 60


def classify_geometry(elevation, angular_size):
    if elevation <= 0:
        return "unlikely"

    if angular_size is None:
        return "unknown"

    # Experimental apparent-size thresholds.
    # These are not calibrated visibility probabilities.
    if angular_size >= 5:
        return "strong_candidate"

    if angular_size >= 1:
        return "possible"

    return "unlikely"


def evaluate_visibility(
    aircraft,
    observer_elevation_m=0
):
    specs = get_aircraft_specs(
        aircraft.get("aircraft_type")
    )

    size = (
        max(specs["wingspan_m"], specs["length_m"])
        if specs else None
    )

    slant_distance, elevation = calculate_geometry(
        aircraft["distance_km"],
        aircraft["altitude_ft"],
        observer_elevation_m
    )

    angular_size = angular_size_arcmin(
        size, slant_distance
    )

    status = classify_geometry(
        elevation, angular_size
    )

    # Overhead is an independent viewing opportunity.
    # It does not depend on the slant-distance threshold.
    overhead_now = elevation >= 70

    prediction = predict_closest_approach(aircraft)

    overhead_soon = False
    predicted_elevation = None
    predicted_angular_size = None
    upcoming_candidate = False

    if prediction and prediction["approaching"]:
        future_distance, predicted_elevation = (
            calculate_geometry(
                prediction["closest_approach_km"],
                prediction["predicted_altitude_ft"],
                observer_elevation_m
            )
        )

        predicted_angular_size = angular_size_arcmin(
            size, future_distance
        )

        overhead_soon = predicted_elevation >= 70

        future_status = classify_geometry(
            predicted_elevation,
            predicted_angular_size
        )

        upcoming_candidate = (
            future_status == "strong_candidate"
            or overhead_soon
        )

    if overhead_now:
        viewing_event = "overhead_now"

    elif overhead_soon:
        viewing_event = "overhead_soon"

    elif status == "strong_candidate":
        viewing_event = "viewing_candidate_now"

    elif upcoming_candidate:
        viewing_event = "upcoming_flyby"

    elif status == "possible":
        viewing_event = "possible_viewing"

    else:
        viewing_event = "none"

    reasons = {
        "overhead_now": "Aircraft is high in your sky.",
        "overhead_soon": "Aircraft may pass high above you.",
        "viewing_candidate_now": "Favorable apparent size.",
        "upcoming_flyby": "Viewing conditions may improve.",
        "possible_viewing": "Potential naked-eye detection.",
        "none": "No strong geometric viewing opportunity."
    }

    return {
        "aircraft_name": specs["name"] if specs else None,
        "slant_distance_km": round(slant_distance / 1000, 2),
        "elevation_deg": round(elevation, 2),
        "angular_size_arcmin": (
            round(angular_size, 2)
            if angular_size is not None else None
        ),
        "visibility_status": status,
        "visibility_reason": reasons[viewing_event],
        "viewing_event": viewing_event,
        "overhead_now": overhead_now,
        "overhead_soon": overhead_soon,
        "upcoming_candidate": upcoming_candidate,
        "predicted_elevation_deg": (
            round(predicted_elevation, 2)
            if predicted_elevation is not None else None
        ),
        "predicted_angular_size_arcmin": (
            round(predicted_angular_size, 2)
            if predicted_angular_size is not None else None
        ),
        "prediction": prediction,
        "weather_evaluated": False
    }
