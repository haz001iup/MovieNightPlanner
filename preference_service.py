
from flask import Flask, request, jsonify
import json
from pathlib import Path

app = Flask(__name__)

FILE = Path(__file__).parent / "preferences.json"


# Load saved preferences
def load_preferences():
    if FILE.exists():
        with open(FILE, "r") as file:
            return json.load(file)

    return {"genres": []}


# Save preferences to a JSON file
def save_preferences(preferences):
    with open(FILE, "w") as file:
        json.dump(preferences, file, indent=4)


# Retrieve preferences
@app.route("/preferences", methods=["GET"])
def get_preferences():
    return jsonify(load_preferences())


# Create or update preferences
@app.route("/preferences", methods=["POST", "PUT"])
def update_preferences():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data required"}), 400

    genres = data.get("genres")

    if not isinstance(genres, list):
        return jsonify({"error": "Provide a list of genres"}), 400

    if not all(isinstance(genre, str) and genre.strip()
               for genre in genres):
        return jsonify({"error": "Invalid genre format"}), 400

    preferences = {
        "genres": [genre.lower().strip() for genre in genres]
    }

    save_preferences(preferences)

    return jsonify({
        "message": "Preferences saved",
        "preferences": preferences
    })


# Delete preferences
@app.route("/preferences", methods=["DELETE"])
def delete_preferences():
    save_preferences({"genres": []})

    return jsonify({"message": "Preferences deleted"})


# Start the Preference Service
if __name__ == "__main__":
    app.run(port=5002)
