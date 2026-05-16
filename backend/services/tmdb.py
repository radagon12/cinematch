import os
from datetime import datetime
from typing import Any

import httpx
from dotenv import load_dotenv


load_dotenv()


class TMDBService:
    BASE_URL = "https://api.themoviedb.org/3"
    API_KEY = os.getenv("TMDB_API_KEY")

    def search_movies(self, query: str) -> list[dict[str, Any]]:
        if not self.API_KEY:
            raise RuntimeError("TMDB_API_KEY is not configured")

        try:
            response = httpx.get(
                f"{self.BASE_URL}/search/movie",
                params={"api_key": self.API_KEY, "query": query},
                timeout=10.0,
            )
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise RuntimeError("Failed to search TMDB movies") from exc

        movies = response.json().get("results", [])
        cleaned_movies = []

        for movie in movies:
            release_date = movie.get("release_date")
            release_year = None
            if release_date:
                try:
                    release_year = datetime.strptime(release_date, "%Y-%m-%d").year
                except ValueError:
                    release_year = None

            cleaned_movies.append(
                {
                    "tmdb_id": movie.get("id"),
                    "title": movie.get("title"),
                    "overview": movie.get("overview"),
                    "genres": None,
                    "poster_path": movie.get("poster_path"),
                    "release_year": release_year,
                    "runtime": None,
                }
            )

        return cleaned_movies

    def get_movie_details(self, tmdb_id: int) -> dict[str, Any]:
        if not self.API_KEY:
            raise RuntimeError("TMDB_API_KEY is not configured")

        try:
            response = httpx.get(
                f"{self.BASE_URL}/movie/{tmdb_id}",
                params={"api_key": self.API_KEY},
                timeout=10.0,
            )
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise RuntimeError("Failed to fetch TMDB movie details") from exc

        movie = response.json()
        release_date = movie.get("release_date")
        release_year = None
        if release_date:
            try:
                release_year = datetime.strptime(release_date, "%Y-%m-%d").year
            except ValueError:
                release_year = None

        genres = movie.get("genres") or []

        return {
            "tmdb_id": movie.get("id"),
            "title": movie.get("title"),
            "overview": movie.get("overview"),
            "genres": ", ".join(genre["name"] for genre in genres if genre.get("name")) or None,
            "poster_path": movie.get("poster_path"),
            "release_year": release_year,
            "runtime": movie.get("runtime"),
        }
