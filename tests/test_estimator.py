import unittest

from fastapi.testclient import TestClient

from backend.main import app


class HousePriceEstimatorTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_estimates_with_default_and_location_multiplier(self):
        for location, expected_price in ((None, 1_650_000_000), ("hanoi", 2_145_000_000)):
            with self.subTest(location=location):
                params = {"area": 70, "bedrooms": 2}
                if location is not None:
                    params["location"] = location
                response = self.client.get("/predict", params=params)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json()["location"], location or "other")
                self.assertEqual(response.json()["predicted_price"], expected_price)

    def test_invalid_area_gets_validation_error(self):
        response = self.client.get("/predict", params={"area": "invalid", "bedrooms": 2})
        self.assertEqual(response.status_code, 422)

    def test_form_is_served_on_the_same_origin(self):
        response = self.client.get("/static/house_form.html")
        self.assertEqual(response.status_code, 200)
        self.assertIn('id="house-form"', response.text)
        self.assertIn("fetch(`/predict?", response.text)
