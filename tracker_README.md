# 🎬 CineMatch — Build Tracker

> 30-60 mins/day · 6-8 weeks to v1
> Update this file at the end of every session. One line is enough.

---

## 📍 Where I Left Off
```
Date:
What I did:
Next session start here:
```

---

## Week 1 — Python + FastAPI Basics + Scaffold
**Goal:** Understand the stack, get the project running locally.

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Install Python, set up virtual environment | ⬜ | |
| 2 | Read FastAPI "First Steps" docs | ⬜ | |
| 3 | Run Codex Prompt 1 — project scaffold | ⬜ | |
| 4 | Run Codex Prompt 2 — dependencies + .env | ⬜ | |
| 5 | Run Codex Prompt 3 — database.py | ⬜ | Read every line |
| 6 | Run Codex Prompt 4 — models.py | ⬜ | Read every line |
| 7 | Run Codex Prompt 5 — schemas.py | ⬜ | Read every line |
| 8 | Set up PostgreSQL locally (or use Neon free tier) | ⬜ | |
| 9 | Run the app with `uvicorn main:app --reload` | ⬜ | |
| 10 | Confirm `/health` endpoint returns `{"status": "ok"}` | ⬜ | |

**Week 1 done when:** App starts without errors, `/health` works, tables created in DB.

---

## Week 2 — TMDB Integration + CRUD Endpoints
**Goal:** Search movies, add to watchlist, rate them. All testable via `/docs`.

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Get TMDB API key (free at themoviedb.org) | ⬜ | |
| 2 | Run Codex Prompt 6 — tmdb.py service | ⬜ | Read every line |
| 3 | Run Codex Prompt 7 — main.py | ⬜ | |
| 4 | Write `routers/movies.py` yourself — `/movies/search?q=` | ⬜ | Write this one |
| 5 | Write `routers/watchlist.py` yourself — GET, POST, PATCH, DELETE | ⬜ | Write this one |
| 6 | Write `routers/ratings.py` yourself — POST rating | ⬜ | Write this one |
| 7 | Test all endpoints via FastAPI `/docs` UI | ⬜ | |
| 8 | Add basic error handling — 404s, validation errors | ⬜ | |

**Week 2 done when:** Can search a movie, add it to watchlist, mark as watched, rate it — all via `/docs`.

---

## Week 3 — React Frontend
**Goal:** A usable UI connected to the backend.

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Set up React app with Tailwind CSS | ⬜ | `npx create-react-app` or Vite |
| 2 | Create `services/api.js` — axios/fetch wrapper for backend calls | ⬜ | |
| 3 | Build `SearchBar` component — calls `/movies/search` | ⬜ | |
| 4 | Build `MovieCard` component — poster, title, year, add button | ⬜ | |
| 5 | Build `WatchlistPage` — lists all watchlist entries | ⬜ | |
| 6 | Build `RatingStars` component — 1-5 star UI | ⬜ | |
| 7 | Add status toggle — Want to Watch / Watched | ⬜ | |
| 8 | Basic responsive layout with Tailwind | ⬜ | |

**Week 3 done when:** Can search, add, view watchlist, and rate movies from the browser.

---

## Week 4 — Integration + Deployment
**Goal:** Live app accessible via a public URL.

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Fix CORS issues between frontend and backend | ⬜ | Common blocker |
| 2 | Set up Neon (free PostgreSQL in cloud) | ⬜ | neon.tech |
| 3 | Deploy backend to Render (free tier) | ⬜ | render.com |
| 4 | Set environment variables on Render | ⬜ | DATABASE_URL, TMDB_API_KEY |
| 5 | Deploy frontend to Vercel | ⬜ | vercel.com |
| 6 | Update frontend API base URL to point to Render backend | ⬜ | |
| 7 | End-to-end test on deployed app | ⬜ | |
| 8 | Write basic README setup instructions | ⬜ | |

**Week 4 done when:** App is live on a public URL. Share the link.

> ✅ Checkpoint — this version is already showable to interviewers as a working deployed app.

---

## Week 5 — Embeddings + Mood Search
**Goal:** Natural language search — "something dark and psychological, under 2 hours."

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Read pgvector docs — understand vector columns | ⬜ | Write this yourself |
| 2 | Add `embedding` column to Movie model (vector type) | ⬜ | |
| 3 | Write `services/embeddings.py` — embed movie metadata | ⬜ | Write this yourself |
| 4 | Decide what goes into the embedding (plot + genre + tone) | ⬜ | Key decision — document why |
| 5 | Write script to embed all existing movies in DB | ⬜ | |
| 6 | Write `/movies/mood-search` endpoint | ⬜ | Write this yourself |
| 7 | Embed user query → cosine similarity search → return ranked results | ⬜ | |
| 8 | Add mood search bar to frontend | ⬜ | |
| 9 | Test with 5-10 different mood queries | ⬜ | |

**Week 5 done when:** Typing a mood description returns relevant movies ranked by similarity.

---

## Week 6 — Taste Profile + Recommendations
**Goal:** App learns your taste from ratings and recommends accordingly.

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Write `services/recommender.py` — taste profile logic | ⬜ | Write this yourself |
| 2 | Compute taste vector: average embeddings of 4-5 star rated movies | ⬜ | |
| 3 | Handle cold start: less than 3 ratings → show generic popular picks | ⬜ | |
| 4 | Write `/recommendations` endpoint | ⬜ | |
| 5 | Write `/movies/{id}/match-score` endpoint — similarity to taste vector | ⬜ | |
| 6 | Add "Should I watch this?" score to MovieCard UI | ⬜ | |
| 7 | Add Recommendations tab to frontend | ⬜ | |
| 8 | Test with 10+ ratings — verify recommendations improve | ⬜ | |
| 9 | Re-deploy to Render + Vercel | ⬜ | |

**Week 6 done when:** Recommendations tab shows movies you haven't seen, ranked by taste match.

> ✅ Checkpoint — this is the full v1. This is what you demo in interviews.

---

## Bonus — Pick Up Anytime After Week 6

| Feature | Effort | Interview Value |
|---------|--------|----------------|
| "Explain why you recommended this" — LLM-generated reasoning | Medium | ⭐⭐⭐ |
| Weekly digest email (Resend + cron) | Low | ⭐⭐ |
| Streaming availability filter (JustWatch API) | Low | ⭐ |
| User auth — JWT login | Medium | ⭐⭐ |
| "Hidden gem" finder | Medium | ⭐⭐⭐ |
| Natural language watchlist filter | High | ⭐⭐⭐ |
| Redis caching for TMDB responses | Low | ⭐⭐ |
| Docker Compose local setup | Low | ⭐⭐ |

---

## 🧠 Interview Talking Points — Fill These In As You Build

> These are the questions interviewers will ask. Write your answers here as you make each decision.

**Why pgvector over Pinecone or Qdrant?**
```
Answer:
```

**What did you put in the movie embedding and why?**
```
Answer:
```

**How does the taste profile work?**
```
Answer:
```

**How did you handle cold start?**
```
Answer:
```

**What would you do differently if this had 100k users?**
```
Answer:
```

---

## 📅 Session Log
> One line per session. Date + what you did.

| Date | What I did |
|------|------------|
| | |
| | |
| | |
