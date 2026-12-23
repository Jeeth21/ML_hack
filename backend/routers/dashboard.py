"""Dashboard endpoints."""

from fastapi import APIRouter

from backend.schemas import DashboardStatsResponse
from backend.services.dashboard_service import get_dashboard_stats

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStatsResponse)
def read_dashboard_stats() -> DashboardStatsResponse:
    return get_dashboard_stats()
