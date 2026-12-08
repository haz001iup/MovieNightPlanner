from flask import Flask, jsonify, render_template, request
import requests
import random

app = Flask(__name__)

MOVIE_SERVICE = "http://127.0.0.1:5001"
PREFERENCE_SERVICE = "http://127.0.0.1:5002"


# Display the website
@app.route("/")
def home():
    return render_template("index.html")


# Search movies by title
@app.route("/api/movies", methods=["GET"])
def search_movies():
    try:
        response = requests.get(
            MOVIE_SERVICE + "/movies",
            params={"title": request.args.get("title", "")},
            timeout=15
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Movie Service unavailable"}), 503


# Search movies by genre
@app.route("/api/movies/genre", methods=["GET"])
def search_genre():
    try:
        response = requests.get(
            MOVIE_SERVICE + "/movies/genre",
            params={"genre": request.args.get("genre", "")},
            timeout=15
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Movie Service unavailable"}), 503


# Retrieve movie details
@app.route("/api/movies/<int:movie_id>", methods=["GET"])
def movie_details(movie_id):
    try:
        response = requests.get(
            MOVIE_SERVICE + f"/movies/{movie_id}",
            timeout=15
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Movie Service unavailable"}), 503


# Manage user preferences
@app.route("/api/preferences", methods=["GET", "POST", "PUT", "DELETE"])
def preferences():
    try:
        response = requests.request(
            request.method,
            PREFERENCE_SERVICE + "/preferences",
            json=request.get_json(silent=True),
            timeout=10
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Preference Service unavailable"}), 503


# Generate personalized movie recommendations
@app.route("/recommendations", methods=["GET"])
def get_recommendations():
    try:
        response = requests.get(
            PREFERENCE_SERVICE + "/preferences",
            timeout=10
        )

        response.raise_for_status()
        genres = response.json()["genres"]

        if not genres:
            return jsonify({
                "error": "Save your favorite genres first"
            }), 400

        genre = random.choice(genres)

        response = requests.get(
            MOVIE_SERVICE + "/movies/genre",
            params={"genre": genre},
            timeout=15
        )

        response.raise_for_status()
        movies = response.json()

        if not movies:
            return jsonify({"error": "No movies found"}), 404

        return jsonify({
            "selected_genre": genre,
            "recommendation": random.choice(movies)
        })

    except requests.RequestException:
        return jsonify({
            "error": "Unable to retrieve recommendations"
        }), 503


# Start the Recommendation Service
if __name__ == "__main__":
    app.run(port=5003)