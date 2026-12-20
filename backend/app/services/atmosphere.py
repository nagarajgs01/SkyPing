def evaluate_atmosphere(aircraft, weather):
    result = {
        "weather_evaluated": False,
        "atmospheric_status": "unknown",
        "atmospheric_reasons": [],
        "viewing_mode": "unknown",
        "alert_candidate": False
    }

    if not weather:
        result["atmospheric_reasons"].append(
            "Weather data unavailable."
        )
        return result

    result["weather_evaluated"] = True

    is_day = weather.get("is_day")
    clouds = weather.get("cloud_cover")
    low_clouds = weather.get("cloud_cover_low")
    visibility = weather.get("visibility_m")
    precipitation = weather.get("precipitation_mm")
    weather_code = weather.get("weather_code")

    event = aircraft.get("viewing_event", "none")

    geometric_candidate = event in {
        "overhead_now",
        "overhead_soon",
        "viewing_candidate_now",
        "upcoming_flyby",
        "possible_viewing"
    }

    result["viewing_mode"] = (
        "daylight" if is_day == 1
        else "night_lights" if is_day == 0
        else "unknown"
    )

    unfavorable = []
    uncertain = []

    if weather_code in (45, 48):
        unfavorable.append("Fog reported.")

    if weather_code in (95, 96, 99):
        unfavorable.append("Thunderstorm conditions.")

    if precipitation is not None and precipitation >= 2:
        unfavorable.append("Significant precipitation.")

    if low_clouds is not None and low_clouds >= 90:
        unfavorable.append("Extensive low cloud coverage.")

    elif clouds is not None and clouds >= 90:
        uncertain.append("Extensive cloud coverage.")

    elif clouds is not None and clouds >= 40:
        uncertain.append("Partial cloud obstruction possible.")

    if visibility is not None and visibility < 1000:
        unfavorable.append("Poor surface visibility.")

    elif visibility is not None and visibility < 5000:
        uncertain.append("Reduced surface visibility.")

    if clouds is None or visibility is None:
        uncertain.append("Incomplete weather information.")

    if is_day == 0:
        uncertain.append(
            "Nighttime detection depends on aircraft lights."
        )

    elif is_day is None:
        uncertain.append("Lighting conditions unavailable.")

    if unfavorable:
        result["atmospheric_status"] = "unfavorable"
        result["atmospheric_reasons"] = unfavorable + uncertain

    elif uncertain:
        result["atmospheric_status"] = "uncertain"
        result["atmospheric_reasons"] = uncertain

    else:
        result["atmospheric_status"] = "favorable"
        result["atmospheric_reasons"] = [
            "Generally favorable local weather."
        ]

    result["alert_candidate"] = (
        geometric_candidate
        and result["atmospheric_status"] != "unfavorable"
    )

    return result
