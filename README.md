# Movie Night Planner

**Developer:** Hunter Zaphyr  
**Course:** COSC 319 – Software Engineering Concepts

## Project Overview

Movie Night Planner is a web-based application that allows users to search for movies, browse movies by genre, save their favorite genres, and receive personalized movie recommendations.

The application uses a microservice architecture and retrieves real movie information from The Movie Database (TMDB) API.

## Features

- Search for movies by title.
- Browse movies by genre.
- Save, update, and delete favorite genres.
- Receive personalized movie recommendations.
- View movie descriptions, ratings, and release dates.
- Store user preferences in a JSON file.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON
- REST APIs
- TMDB API

## Architecture

The application consists of three microservices:

| Service | Port | Purpose |
|---|---|---|
| Movie Service | 5001 | Retrieves movie information from TMDB. |
| Preference Service | 5002 | Manages and stores user preferences. |
| Recommendation Service | 5003 | Generates recommendations and hosts the website. |

The microservices communicate using HTTP requests and JSON responses.

## Installation and Setup

1. Install Python 3.
2. Open a terminal in the MovieNightPlanner project folder.
3. Install the required dependencies:

   `pip install -r requirements.txt`

4. Obtain an API key from https://www.themoviedb.org/.
5. Create a `.env` file using `.env.example` as a template.
6. Replace `your_api_key_here` with your TMDB API key.

## Running the Application

Run the following command:

`python run.py`

Open the following address in a web browser:

http://127.0.0.1:5003/

All three microservices will start automatically.

To stop the application, press Ctrl+C in the terminal.

## API Endpoints

| Method | Endpoint | Port |
|---|---|---|
| GET | /movies?title=Interstellar | 5001 |
| GET | /movies/genre?genre=action | 5001 |
| GET | /preferences | 5002 |
| POST | /preferences | 5002 |
| PUT | /preferences | 5002 |
| DELETE | /preferences | 5002 |
| GET | /recommendations | 5003 |

## Testing

The project includes automated unit tests and integration tests to verify the functionality of the microservices.

### Unit Tests

Run the unit tests using:

`python -m unittest test_services -v`

These tests check movie searching, preference management, and recommendation functionality.

**Results: 10 tests passed.**

### Integration Tests

First, start the application:

`python run.py`

Open a second terminal in the project folder and run:

`python -m unittest test_integration -v`

These tests check movie searching, movie details, and the recommendation workflow across the running services.

**Results: 3 tests passed.**

**Total: 13 automated tests passed.**

## Data Storage

User preferences are stored locally in `preferences.json`. Preferences remain saved after the application is restarted.

## Current Limitations

- The application supports one local user.
- An internet connection and a valid TMDB API key are required to retrieve movie information.
- Recommendations are randomly selected based on saved favorite genres.
- The application is designed for local use.

## Acknowledgments

Movie information is provided by The Movie Database (TMDB) API.