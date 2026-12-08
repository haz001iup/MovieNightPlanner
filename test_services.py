import unittest
from unittest.mock import patch, Mock
from pathlib import Path
from tempfile import TemporaryDirectory

import movie_service
import preference_service
import recommendation_service


class TestMovieService(unittest.TestCase):

    def setUp(self):
        self.client = movie_service.app.test_client()

    def test_missing_title(self):
        response = self.client.get("/movies")
        self.assertEqual(response.status_code, 400)

    def test_invalid_genre(self):
        response = self.client.get("/movies/genre?genre=invalid")
        self.assertEqual(response.status_code, 400)

    @patch("movie_service.requests.get")
    def test_movie_search(self, mock_get):
        mock_get.return_value.json.return_value = {
            "results": [{
                "id": 157336,
                "title": "Interstellar",
                "release_date": "2014-11-04",
                "overview": "A space adventure.",
                "vote_average": 8.5,
                "genre_ids": [878]
            }]
        }

        response = self.client.get("/movies?title=Interstellar")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json[0]["title"], "Interstellar")


class TestPreferenceService(unittest.TestCase):

    def setUp(self):
        self.client = preference_service.app.test_client()

        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.file_patch = patch.object(
            preference_service,
            "FILE",
            Path(self.temp.name) / "preferences.json"
        )

        self.file_patch.start()
        self.addCleanup(self.file_patch.stop)

    def test_get_preferences(self):
        response = self.client.get("/preferences")
        self.assertEqual(response.status_code, 200)

    def test_save_preferences(self):
        response = self.client.post(
            "/preferences",
            json={"genres": ["action"]}
        )

        self.assertEqual(response.status_code, 200)

        saved = self.client.get("/preferences")
        self.assertEqual(saved.json["genres"], ["action"])

    def test_update_preferences(self):
        response = self.client.put(
            "/preferences",
            json={"genres": ["comedy"]}
        )

        self.assertEqual(response.status_code, 200)

        saved = self.client.get("/preferences")
        self.assertEqual(saved.json["genres"], ["comedy"])

    def test_delete_preferences(self):
        self.client.post(
            "/preferences",
            json={"genres": ["action"]}
        )

        response = self.client.delete("/preferences")
        self.assertEqual(response.status_code, 200)

        saved = self.client.get("/preferences")
        self.assertEqual(saved.json["genres"], [])

    def test_invalid_preferences(self):
        response = self.client.post(
            "/preferences",
            json={"genres": "action"}
        )

        self.assertEqual(response.status_code, 400)


class TestRecommendationService(unittest.TestCase):

    def setUp(self):
        self.client = recommendation_service.app.test_client()

    @patch("recommendation_service.requests.get")
    def test_no_preferences(self, mock_get):
        mock_get.return_value.json.return_value = {
            "genres": []
        }

        response = self.client.get("/recommendations")
        self.assertEqual(response.status_code, 400)

    @patch("recommendation_service.requests.get")
    def test_recommendation(self, mock_get):
        preferences = Mock()
        preferences.json.return_value = {
            "genres": ["action"]
        }

        movies = Mock()
        movies.json.return_value = [
            {"id": 1, "title": "Test Movie"}
        ]

        mock_get.side_effect = [preferences, movies]

        response = self.client.get("/recommendations")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["selected_genre"], "action")
        self.assertEqual(
            response.json["recommendation"]["title"],
            "Test Movie"
        )


if __name__ == "__main__":
    unittest.main()