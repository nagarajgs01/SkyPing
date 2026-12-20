import unittest

from app.services.atmosphere import evaluate_atmosphere


class AtmosphereTests(unittest.TestCase):

    def setUp(self):
        self.aircraft = {
            "viewing_event": "overhead_now"
        }

        self.weather = {
            "is_day": 1,
            "cloud_cover": 5,
            "cloud_cover_low": 0,
            "visibility_m": 20000,
            "precipitation_mm": 0,
            "weather_code": 0
        }

    def test_clear_sky(self):
        result = evaluate_atmosphere(
            self.aircraft, self.weather
        )

        self.assertTrue(result["alert_candidate"])
        self.assertEqual(
            result["atmospheric_status"], "favorable"
        )

    def test_overcast(self):
        self.weather["cloud_cover_low"] = 100

        result = evaluate_atmosphere(
            self.aircraft, self.weather
        )

        self.assertFalse(result["alert_candidate"])

    def test_nighttime_overhead(self):
        self.weather["is_day"] = 0

        result = evaluate_atmosphere(
            self.aircraft, self.weather
        )

        self.assertTrue(result["alert_candidate"])
        self.assertEqual(
            result["viewing_mode"], "night_lights"
        )

    def test_missing_weather(self):
        result = evaluate_atmosphere(
            self.aircraft, None
        )

        self.assertFalse(result["weather_evaluated"])
        self.assertFalse(result["alert_candidate"])

    def test_no_geometric_opportunity(self):
        self.aircraft["viewing_event"] = "none"

        result = evaluate_atmosphere(
            self.aircraft, self.weather
        )

        self.assertFalse(result["alert_candidate"])


if __name__ == "__main__":
    unittest.main()
