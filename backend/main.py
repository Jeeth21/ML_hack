"""ShikshaSetu FastAPI Application Entry Point."""

from contextlib import asynccontextmanager
import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.config import APP_TITLE, APP_VERSION, CORS_ORIGINS  # noqa: E402
from backend.routers import classification, clustering, dashboard, metrics, regression  # noqa: E402
from backend.schemas import HealthResponse  # noqa: E402
from backend.services.model_loader import registry  # noqa: E402


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load all existing Joblib models and artifacts once on startup."""
    registry.load_all()
    yield


app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description="REST API serving Member 1 (Regression), Member 2 (Classification), and Member 3 (Clustering) pipelines.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router)
app.include_router(regression.router)
app.include_router(classification.router)
app.include_router(clustering.router)
app.include_router(metrics.router)


@app.get("/api/health", response_model=HealthResponse, tags=["Health"])
def health_check() -> HealthResponse:
    avail = registry.availability()
    return HealthResponse(
        status="ok" if registry.loaded and all(avail.values()) else "degraded",
        version=APP_VERSION,
        models_available=avail,
        all_models_loaded=registry.loaded and all(avail.values()),
    )
