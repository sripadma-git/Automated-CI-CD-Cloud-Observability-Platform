from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="Cloud Observability Platform",
    description="A demo application for automated CI/CD and cloud observability.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Cloud Observability Platform is running",
        "status": "healthy",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "cloud-observability-api",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/ready")
def readiness_check():
    return {
        "status": "ready",
        "service": "cloud-observability-api",
    }