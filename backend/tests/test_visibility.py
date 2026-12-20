import unittest

from app.services.visibility import (
    calculate_geometry,
    evaluate_visibility
)


class VisibilityTests(unittest.TestCase):

    def test_directly_overhead_geometry(self):
        distance, elevation = calculate_geometry(
            0, 40000, 0
        )

        self.assertAlmostEqual(distance, 12192, places=2)
        self.assertAlmostEqual(elevation, 90, places=2)

    def test_high_altitude_overhead(self):
        plane = {
            "aircraft_type": "B738",
            "distance_km": 0.1,
            "altitude_ft": 40000,
            "bearing": 90,
            "track": 90,
            "ground_speed_kt": 450
        }

        result = evaluate_visibility(plane)

        self.assertTrue(result["overhead_now"])

        self.assertEqual(
            result["viewing_event"],
            "overhead_now"
        )

    def test_approaching_overhead(self):
        plane = {
            "aircraft_type": "B77W",
            "distance_km": 20,
            "altitude_ft": 35000,
            "bearing": 90,
            "track": 270,
            "ground_speed_kt": 450
        }

        result = evaluate_visibility(plane)

        self.assertTrue(result["overhead_soon"])

        self.assertAlmostEqual(
            result["prediction"]["closest_approach_km"],
            0,
            places=2
        )

    def test_departing_aircraft(self):
        plane = {
            "aircraft_type": "B738",
            "distance_km": 20,
            "altitude_ft": 35000,
            "bearing": 90,
            "track": 90,
            "ground_speed_kt": 450
        }

        result = evaluate_visibility(plane)

        self.assertFalse(result["overhead_soon"])
        self.assertFalse(result["prediction"]["approaching"])

    def test_low_elevation_large_aircraft(self):
        plane = {
            "aircraft_type": "A388",
            "distance_km": 20,
            "altitude_ft": 5000,
            "bearing": 90,
            "track": 0,
            "ground_speed_kt": 180
        }

        result = evaluate_visibility(plane)

        self.assertFalse(result["overhead_now"])

        self.assertEqual(
            result["visibility_status"],
            "strong_candidate"
        )

    def test_below_horizon(self):
        _, elevation = calculate_geometry(
            200, 1000, 0
        )

        self.assertLess(elevation, 0)

    def test_unknown_aircraft_overhead(self):
        plane = {
            "aircraft_type": "UNKNOWN",
            "distance_km": 0.1,
            "altitude_ft": 10000,
            "bearing": 0
        }

        result = evaluate_visibility(plane)

        self.assertTrue(result["overhead_now"])


if __name__ == "__main__":
    unittest.main()
