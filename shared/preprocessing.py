"""Shared dataset loading, column normalization, and input validation utilities."""

from pathlib import Path
from typing import Dict, List, Tuple, Union
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from shared.config import (
    BINARY_AND_NUMERIC_FEATURES,
    CATEGORICAL_FEATURES,
    CLUSTERING_FEATURES,
    DATASET_PATH,
    EARLY_WARNING_FEATURES,
    RISK_THRESHOLDS,
)


def load_dataset(path: Union[str, Path] = DATASET_PATH) -> pd.DataFrame:
    """Load UCI student dataset, normalize BOM/trailing tabs in column names, and validate."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {csv_path}. Please place the extracted UCI data.csv inside dataset/."
        )

    df = pd.read_csv(csv_path, sep=None, engine="python", encoding="utf-8-sig")
    df.columns = [col.strip() for col in df.columns]
    return df


def build_early_warning_preprocessor(
    categorical_cols: List[str] = CATEGORICAL_FEATURES,
    numeric_cols: List[str] = BINARY_AND_NUMERIC_FEATURES,
) -> ColumnTransformer:
    """Create a scikit-learn ColumnTransformer for early-warning student features."""
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_cols),
            ("cat", categorical_transformer, categorical_cols),
        ],
        remainder="drop",
    )
    return preprocessor


def validate_student_input(
    record: Dict[str, Union[int, float]],
    required_features: List[str] = EARLY_WARNING_FEATURES,
) -> Tuple[bool, List[str], pd.DataFrame]:
    """Validate a single student input dictionary and convert it to a single-row DataFrame."""
    errors: List[str] = []

    missing = [feat for feat in required_features if feat not in record]
    if missing:
        errors.append(f"Missing required features: {missing}")

    # Range sanity checks on key academic fields
    range_checks = {
        "Admission grade": (0.0, 200.0),
        "Previous qualification (grade)": (0.0, 200.0),
        "Age at enrollment": (15, 80),
        "Curricular units 1st sem (enrolled)": (0, 30),
        "Curricular units 1st sem (evaluations)": (0, 50),
        "Curricular units 1st sem (approved)": (0, 30),
        "Curricular units 1st sem (grade)": (0.0, 20.0),
        "Curricular units 1st sem (without evaluations)": (0, 30),
    }

    for field, (low, high) in range_checks.items():
        if field in record:
            val = record[field]
            if val is None or (isinstance(val, float) and np.isnan(val)):
                errors.append(f"{field} cannot be empty.")
            elif not (low <= float(val) <= high):
                errors.append(f"{field} ({val}) must be between {low} and {high}.")

    if (
        "Curricular units 1st sem (approved)" in record
        and "Curricular units 1st sem (enrolled)" in record
    ):
        if float(record["Curricular units 1st sem (approved)"]) > float(
            record["Curricular units 1st sem (enrolled)"]
        ):
            errors.append(
                "1st semester approved units cannot exceed 1st semester enrolled units."
            )

    if errors:
        return False, errors, pd.DataFrame()

    ordered_row = {feat: record[feat] for feat in required_features}
    df_row = pd.DataFrame([ordered_row])
    return True, [], df_row


def get_dropout_risk_level(dropout_probability: float) -> Tuple[str, str]:
    """Map predicted dropout probability to an understandable supportive risk category."""
    if dropout_probability >= RISK_THRESHOLDS["high"]:
        return (
            "Higher predicted dropout risk",
            "Predicted probability is >= 60%. Recommended for priority human advisor review.",
        )
    if dropout_probability >= RISK_THRESHOLDS["moderate"]:
        return (
            "Moderate predicted dropout risk",
            "Predicted probability is between 30% and 60%. Recommended for proactive check-in.",
        )
    return (
        "Lower predicted dropout risk",
        "Predicted probability is < 30%. Continue standard academic support.",
    )


def get_clustering_input(df_row: pd.DataFrame) -> pd.DataFrame:
    """Extract the exact clustering feature columns from a validated student DataFrame."""
    return df_row[CLUSTERING_FEATURES].copy()
