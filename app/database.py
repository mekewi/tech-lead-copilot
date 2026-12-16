from sqlmodel import SQLModel, Session, create_engine
sql_url = "sqlite:///./tech_lead_copilot.db"
sql_engine = create_engine(sql_url, connect_args={"check_same_thread": False})

def create_db_and_tables():
    SQLModel.metadata.create_all(sql_engine)

def get_session():
    with Session(sql_engine) as session:
        yield session