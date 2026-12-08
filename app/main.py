from fastapi import FastAPI

app = FastAPI(title="Tech Lead Copilot")


@app.get("/health")
def health() -> dict[str, str]:
    # Simple liveness check used later by deployment and monitoring
    return {"status": "ok"}