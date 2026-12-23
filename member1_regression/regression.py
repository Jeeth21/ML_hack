"""Member 1: Academic Outcome Prediction (Regression).

Predicts 2nd-semester grade ('Curricular units 2nd sem (grade)') using admission,
demographic, socioeconomic, and 1st-semester academic/engagement features only.
"""

import json
import sys
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import KFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline

# Ensure project root is importable when running from member1_regression/ or root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from shared.config import (
    EARLY_WARNING_FEATURES,
    MEMBER1_MODEL_PATH,
    MEMBER1_RESULTS_DIR,
    OUTPUTS_DIR,
    RANDOM_STATE,
    REGRESSION_TARGET,
)
from shared.preprocessing import build_early_warning_preprocessor, load_dataset


def inspect_eda(df: pd.DataFrame) -> dict:
    """Compute EDA statistics: missing values, duplicates, target summary, and IQR outliers."""
    target_series = df[REGRESSION_TARGET]
    q1 = float(target_series.quantile(0.25))
    q3 = float(target_series.quantile(0.75))
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = int(((target_series < lower_bound) | (target_series > upper_bound)).sum())

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "target_column": REGRESSION_TARGET,
        "target_mean": round(float(target_series.mean()), 4),
        "target_std": round(float(target_series.std()), 4),
        "target_min": round(float(target_series.min()), 4),
        "target_median": round(float(target_series.median()), 4),
        "target_max": round(float(target_series.max()), 4),
        "target_zero_grade_count": int((target_series == 0).sum()),
        "iqr_outlier_count": outliers,
    }


def extract_top_features(pipeline: Pipeline, top_n: int = 12) -> pd.DataFrame:
    """Extract top feature importances or absolute coefficients from a fitted pipeline."""
    preprocessor = pipeline.named_steps["preprocessor"]
    regressor = pipeline.named_steps["regressor"]
    feature_names = preprocessor.get_feature_names_out()

    if hasattr(regressor, "feature_importances_"):
        scores = regressor.feature_importances_
    elif hasattr(regressor, "coef_"):
        scores = np.abs(regressor.coef_)
    else:
        return pd.DataFrame(columns=["feature", "importance"])

    importance_df = (
        pd.DataFrame({"feature": feature_names, "importance": scores})
        .sort_values("importance", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )
    importance_df["feature"] = (
        importance_df["feature"]
        .str.replace("num__", "", regex=False)
        .str.replace("cat__", "", regex=False)
    )
    return importance_df


def generate_visualizations(
    y_test: pd.Series,
    y_pred: np.ndarray,
    best_model_name: str,
    importance_df: pd.DataFrame,
    output_path: Path,
) -> None:
    """Generate actual-vs-predicted, residual distribution, and feature importance charts."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 5.5), dpi=150)
    fig.patch.set_facecolor("#F8FAFC")

    # Panel 1: Actual vs Predicted
    ax1 = axes[0]
    ax1.scatter(y_test, y_pred, alpha=0.45, color="#0F766E", edgecolors="none", s=24)
    min_val = min(float(y_test.min()), float(y_pred.min()))
    max_val = max(float(y_test.max()), float(y_pred.max()))
    ax1.plot([min_val, max_val], [min_val, max_val], color="#0F172A", linestyle="--", lw=1.8, label="Ideal (y = x)")
    ax1.set_title(f"Actual vs Predicted ({best_model_name})", fontsize=12, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("Actual 2nd Sem Grade")
    ax1.set_ylabel("Predicted 2nd Sem Grade")
    ax1.legend()
    ax1.grid(alpha=0.25)

    # Panel 2: Residual Distribution
    residuals = y_test.values - y_pred
    ax2 = axes[1]
    ax2.hist(residuals, bins=30, color="#1D4ED8", alpha=0.75, edgecolor="#FFFFFF")
    ax2.axvline(0.0, color="#DC2626", linestyle="--", lw=1.6, label="Zero Residual")
    ax2.set_title("Prediction Residuals (Actual - Predicted)", fontsize=12, fontweight="bold", color="#0F172A")
    ax2.set_xlabel("Residual")
    ax2.set_ylabel("Student Count")
    ax2.legend()
    ax2.grid(alpha=0.25)

    # Panel 3: Top Feature Importances
    ax3 = axes[2]
    if not importance_df.empty:
        plot_df = importance_df.iloc[::-1]
        ax3.barh(plot_df["feature"], plot_df["importance"], color="#0D9488")
        ax3.set_title("Top Predictive Features", fontsize=12, fontweight="bold", color="#0F172A")
        ax3.set_xlabel("Importance Score")
        ax3.tick_params(axis="y", labelsize=8.5)
        ax3.grid(axis="x", alpha=0.25)
    else:
        ax3.text(0.5, 0.5, "Feature importance unavailable", ha="center", va="center")

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


def run_regression_pipeline() -> dict:
    """Train, compare, select, and save the Member 1 regression model and artifacts."""
    df = load_dataset()
    eda_summary = inspect_eda(df)

    X = df[EARLY_WARNING_FEATURES].copy()
    y = df[REGRESSION_TARGET].copy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE
    )

    candidates = {
        "Ridge Regression": Ridge(alpha=10.0, random_state=RANDOM_STATE),
        "Random Forest Regressor": RandomForestRegressor(
            n_estimators=200, max_depth=12, min_samples_leaf=4, random_state=RANDOM_STATE, n_jobs=-1
        ),
        "Gradient Boosting Regressor": GradientBoostingRegressor(
            n_estimators=200, learning_rate=0.05, max_depth=4, random_state=RANDOM_STATE
        ),
    }

    cv = KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    results = []
    fitted_pipelines = {}
    predictions_map = {}

    for name, estimator in candidates.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", build_early_warning_preprocessor()),
                ("regressor", estimator),
            ]
        )
        cv_scores = cross_validate(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring={"r2": "r2", "rmse": "neg_root_mean_squared_error"},
            n_jobs=-1,
        )
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)

        mae = float(mean_absolute_error(y_test, y_pred))
        rmse = float(root_mean_squared_error(y_test, y_pred))
        r2 = float(r2_score(y_test, y_pred))

        results.append(
            {
                "Model": name,
                "CV_RMSE_Mean": round(float(-cv_scores["test_rmse"].mean()), 4),
                "CV_R2_Mean": round(float(cv_scores["test_r2"].mean()), 4),
                "Test_MAE": round(mae, 4),
                "Test_RMSE": round(rmse, 4),
                "Test_R2": round(r2, 4),
            }
        )
        fitted_pipelines[name] = pipeline
        predictions_map[name] = y_pred

    results_df = pd.DataFrame(results).sort_values(
        by=["Test_RMSE", "Test_R2"], ascending=[True, False]
    ).reset_index(drop=True)

    best_model_name = str(results_df.loc[0, "Model"])
    best_pipeline = fitted_pipelines[best_model_name]
    best_preds = predictions_map[best_model_name]

    # Save model pipeline
    MEMBER1_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipeline, MEMBER1_MODEL_PATH)

    # Save results CSV
    MEMBER1_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    results_csv_path = MEMBER1_RESULTS_DIR / "regression_results.csv"
    results_df.to_csv(results_csv_path, index=False)

    # Save feature importances & visualization
    importance_df = extract_top_features(best_pipeline, top_n=12)
    viz_path = MEMBER1_RESULTS_DIR / "regression_visualization.png"
    generate_visualizations(y_test, best_preds, best_model_name, importance_df, viz_path)

    # Sample predictions for demonstration
    sample_row = X_test.iloc[[0]]
    sample_actual = float(y_test.iloc[0])
    sample_pred = float(best_pipeline.predict(sample_row)[0])

    metrics_payload = {
        "member": "Member 1 - Academic Outcome Prediction (Regression)",
        "target": REGRESSION_TARGET,
        "feature_count": len(EARLY_WARNING_FEATURES),
        "train_samples": int(len(X_train)),
        "test_samples": int(len(X_test)),
        "selection_criterion": "Lowest Test RMSE (tie-broken by highest Test R2)",
        "selected_model": best_model_name,
        "best_metrics": results_df.iloc[0].to_dict(),
        "model_comparison": results_df.to_dict(orient="records"),
        "top_features": importance_df.to_dict(orient="records"),
        "eda_summary": eda_summary,
        "demo_prediction": {
            "actual_grade": round(sample_actual, 2),
            "predicted_grade": round(sample_pred, 2),
        },
    }

    metrics_json_path = MEMBER1_RESULTS_DIR / "regression_metrics.json"
    with open(metrics_json_path, "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUTS_DIR / "regression_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    return metrics_payload


if __name__ == "__main__":
    summary = run_regression_pipeline()
    print("=== Member 1: Regression Pipeline Complete ===")
    print(f"Selected Model: {summary['selected_model']}")
    print(pd.DataFrame(summary["model_comparison"]).to_string(index=False))
    print(
        f"\nDemo Prediction -> Actual 2nd Sem Grade: {summary['demo_prediction']['actual_grade']}, "
        f"Predicted: {summary['demo_prediction']['predicted_grade']}"
    )
