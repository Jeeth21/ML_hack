"""Member 2 Classification service."""

from typing import List
import pandas as pd

from backend.config import EARLY_WARNING_FEATURES
from backend.schemas import ClassificationPredictionResponse, StudentFeaturesRequest
from backend.services.model_loader import registry
from shared.preprocessing import get_dropout_risk_level


def _build_supportive_suggestions(record: dict, dropout_prob: float) -> List[str]:
    suggestions: List[str] = []
    if dropout_prob >= 0.60:
        suggestions.append("Priority advisor check-in to co-create a supportive semester plan (human review required).")
        suggestions.append("Offer confidential student counselling and manageable course-load advising.")
    elif dropout_prob >= 0.30:
        suggestions.append("Proactive mid-semester check-in with faculty mentor or academic advisor.")

    if record["Curricular units 1st sem (approved)"] < record["Curricular units 1st sem (enrolled)"]:
        suggestions.append("Connect with peer tutoring or subject-specific bridge workshops.")
    if record["Curricular units 1st sem (without evaluations)"] > 0:
        suggestions.append("Follow up warmly on assessment attendance and any barriers to exam participation.")
    if record["Tuition fees up to date"] == 0 or record["Debtor"] == 1:
        suggestions.append("Refer to Financial Aid Office for scholarship or fee-installment options.")

    if not suggestions:
        suggestions.append("Continue standard academic advising and encourage enrichment opportunities.")
    return suggestions


def predict_student_outcome(payload: StudentFeaturesRequest) -> ClassificationPredictionResponse:
    """Predict student outcome and probabilities using Member 2's saved classifier."""
    record = payload.to_model_dict()
    df_row = pd.DataFrame([{feat: record[feat] for feat in EARLY_WARNING_FEATURES}])

    cls_model = registry.models["classification"]
    pred_outcome = str(cls_model.predict(df_row)[0])

    probabilities = {}
    dropout_prob = None
    confidence = 1.0

    if hasattr(cls_model, "predict_proba"):
        probs = cls_model.predict_proba(df_row)[0]
        classes = [str(c) for c in cls_model.classes_]
        probabilities = {c: round(float(p), 4) for c, p in zip(classes, probs)}
        dropout_prob = probabilities.get("Dropout")
        confidence = round(float(max(probs)), 4)

    if dropout_prob is not None:
        risk_label, risk_desc = get_dropout_risk_level(dropout_prob)
    else:
        risk_label = "Indicator available (probability unsupported)"
        risk_desc = "Model provides class prediction without probability calibration."

    m2 = registry.metrics["classification"]
    return ClassificationPredictionResponse(
        predicted_outcome=pred_outcome,
        probabilities=probabilities,
        confidence=confidence,
        dropout_probability=dropout_prob,
        risk_indicator=risk_label,
        risk_explanation=risk_desc,
        model_name=m2["selected_model"],
        supportive_suggestions=_build_supportive_suggestions(record, dropout_prob or 0.0),
    )
