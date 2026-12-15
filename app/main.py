from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

class ProjectCreate(BaseModel):
    name: str
    repo_url: str
    language: str
    description: str | None = None

class Project(BaseModel):
    id: int
    name: str
    repo_url: str
    language: str
    description: str | None = None

app = FastAPI(title="Tech Lead Copilot")

projects: dict[int, dict] = {
    1: {
        "id": 1,
        "name": "fastapi",
        "repo_url": "https://github.com/fastapi/fastapi",
        "language": "Python",
    },
    2: {
        "id": 2,
        "name": "aspnetcore",
        "repo_url": "https://github.com/dotnet/aspnetcore",
        "language": "C#",
    },
    3: {
        "id": 3,
        "name": "pydantic",
        "repo_url": "https://github.com/pydantic/pydantic",
        "language": "Python",
    },
}

@app.get("/health")
def health() -> dict[str, str]:
    # Simple liveness check used later by deployment and monitoring
    return {"status": "ok"}     

@app.get("/projects/{project_id}")
def get_projects(project_id: int) -> Project:
    project = projects.get(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.get("/projects")
def list_projects(
    skip: int = 0,
    limit: int = 10,
    language: str | None = None,
) -> list[Project]:
    results = list(projects.values())

    # Optional filter by primary language (case-insensitive)
    if language is not None:
        results = [p for p in results if p["language"].lower() == language.lower()]

    return results[skip : skip + limit]

@app.post("/projects")
def create_project(project: ProjectCreate) -> Project:
    new_id = max(projects.keys()) + 1 if projects else 1
    new_project = {
        "id": new_id,
        "name": project.name,
        "repo_url": project.repo_url,
        "language": project.language,
        "description": project.description,
    }
    projects[new_id] = new_project
    return new_project