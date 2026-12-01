from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.database import init_db
from backend.auth_service import router as auth_router
from backend.profile_service import router as profile_router
from backend.wardrobe_service import router as wardrobe_router
from backend.outfit_engine import router as outfit_router
from backend.saved_service import router as saved_router

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"
UPLOADS_DIR = BASE_DIR / "uploads"
UPLOADS_DIR.mkdir(exist_ok=True)

app = FastAPI(title="skenain API", version="1.0.0")


@app.on_event("startup")
def on_startup():
    init_db()


app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(wardrobe_router)
app.include_router(outfit_router)
app.include_router(saved_router)

app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")
app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")


@app.get("/")
def serve_index():
    return FileResponse(str(FRONTEND_DIR / "index.html"))