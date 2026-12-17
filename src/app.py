from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

app = FastAPI()

app.frontend('/', directory='src/web')

origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api")
def get_health():
    return {"health": "running"}


@app.get("/api/playlists")
def get_playlists(
        filter: str | None = None, group: str | None = None, order: str | None = None
):
    return {}


@app.get("/api/playlists/{id}")
def get_playlist(id: int):
    return {}


@app.get("/api/subscriptions")
def get_subscriptions(
        filter: str | None = None, group: str | None = None, order: str | None = None
):
    return {}


@app.get("/api/subscriptions/{id}")
def get_subscription(id: int):
    return {}


@app.get("/api/channels")
def get_channels(
        filter: str | None = None, group: str | None = None, order: str | None = None
):
    return {}


@app.get("/api/channels/{id}")
def get_channel(id: int):
    return {}


@app.get("/api/videos")
def get_videos(
        filter: str, group: str | None = None, order: str | None = None
):
    return {}


@app.get("/api/videos/{id}")
def get_video(id: int):
    return {}


@app.get("/api/vid-cat")
def get_video_categories():
    return {}
