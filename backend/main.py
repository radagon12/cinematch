from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import movies, ratings, watchlist


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movies.router)
app.include_router(watchlist.router)
app.include_router(ratings.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/good-watch")
def good_watch():
    return ["good-scafolding", "there will be blood"]