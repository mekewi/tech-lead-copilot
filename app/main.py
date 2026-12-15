from fastapi import FastAPI,HTTPException

app = FastAPI(title="Tech Lead Copilot")
projects: dict[int, dict] = {
1: {
    "id": 1,
    "name": "Project 1",
    "repo_url": "https://github.com/fastapi/fastapi",
    "language": "Python"
    }
}

@app.get("/health")
def health() -> dict[str, str]:
    # Simple liveness check used later by deployment and monitoring
    return {"status": "ok"}     

@app.get("/projects/{project_id}")
def get_projects(project_id: int) -> dict:
    project = projects.get(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project