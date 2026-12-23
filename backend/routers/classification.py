"""Member 2 Classification endpoint."""

from fastapi import APIRouter

from backend.schemas import ClassificationPredictionResponse, StudentFeaturesRequest
from backend.services.classification_service import predict_student_outcome

router = APIRouter(prefix="/api/predict", tags=["Classification (Member 2)"])


@router.post("/classification", response_model=ClassificationPredictionResponse)
def predict_classification(payload: StudentFeaturesRequest) -> ClassificationPredictionResponse:
    return predict_student_outcome(payload)
