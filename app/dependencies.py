from typing import Annotated

from fastapi import Depends, Request
from sklearn.pipeline import Pipeline
from sqlmodel import Session

from .db import engine


def get_pipeline(request: Request) -> Pipeline:
    return request.app.state.pipeline


PipelineDep = Annotated[Pipeline, Depends(get_pipeline)]


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
