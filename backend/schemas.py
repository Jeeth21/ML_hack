"""Pydantic schemas for ShikshaSetu FastAPI endpoints."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, Field, model_validator


class StudentFeaturesRequest(BaseModel):
    """Unified 30-feature early-warning input schema matching Member 1, 2, and 3 models."""

    model_config = ConfigDict(populate_by_name=True)

    marital_status: int = Field(1, alias="Marital status", ge=1, le=6)
    application_mode: int = Field(1, alias="Application mode", ge=1)
    application_order: int = Field(1, alias="Application order", ge=0, le=9)
    course: int = Field(9500, alias="Course", ge=1)
    daytime_evening_attendance: int = Field(1, alias="Daytime/evening attendance", ge=0, le=1)
    previous_qualification: int = Field(1, alias="Previous qualification", ge=1)
    previous_qualification_grade: float = Field(130.0, alias="Previous qualification (grade)", ge=0.0, le=200.0)
    nacionality: int = Field(1, alias="Nacionality", ge=1)
    mothers_qualification: int = Field(1, alias="Mother's qualification", ge=1)
    fathers_qualification: int = Field(1, alias="Father's qualification", ge=1)
    mothers_occupation: int = Field(4, alias="Mother's occupation", ge=0)
    fathers_occupation: int = Field(4, alias="Father's occupation", ge=0)
    admission_grade: float = Field(130.0, alias="Admission grade", ge=0.0, le=200.0)
    displaced: int = Field(0, alias="Displaced", ge=0, le=1)
    educational_special_needs: int = Field(0, alias="Educational special needs", ge=0, le=1)
    debtor: int = Field(0, alias="Debtor", ge=0, le=1)
    tuition_fees_up_to_date: int = Field(1, alias="Tuition fees up to date", ge=0, le=1)
    gender: int = Field(0, alias="Gender", ge=0, le=1)
    scholarship_holder: int = Field(0, alias="Scholarship holder", ge=0, le=1)
    age_at_enrollment: int = Field(20, alias="Age at enrollment", ge=15, le=80)
    international: int = Field(0, alias="International", ge=0, le=1)
    sem1_credited: int = Field(0, alias="Curricular units 1st sem (credited)", ge=0, le=30)
    sem1_enrolled: int = Field(6, alias="Curricular units 1st sem (enrolled)", ge=0, le=30)
    sem1_evaluations: int = Field(6, alias="Curricular units 1st sem (evaluations)", ge=0, le=50)
    sem1_approved: int = Field(5, alias="Curricular units 1st sem (approved)", ge=0, le=30)
    sem1_grade: float = Field(13.0, alias="Curricular units 1st sem (grade)", ge=0.0, le=20.0)
    sem1_without_evaluations: int = Field(0, alias="Curricular units 1st sem (without evaluations)", ge=0, le=30)
    unemployment_rate: float = Field(11.1, alias="Unemployment rate")
    inflation_rate: float = Field(1.4, alias="Inflation rate")
    gdp: float = Field(1.74, alias="GDP")

    @model_validator(mode="after")
    def check_approved_not_exceeding_enrolled(self) -> "StudentFeaturesRequest":
        if self.sem1_approved > self.sem1_enrolled:
            raise ValueError("1st semester approved units cannot exceed 1st semester enrolled units.")
        return self

    def to_model_dict(self) -> Dict[str, Any]:
        """Return dictionary keyed by exact UCI feature names."""
        return self.model_dump(by_alias=True)


class HealthResponse(BaseModel):
    status: str
    version: str
    models_available: Dict[str, bool]
    all_models_loaded: bool


class RegressionPredictionResponse(BaseModel):
    predicted_grade: float
    raw_predicted_grade: float
    model_name: str
    test_r2: float
    test_mae: float
    test_rmse: float
    validation_summary: str
    interpretation: str


class ClassificationPredictionResponse(BaseModel):
    predicted_outcome: str
    probabilities: Dict[str, float]
    confidence: float
    dropout_probability: Optional[float]
    risk_indicator: str
    risk_explanation: str
    model_name: str
    supportive_suggestions: List[str]


class ClusteringPredictionResponse(BaseModel):
    assigned_cluster: int
    cluster_label: str
    pca_coordinates: List[float]
    cluster_profile: Dict[str, Any]
    description: str


class DashboardStatsResponse(BaseModel):
    total_students: int
    graduate_count: int
    dropout_count: int
    enrolled_count: int
    outcome_distribution: List[Dict[str, Any]]
    cluster_distribution: List[Dict[str, Any]]
    academic_insights: Dict[str, Any]
    model_availability: Dict[str, bool]
