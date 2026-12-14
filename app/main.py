import logging

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from .routers import health, predict
from .ml import load_pipeline
from .config import settings
from . import models
from .db import create_db_and_tables

MODEL_PATH = (
    Path(__file__).resolve().parent.parent / "artifacts" / "churn_pipeline.joblib"
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    app.state.pipeline = load_pipeline(settings.pipeline_path)
    yield


app = FastAPI(
    title="Churn API",
    version="0.1.0",
    description="Predicts customer churn probability for a telecom company.",
    lifespan=lifespan,
)

app.include_router(health.health_router)
app.include_router(predict.predict_router)

if settings.frontend_dist_path.is_dir():
    app.frontend("/", directory=str(settings.frontend_dist_path))
else:
    logger.warning(
        "Frontend build not found at %s, UI disabled", settings.frontend_dist_path
    )
