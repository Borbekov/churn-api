from typing import Literal
from datetime import datetime, UTC

from sqlmodel import SQLModel, Field, AutoString


class BaseCustomer(SQLModel):
    tenure: int = Field(ge=0, description="Months with the company")
    monthly_charges: float = Field(gt=0, description="Current monthly bill")
    contract: Literal["Month-to-month", "One year", "Two year"] = Field(
        sa_type=AutoString
    )
    internet_service: Literal["DSL", "Fiber optic", "No"] = Field(sa_type=AutoString)
    payment_method: Literal[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    ] = Field(sa_type=AutoString)


class Prediction(BaseCustomer, table=True):
    id: int | None = Field(default=None, primary_key=True)
    churn_probability: float
    model_version: str = "v1"
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class PredictionPublic(BaseCustomer):
    id: int
    churn_probability: float
    model_version: str
    created_at: datetime


class CustomerPredictionRequest(BaseCustomer):
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "tenure": 5,
                    "monthly_charges": 89.9,
                    "contract": "Month-to-month",
                    "internet_service": "Fiber optic",
                    "payment_method": "Electronic check",
                }
            ]
        }
    }


class PredictionResponse(SQLModel):
    churn_probability: float = Field(ge=0, le=1)
