"""Centralized configuration, paths, feature schemas, and ethical thresholds for ShikshaSetu."""

from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "dataset" / "data.csv"

# Member directories & artifacts
MEMBER1_DIR = PROJECT_ROOT / "member1_regression"
MEMBER1_MODEL_PATH = MEMBER1_DIR / "models" / "regression_model.pkl"
MEMBER1_RESULTS_DIR = MEMBER1_DIR / "results"

MEMBER2_DIR = PROJECT_ROOT / "member2_classification"
MEMBER2_MODEL_PATH = MEMBER2_DIR / "models" / "dropout_model.pkl"
MEMBER2_RESULTS_DIR = MEMBER2_DIR / "results"

MEMBER3_DIR = PROJECT_ROOT / "member3_clustering"
MEMBER3_MODEL_PATH = MEMBER3_DIR / "models" / "clustering_model.pkl"
MEMBER3_SCALER_PATH = MEMBER3_DIR / "models" / "scaler.pkl"
MEMBER3_PCA_PATH = MEMBER3_DIR / "models" / "pca_transformer.pkl"
MEMBER3_RESULTS_DIR = MEMBER3_DIR / "results"

MEMBER4_DIR = PROJECT_ROOT / "member4_dashboard"
OUTPUTS_DIR = PROJECT_ROOT / "outputs" / "final_metrics"

RANDOM_STATE = 42

# Targets
REGRESSION_TARGET = "Curricular units 2nd sem (grade)"
CLASSIFICATION_TARGET = "Target"
CLASS_LABELS = ["Dropout", "Enrolled", "Graduate"]

# Early-warning features (admission, demographics, socio-economic, and 1st-sem academic/engagement)
# Explicitly excludes 2nd-semester variables and Target to prevent future-data leakage.
CATEGORICAL_FEATURES = [
    "Marital status",
    "Application mode",
    "Course",
    "Previous qualification",
    "Nacionality",
    "Mother's qualification",
    "Father's qualification",
    "Mother's occupation",
    "Father's occupation",
]

BINARY_AND_NUMERIC_FEATURES = [
    "Application order",
    "Daytime/evening attendance",
    "Previous qualification (grade)",
    "Admission grade",
    "Displaced",
    "Educational special needs",
    "Debtor",
    "Tuition fees up to date",
    "Gender",
    "Scholarship holder",
    "Age at enrollment",
    "International",
    "Curricular units 1st sem (credited)",
    "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (evaluations)",
    "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)",
    "Curricular units 1st sem (without evaluations)",
    "Unemployment rate",
    "Inflation rate",
    "GDP",
]

EARLY_WARNING_FEATURES = CATEGORICAL_FEATURES + BINARY_AND_NUMERIC_FEATURES

# Clustering features (academic & engagement indicators, excluding Target)
CLUSTERING_FEATURES = [
    "Previous qualification (grade)",
    "Admission grade",
    "Age at enrollment",
    "Tuition fees up to date",
    "Scholarship holder",
    "Debtor",
    "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (evaluations)",
    "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)",
    "Curricular units 1st sem (without evaluations)",
]

# Risk indicator thresholds (for Dropout predicted probability)
# Used as supportive indicators for human review, NEVER as definitive judgments.
RISK_THRESHOLDS = {
    "high": 0.60,     # >= 0.60 -> Higher predicted dropout risk
    "moderate": 0.30, # 0.30 to < 0.60 -> Moderate predicted dropout risk
    # < 0.30 -> Lower predicted dropout risk
}

# Human-readable mappings for common coded fields in the UI
COURSE_LABELS = {
    33: "Biofuel Production Technologies",
    171: "Animation and Multimedia Design",
    8014: "Social Service (evening attendance)",
    9003: "Agronomy",
    9070: "Communication Design",
    9085: "Veterinary Nursing",
    9119: "Informatics Engineering",
    9130: "Equinculture",
    9147: "Management",
    9238: "Social Service",
    9254: "Tourism",
    9500: "Nursing",
    9556: "Oral Hygiene",
    9670: "Advertising and Marketing Management",
    9773: "Journalism and Communication",
    9853: "Basic Education",
    9991: "Management (evening attendance)",
}

MARITAL_STATUS_LABELS = {
    1: "Single",
    2: "Married",
    3: "Widower",
    4: "Divorced",
    5: "Facto Union",
    6: "Legally Separated",
}

GENDER_LABELS = {
    0: "Female",
    1: "Male",
}

YES_NO_LABELS = {
    0: "No",
    1: "Yes",
}

ATTENDANCE_LABELS = {
    1: "Daytime",
    0: "Evening",
}
