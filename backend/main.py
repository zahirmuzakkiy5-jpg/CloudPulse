"""CloudPulse API placeholder for the next development phase."""

from fastapi import FastAPI

app = FastAPI(title="CloudPulse API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "cloudpulse-api"}
