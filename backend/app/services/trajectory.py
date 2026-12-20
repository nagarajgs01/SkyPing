import math

KNOTS_TO_MPS = 0.514444
PREDICTION_SECONDS = 300


def predict_closest_approach(aircraft):
    speed = aircraft.get("ground_speed_kt")
    track = aircraft.get("track")

    if speed is None or track is None or speed <= 0:
        return None

    distance = aircraft["distance_km"] * 1000
    bearing = math.radians(aircraft["bearing"])
    heading = math.radians(track)

    # Aircraft position relative to observer
    east = distance * math.sin(bearing)
    north = distance * math.cos(bearing)

    speed_mps = speed * KNOTS_TO_MPS

    velocity_east = speed_mps * math.sin(heading)
    velocity_north = speed_mps * math.cos(heading)

    dot_product = (
        east * velocity_east
        + north * velocity_north
    )

    velocity_squared = (
        velocity_east ** 2
        + velocity_north ** 2
    )

    raw_time = -dot_product / velocity_squared

    closest_time = max(
        0,
        min(raw_time, PREDICTION_SECONDS)
    )

    future_east = east + velocity_east * closest_time
    future_north = north + velocity_north * closest_time

    closest_distance = math.hypot(
        future_east,
        future_north
    )

    vertical_speed = aircraft.get("vertical_speed_fpm") or 0

    predicted_altitude = (
        aircraft["altitude_ft"]
        + vertical_speed * closest_time / 60
    )

    future_bearing = (
        math.degrees(
            math.atan2(future_east, future_north)
        ) + 360
    ) % 360

    return {
        "approaching": raw_time > 0,
        "closest_approach_seconds": round(closest_time),
        "closest_approach_km": round(
            closest_distance / 1000, 3
        ),
        "closest_approach_within_horizon": (
            0 <= raw_time <= PREDICTION_SECONDS
        ),
        "predicted_altitude_ft": round(predicted_altitude),
        "predicted_bearing": round(future_bearing, 2),
        "prediction_horizon_seconds": PREDICTION_SECONDS
    }
