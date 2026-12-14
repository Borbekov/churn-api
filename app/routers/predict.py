from typing import Annotated

import pandas as pd
from fastapi import APIRouter, Body, Query
from sqlmodel import select, col

from ..models import (
    CustomerPredictionRequest,
    PredictionResponse,
    Prediction,
    PredictionPublic,
)
from ..dependencies import PipelineDep, SessionDep
from ..ml import predict_churn_proba

predict_router = APIRouter(tags=["prediction"])


@predict_router.get("/predictions")
def get_predictions_list(
    session: SessionDep,
    limit: Annotated[int, Query(ge=1, le=20)] = 10,
    offset: int = 0,
) -> list[PredictionPublic]:
    return session.exec(
        select(Prediction)
        .order_by(col(Prediction.id).desc())
        .limit(limit)
        .offset(offset)
    ).all()


@predict_router.post("/predict")
def predict(
    customer: Annotated[CustomerPredictionRequest, Body()],
    pipeline: PipelineDep,
    sesseion: SessionDep,
) -> PredictionResponse:
    proba = predict_churn_proba(pipeline, customer)

    prediction = Prediction(**customer.model_dump(), churn_probability=proba)
    sesseion.add(prediction)
    sesseion.commit()

    return PredictionResponse(churn_probability=proba)
