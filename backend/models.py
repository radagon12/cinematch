import enum
from datetime import datetime

from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from database import Base


class WatchStatus(str, enum.Enum):
    WANT_TO_WATCH = "WANT_TO_WATCH"
    WATCHED = "WATCHED"


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    tmdb_id = Column(Integer, unique=True, index=True, nullable=False)
    title = Column(String, nullable=False)
    overview = Column(Text)
    genres = Column(String)
    poster_path = Column(String)
    release_year = Column(Integer)
    runtime = Column(Integer)

    watchlist_entries = relationship("WatchlistEntry", back_populates="movie")
    ratings = relationship("Rating", back_populates="movie")


class WatchlistEntry(Base):
    __tablename__ = "watchlist_entries"

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    status = Column(Enum(WatchStatus), nullable=False)
    added_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    movie = relationship("Movie", back_populates="watchlist_entries")


class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    score = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    movie = relationship("Movie", back_populates="ratings")
