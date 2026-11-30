"""TestWarden API (Section 5.3): REST endpoints, auth, run creation."""

from fastapi import FastAPI

from app.routers import auth, languages, projects, runs

app = FastAPI(title="TestWarden", version="0.1.0")
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(runs.router)
app.include_router(languages.router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
