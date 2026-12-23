"""Member 3 Clustering endpoints."""

from fastapi import APIRouter, Query

from backend.schemas import ClusteringPredictionResponse, StudentFeaturesRequest
from backend.services.clustering_service import (
    get_clustering_points,
    get_clustering_summary,
    predict_student_cluster,
)

router = APIRouter(tags=["Clustering (Member 3)"])


@router.post("/api/predict/clustering", response_model=ClusteringPredictionResponse)
def predict_clustering(payload: StudentFeaturesRequest) -> ClusteringPredictionResponse:
    return predict_student_cluster(payload)


@router.get("/api/clustering/summary")
def read_clustering_summary():
    return get_clustering_summary()


@router.get("/api/clustering/points")
def read_clustering_points(limit: int = Query(default=800, ge=50, le=4424)):
    return get_clustering_points(limit=limit)
