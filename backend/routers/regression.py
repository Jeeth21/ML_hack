"""Member 1 Regression endpoint."""

from fastapi import APIRouter

from backend.schemas import RegressionPredictionResponse, StudentFeaturesRequest
from backend.services.regression_service import predict_academic_grade

router = APIRouter(prefix="/api/predict", tags=["Regression (Member 1)"])


@router.post("/regression", response_model=RegressionPredictionResponse)
def predict_regression(payload: StudentFeaturesRequest) -> RegressionPredictionResponse:
    return predict_academic_grade(payload)
