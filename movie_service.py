from flask import Flask, request, jsonify
from dotenv import load_dotenv
from datetime import date
import requests
import os

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

GENRES = {
    "action": 28,
    "adventure": 12,
    "animation": 16,
    "comedy": 35,
    "crime": 80,
    "documentary": 99,
    "drama": 18,
    "family": 10751,
    "fantasy": 14,
    "history": 36,
    "horror": 27,
    "music": 10402,
    "mystery": 9648,
    "romance": 10749,
    "science fiction": 878,
    "thriller": 53,
    "war": 10752,
    "western": 37
}


# Search movies by title
@app.route("/movies", methods=["GET"])
def search_movies():
    title = request.args.get("title", "").strip()

    if not title:
        return jsonify({"error": "Enter a movie title"}), 400

    try:
        response = requests.get(
            BASE_URL + "/search/movie",
            params={
                "api_key": API_KEY,
                "query": title
            },
            timeout=10
        )

        response.raise_for_status()
        results = response.json()["results"]

        movies = []

        for movie in results[:10]:
            movies.append({
                "id": movie["id"],
                "title": movie["title"],
                "release_date": movie.get("release_date", ""),
                "overview": movie["overview"],
                "rating": movie["vote_average"],
                "genre_ids": movie["genre_ids"]
            })

        if not movies:
            return jsonify({"error": "No movies found"}), 404

        return jsonify(movies)

    except requests.RequestException:
        return jsonify({"error": "Movie API unavailable"}), 502


# Search movies by genre
@app.route("/movies/genre", methods=["GET"])
def search_by_genre():
    genre = request.args.get("genre", "").lower().strip()

    if genre not in GENRES:
        return jsonify({"error": "Invalid genre"}), 400

    try:
        response = requests.get(
            BASE_URL + "/discover/movie",
            params={
                "api_key": API_KEY,
                "with_genres": GENRES[genre],
                "sort_by": "popularity.desc",
                "primary_release_date.lte": date.today().isoformat()
            },
            timeout=10
        )

        response.raise_for_status()
        results = response.json()["results"]

        movies = []

        for movie in results[:10]:
            movies.append({
                "id": movie["id"],
                "title": movie["title"],
                "release_date": movie.get("release_date", ""),
                "overview": movie["overview"],
                "rating": movie["vote_average"],
                "genre_ids": movie["genre_ids"]
            })

        return jsonify(movies)

    except requests.RequestException:
        return jsonify({"error": "Movie API unavailable"}), 502


# Retrieve details for a specific movie
@app.route("/movies/<int:movie_id>", methods=["GET"])
def movie_details(movie_id):
    try:
        response = requests.get(
            BASE_URL + f"/movie/{movie_id}",
            params={"api_key": API_KEY},
            timeout=10
        )

        if response.status_code == 404:
            return jsonify({"error": "Movie not found"}), 404

        response.raise_for_status()
        movie = response.json()

        return jsonify({
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie["overview"],
            "release_date": movie["release_date"],
            "rating": movie["vote_average"],
            "runtime": movie["runtime"],
            "genres": [
                genre["name"] for genre in movie["genres"]
            ]
        })

    except requests.RequestException:
        return jsonify({"error": "Movie API unavailable"}), 502


# Start the Movie Service
if __name__ == "__main__":
    app.run(port=5001)