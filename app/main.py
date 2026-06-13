from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import auth, volunteers

app = FastAPI(
    title="NayePankh Volunteer Information Management System",
    description="Manage volunteer records for NayePankh Foundation.",
    version="1.0.0",
)


@app.get("/health", tags=["health"])
def health_check():
    """Return API health status."""
    return {"status": "ok"}


app.include_router(auth.router)
app.include_router(volunteers.router)
app.mount("/static", StaticFiles(directory="static", html=True), name="static")
