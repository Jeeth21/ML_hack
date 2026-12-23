"""Backend configuration reusing shared ShikshaSetu paths and constants."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from shared.config import (  # noqa: E402
    CLASS_LABELS,
    CLUSTERING_FEATURES,
    DATASET_PATH,
    EARLY_WARNING_FEATURES,
    MEMBER1_MODEL_PATH,
    MEMBER1_RESULTS_DIR,
    MEMBER2_MODEL_PATH,
    MEMBER2_RESULTS_DIR,
    MEMBER3_MODEL_PATH,
    MEMBER3_PCA_PATH,
    MEMBER3_RESULTS_DIR,
    MEMBER3_SCALER_PATH,
    RISK_THRESHOLDS,
)

APP_TITLE = "ShikshaSetu API – Student Dropout Detection & Academic Support"
APP_VERSION = "2.0.0"

CORS_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
