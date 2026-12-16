from fastapi import FastAPI,HTTPException,Depends
from sqlmodel import SQLModel, Field, Session, select
from app.database import create_db_and_tables, get_session
from contextlib import asynccontextmanager

class ProjectBase(SQLModel):
    name: str
    repo_url: str
    language: str
    description: str | None = None

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Code here runs once, before the app starts accepting requests
    create_db_and_tables()
    yield
    # Code here would run on shutdown (we don't need any yet)

app = FastAPI(title="Tech Lead Copilot", lifespan=lifespan)
@app.get("/health")
def health() -> dict[str, str]:
    # Simple liveness check used later by deployment and monitoring
    return {"status": "ok"}     

@app.get("/projects/{project_id}")
def get_projects(project_id: int, session: Session = Depends(get_session) ) -> Project:
    project = session.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.get("/projects")
def list_projects(
    skip: int = 0,
    limit: int = 10,
    language: str | None = None,
    session: Session = Depends(get_session)
) -> list[Project]:
    query = select(Project)
    # Optional filter by primary language (case-insensitive)
    if language is not None:
        query = query.where(Project.language == language)
    query = query.offset(skip).limit(limit)

    return session.exec(query).all()

@app.post("/projects")
def create_project(project: ProjectCreate, session: Session = Depends(get_session)) -> Project:
    new_project = Project.model_validate(project)
    session.add(new_project)
    session.commit()
    session.refresh(new_project)
    return new_project

@app.delete("/projects/{project_id}")
def delete_project(project_id: int, session: Session = Depends(get_session)) -> dict[str, str]:
    project = session.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    session.delete(project)
    session.commit()
    return {"status": "deleted"}

@app.put("/projects/{project_id}")
def update_project(project_id: int, project: ProjectCreate, session: Session = Depends(get_session)) -> Project:
    project_in_db = session.get(Project, project_id)
    if project_in_db is None:
        raise HTTPException(status_code=404, detail="Project not found")
    project_in_db.name = project.name
    project_in_db.repo_url = project.repo_url
    project_in_db.language = project.language
    project_in_db.description = project.description
    session.add(project_in_db)
    session.commit()
    session.refresh(project_in_db)
    return project_in_db
