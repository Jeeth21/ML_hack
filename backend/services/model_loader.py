"""Singleton model & artifact loader for FastAPI startup.

Loads existing Joblib pipelines from Members 1, 2, and 3 once on startup without retraining.
"""

import json
from dataclasses import dataclass, field
from typing import Any, Dict

import joblib
import pandas as pd

from backend.config import (
    DATASET_PATH,
    MEMBER1_MODEL_PATH,
    MEMBER1_RESULTS_DIR,
    MEMBER2_MODEL_PATH,
    MEMBER2_RESULTS_DIR,
    MEMBER3_MODEL_PATH,
    MEMBER3_PCA_PATH,
    MEMBER3_RESULTS_DIR,
    MEMBER3_SCALER_PATH,
)
from shared.preprocessing import load_dataset


@dataclass
class ModelRegistry:
    """Holds loaded ML pipelines, dataset, and evaluation artifacts."""

    models: Dict[str, Any] = field(default_factory=dict)
    metrics: Dict[str, Any] = field(default_factory=dict)
    dataset: pd.DataFrame = field(default_factory=pd.DataFrame)
    cluster_points: pd.DataFrame = field(default_factory=pd.DataFrame)
    cluster_profiles: pd.DataFrame = field(default_factory=pd.DataFrame)
    classification_report_txt: str = ""
    loaded: bool = False

    def load_all(self) -> None:
        """Load all pre-trained models, dataset, and metrics once at startup."""
        artifact_paths = {
            "regression": MEMBER1_MODEL_PATH,
            "classification": MEMBER2_MODEL_PATH,
            "clustering": MEMBER3_MODEL_PATH,
            "scaler": MEMBER3_SCALER_PATH,
            "pca": MEMBER3_PCA_PATH,
        }
        missing = [f"{k}: {p}" for k, p in artifact_paths.items() if not p.exists()]
        if missing:
            raise FileNotFoundError(
                "Missing trained model artifacts. Run Member 1, 2, and 3 scripts first:\n"
                + "\n".join(missing)
            )

        self.models = {name: joblib.load(path) for name, path in artifact_paths.items()}
        self.dataset = load_dataset(DATASET_PATH)

        with open(MEMBER1_RESULTS_DIR / "regression_metrics.json", encoding="utf-8") as f:
            self.metrics["regression"] = json.load(f)
        with open(MEMBER2_RESULTS_DIR / "classification_metrics.json", encoding="utf-8") as f:
            self.metrics["classification"] = json.load(f)
        with open(MEMBER3_RESULTS_DIR / "cluster_metrics.json", encoding="utf-8") as f:
            self.metrics["clustering"] = json.load(f)

        with open(MEMBER2_RESULTS_DIR / "classification_report.txt", encoding="utf-8") as f:
            self.classification_report_txt = f.read()

        self.cluster_points = pd.read_csv(MEMBER3_RESULTS_DIR / "cluster_results.csv")
        self.cluster_profiles = pd.read_csv(MEMBER3_RESULTS_DIR / "cluster_profile_report.csv")
        self.loaded = True

    def availability(self) -> Dict[str, bool]:
        """Return availability map for each model artifact."""
        return {
            "regression": "regression" in self.models,
            "classification": "classification" in self.models,
            "clustering": "clustering" in self.models and "scaler" in self.models and "pca" in self.models,
        }


registry = ModelRegistry()
