"""HTTP endpoints for the laptop reliability assessment."""

import platform

from fastapi import FastAPI

app = FastAPI(
    title="Run It Like It Matters",
    description="A small FastAPI service that runs in Docker Compose.",
    version="1.0.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the application process can answer requests."""
    return {"status": "ok"}


@app.get("/info")
def info() -> dict[str, str]:
    """Return a few useful details about this running service."""
    return {
        "service": "run-it-like-it-matters",
        "version": app.version,
        "python_version": platform.python_version(),
    }
