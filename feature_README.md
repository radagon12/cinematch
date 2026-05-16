# 🎬 CineMatch — AI-Powered Movie Watchlist Curator

A full-stack movie watchlist app that learns your taste over time and recommends movies based on your mood, preferences, and watch history.

**Stack:** React · FastAPI · PostgreSQL · pgvector · TMDB API

---

## ✅ Current Features

- Search movies via TMDB
- Add movies to watchlist with status (Want to Watch / Watched)
- Rate watched movies (1–5 stars)
- Mood-based natural language search ("something dark and psychological, under 2 hours")
- Taste profile that evolves with your ratings
- "Should I watch this?" match score against your taste profile
- Recommendations tab based on your taste vector

---

## 🗺️ Roadmap

### 🔐 Auth & User Management
- [ ] User registration and login (JWT-based)
- [ ] Google OAuth sign-in
- [ ] User profile page with watch stats
- [ ] Multiple watchlists per user (e.g. "Date Night", "Solo Watch")

### 🎯 Recommendations
- [ ] "Because you liked X" explainable recommendations
- [ ] Mood board — pick a vibe visually, get matched movies
- [ ] Director / actor affinity — detect patterns in what you watch
- [ ] Genre fatigue detection — avoid over-recommending the same genre
- [ ] Cold start handling — onboarding quiz for new users with no ratings
- [ ] Collaborative filtering — "People with similar taste also loved..."
- [ ] Seasonal recommendations (e.g. horror in October, feel-good in December)

### 🔍 Discovery
- [ ] "Hidden gem" finder — high-rated but low-popularity movies matching your taste
- [ ] Decade explorer — browse by era with taste-matched suggestions
- [ ] Streaming availability filter (Netflix, Prime, etc.) via JustWatch API
- [ ] "Watch tonight" quick pick — single best recommendation right now
- [ ] Similar movies — semantic similarity, not just TMDB's basic recommendation

### 📊 Stats & Insights
- [ ] Personal watch stats dashboard (genres watched, average rating, watch pace)
- [ ] Yearly wrapped — top movies, genres, directors of your year
- [ ] Rating distribution chart
- [ ] "You tend to overrate thrillers" — bias detection in ratings
- [ ] Watch streak tracker

### 👥 Social
- [ ] Share watchlist via public link
- [ ] Friend system — see what friends are watching
- [ ] "Watch together" — sync a shared watchlist for a group
- [ ] Movie clash — compare taste profiles with a friend, find movies you'd both enjoy
- [ ] Reviews — write short personal notes on watched movies

### 🔔 Notifications & Automation
- [ ] Weekly digest email — top recommendations for the week
- [ ] New release alerts for directors/actors you love
- [ ] "You haven't watched anything in 2 weeks" nudge
- [ ] Reminder to watch movies added long ago that are still unwatched

### 🧠 Advanced AI
- [ ] Fine-grained tone tags — beyond genre (e.g. "slow burn", "feel-good ending", "emotionally heavy")
- [ ] Dialogue vs visual storytelling preference detection
- [ ] Re-watch prediction — flag movies likely to be worth a second watch
- [ ] "Explain why you recommended this" — LLM-generated reasoning per recommendation
- [ ] Natural language watchlist filtering ("show me short comedies I added last month")

### ⚙️ Technical
- [ ] Alembic migrations
- [ ] Background job for re-computing taste vectors (APScheduler or Celery)
- [ ] Redis caching for TMDB responses
- [ ] Rate limiting on API endpoints
- [ ] Docker Compose setup for local development
- [ ] CI/CD pipeline via GitHub Actions

---

## 🚀 Getting Started

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # fill in your keys
uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm start
```

---

## 🔑 Environment Variables

```
DATABASE_URL=postgresql://user:password@localhost:5432/cinematch
TMDB_API_KEY=your_tmdb_api_key
OPENAI_API_KEY=your_openai_api_key  # or Groq
```

---

## 📁 Project Structure

```
cinematch/
  backend/
    main.py           # FastAPI app entry point
    database.py       # SQLAlchemy setup
    models.py         # DB models
    schemas.py        # Pydantic schemas
    routers/
      movies.py       # TMDB search endpoints
      watchlist.py    # Watchlist CRUD
      ratings.py      # Rating endpoints
    services/
      tmdb.py         # TMDB API client
      embeddings.py   # Vector embedding logic (Week 2)
      recommender.py  # Taste profile + recommendation logic (Week 2)
  frontend/
    src/
      components/     # Reusable UI components
      pages/          # Page-level components
      services/       # API call functions
```

---

## 🤝 Contributing

Open to contributions. Please open an issue before submitting a PR.

---

## 📄 License

MIT