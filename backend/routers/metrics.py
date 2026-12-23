"""Model metrics endpoint."""

from fastapi import APIRouter

from backend.services.model_loader import registry

router = APIRouter(prefix="/api/models", tags=["Model Metrics"])


@router.get("/metrics")
def read_all_model_metrics():
    return {
        "regression": registry.metrics["regression"],
        "classification": registry.metrics["classification"],
        "clustering": registry.metrics["clustering"],
        "classification_report_text": registry.classification_report_txt,
    }
