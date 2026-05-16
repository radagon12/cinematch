# Moviephile / Cinematch

Context reference for the current Cinematch project state.

## Project Structure

```text
cinematch/
  backend/
    main.py
    database.py
    models.py
    schemas.py
    requirements.txt
    .env.example
    routers/
      movies.py
      watchlist.py
      ratings.py
    services/
      tmdb.py
  frontend/
    src/
      components/
      pages/
      services/
```

## Backend

The backend is a FastAPI application using SQLAlchemy, Pydantic v2, PostgreSQL, and TMDB.

### Current Files

- `main.py`: initializes the FastAPI app, adds CORS for `http://localhost:3000`, includes the movie, watchlist, and ratings routers, and exposes `GET /health`.
- `database.py`: loads environment variables, configures the SQLAlchemy engine/session, and exposes `get_db()`.
- `models.py`: defines SQLAlchemy models for movies, watchlist entries, and ratings.
- `schemas.py`: defines Pydantic v2 request/response schemas.
- `services/tmdb.py`: defines `TMDBService` for TMDB movie search and movie detail lookup.
- `routers/movies.py`, `routers/watchlist.py`, `routers/ratings.py`: placeholder router files. They are currently empty.

### Environment Variables

Create `cinematch/backend/.env` from `cinematch/backend/.env.example`:

```env
DATABASE_URL=
TMDB_API_KEY=
```

### Backend Dependencies

Defined in `cinematch/backend/requirements.txt`:

- FastAPI
- Uvicorn
- SQLAlchemy
- psycopg2-binary
- python-dotenv
- Pydantic v2
- httpx

### Data Models

`Movie`

- `id`
- `tmdb_id`
- `title`
- `overview`
- `genres`
- `poster_path`
- `release_year`
- `runtime`

`WatchlistEntry`

- `id`
- `movie_id`
- `status`
- `added_at`

Statuses:

- `WANT_TO_WATCH`
- `WATCHED`

`Rating`

- `id`
- `movie_id`
- `score`
- `created_at`

### Pydantic Schemas

Movie schemas:

- `MovieBase`
- `MovieCreate`
- `MovieResponse`

Watchlist schemas:

- `WatchlistCreate`: accepts `tmdb_id` and `status`
- `WatchlistResponse`

Rating schemas:

- `RatingCreate`: accepts `tmdb_id` and `score` from 1 to 5
- `RatingResponse`

### TMDB Service

`TMDBService` has two methods:

- `search_movies(query: str)`
- `get_movie_details(tmdb_id: int)`

Both return normalized movie dictionaries with:

- `tmdb_id`
- `title`
- `overview`
- `genres`
- `poster_path`
- `release_year`
- `runtime`

### Backend Run Command

From `cinematch/backend`:

```bash
uvicorn main:app --reload
```

Health check:

```text
GET /health
```

Expected response:

```json
{"status": "ok"}
```

### Backend Notes / Next Steps

- Router files still need to define `router` objects before the app can fully start.
- No route handlers or service-layer database logic have been written yet.
- No migrations or table creation script has been added yet.
- `main.py` already attempts to include `movies.router`, `watchlist.router`, and `ratings.router`.

## Frontend

The frontend directory exists but has not been scaffolded with a package manager or framework yet.

### Current Frontend Structure

```text
cinematch/frontend/
  src/
    components/
    pages/
    services/
```

### Intended Frontend Role

The frontend is expected to consume the FastAPI backend and likely support:

- Searching movies through TMDB-backed backend routes.
- Viewing movie details.
- Adding movies to a watchlist.
- Updating watchlist status.
- Rating movies from 1 to 5.

### Frontend Notes / Next Steps

- Choose and scaffold a frontend framework, such as React with Vite or Next.js.
- Add API client helpers under `src/services`.
- Add reusable UI components under `src/components`.
- Add page-level views under `src/pages`.
- Configure frontend dev server to run on `http://localhost:3000`, matching the backend CORS configuration.

## Current Implementation Boundary

Implemented so far:

- Backend SQLAlchemy models.
- Backend Pydantic v2 schemas.
- TMDB service class.
- FastAPI app initialization.
- CORS setup.
- Basic health endpoint.

Not implemented yet:

- Backend routers.
- CRUD/database service functions.
- Frontend application scaffold.
- Frontend UI.
- Tests.
- Database migrations.
