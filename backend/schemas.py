from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from models import WatchStatus


class MovieBase(BaseModel):
    tmdb_id: int
    title: str
    overview: str | None = None
    genres: str | None = None
    poster_path: str | None = None
    release_year: int | None = None
    runtime: int | None = None


class MovieCreate(MovieBase):
    pass


class MovieResponse(MovieBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class WatchlistCreate(BaseModel):
    tmdb_id: int
    status: WatchStatus


class WatchlistResponse(BaseModel):
    id: int
    movie_id: int
    status: WatchStatus
    added_at: datetime

    model_config = ConfigDict(from_attributes=True)


class RatingCreate(BaseModel):
    tmdb_id: int
    score: int = Field(..., ge=1, le=5)


class RatingResponse(BaseModel):
    id: int
    movie_id: int
    score: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
