from sqlmodel import SQLModel, create_engine, Session
from src.core.config import get_settings

settings = get_settings()

engine = create_engine(settings.DATABASE_URL,
                       echo=False,
                       connect_args={"check_same_thread": False}
                       )


def get_session():
    with Session(engine) as session:
        yield session


def create_all_tables():
    SQLModel.metadata.create_all(engine)
