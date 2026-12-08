import unittest
import requests


class TestIntegration(unittest.TestCase):

    BASE_URL = "http://127.0.0.1:5003"

    def test_movie_search(self):
        response = requests.get(
            self.BASE_URL + "/api/movies",
            params={"title": "Interstellar"},
            timeout=20
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(len(response.json()) > 0)

    def test_movie_details(self):
        response = requests.get(
            self.BASE_URL + "/api/movies/157336",
            timeout=20
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "Interstellar")

    def test_recommendation_workflow(self):
        url = self.BASE_URL + "/api/preferences"

        original = requests.get(url, timeout=15)
        original.raise_for_status()

        saved_preferences = original.json()

        try:
            response = requests.put(
                url,
                json={"genres": ["action"]},
                timeout=15
            )

            self.assertEqual(response.status_code, 200)

            response = requests.get(
                self.BASE_URL + "/recommendations",
                timeout=40
            )

            self.assertEqual(response.status_code, 200)
            self.assertEqual(
                response.json()["selected_genre"], "action"
            )
            self.assertIn("recommendation", response.json())

        finally:
            requests.put(
                url,
                json=saved_preferences,
                timeout=15
            ).raise_for_status()


if __name__ == "__main__":
    unittest.main()