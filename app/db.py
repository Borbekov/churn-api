from .config import settings

from sqlmodel import SQLModel, create_engine

engine = create_engine(
    url=f"sqlite:///{settings.database_path}", connect_args={"check_same_thread": False}
)


def create_db_and_tables():
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)
    SQLModel.metadata.create_all(engine)
