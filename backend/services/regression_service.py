"""Member 1 Regression service."""

import numpy as np
import pandas as pd

from backend.config import EARLY_WARNING_FEATURES
from backend.schemas import RegressionPredictionResponse, StudentFeaturesRequest
from backend.services.model_loader import registry


def predict_academic_grade(payload: StudentFeaturesRequest) -> RegressionPredictionResponse:
    """Predict 2nd-semester grade using Member 1's saved regression pipeline."""
    record = payload.to_model_dict()
    df_row = pd.DataFrame([{feat: record[feat] for feat in EARLY_WARNING_FEATURES}])

    reg_model = registry.models["regression"]
    raw_pred = float(reg_model.predict(df_row)[0])
    clipped_pred = float(np.clip(raw_pred, 0.0, 20.0))

    m1 = registry.metrics["regression"]
    best = m1["best_metrics"]
    sem1_grade = float(record["Curricular units 1st sem (grade)"])
    delta = clipped_pred - sem1_grade

    if clipped_pred >= 13.0:
        interp = (
            f"Estimated 2nd-semester grade is {clipped_pred:.2f}/20 ({delta:+.2f} vs 1st sem). "
            "This statistical estimate indicates strong academic momentum."
        )
    elif clipped_pred >= 10.0:
        interp = (
            f"Estimated 2nd-semester grade is {clipped_pred:.2f}/20 ({delta:+.2f} vs 1st sem). "
            "This estimate is in the passing range; proactive study support can help reinforce progress."
        )
    else:
        interp = (
            f"Estimated 2nd-semester grade is {clipped_pred:.2f}/20 ({delta:+.2f} vs 1st sem). "
            "This early-warning estimate suggests the student may benefit from subject-specific mentoring."
        )

    return RegressionPredictionResponse(
        predicted_grade=round(clipped_pred, 2),
        raw_predicted_grade=round(raw_pred, 4),
        model_name=m1["selected_model"],
        test_r2=float(best["Test_R2"]),
        test_mae=float(best["Test_MAE"]),
        test_rmse=float(best["Test_RMSE"]),
        validation_summary=(
            f"Validated on {m1['test_samples']} held-out students across {m1['feature_count']} "
            "admission and 1st-semester features (zero 2nd-semester leakage)."
        ),
        interpretation=interp,
    )
