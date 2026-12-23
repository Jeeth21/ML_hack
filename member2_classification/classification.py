"""Member 2: Student Outcome Classification (Dropout Detection).

Early-warning 3-class classifier ('Dropout', 'Enrolled', 'Graduate') using
admission, demographic, socioeconomic, and 1st-semester features only.
"""

import json
import sys
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from shared.config import (
    CLASS_LABELS,
    CLASSIFICATION_TARGET,
    EARLY_WARNING_FEATURES,
    MEMBER2_MODEL_PATH,
    MEMBER2_RESULTS_DIR,
    OUTPUTS_DIR,
    RANDOM_STATE,
)
from shared.preprocessing import (
    build_early_warning_preprocessor,
    get_dropout_risk_level,
    load_dataset,
)


def inspect_class_distribution(y: pd.Series) -> dict:
    """Compute class counts, percentages, and imbalance ratio."""
    counts = y.value_counts()
    total = int(len(y))
    dist = {
        str(cls): {
            "count": int(counts.get(cls, 0)),
            "percentage": round(float(counts.get(cls, 0) / total * 100), 2),
        }
        for cls in CLASS_LABELS
    }
    imbalance_ratio = round(float(counts.max() / counts.min()), 2)
    return {
        "total_samples": total,
        "class_distribution": dist,
        "imbalance_ratio_max_to_min": imbalance_ratio,
        "imbalance_strategy": "class_weight='balanced' across all candidate classifiers",
    }


def save_confusion_matrix_plot(
    cm: np.ndarray,
    model_name: str,
    output_path: Path,
) -> None:
    """Render and save a clean confusion matrix heatmap."""
    fig, ax = plt.subplots(figsize=(6.8, 5.4), dpi=150)
    fig.patch.set_facecolor("#F8FAFC")
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="YlGnBu",
        xticklabels=CLASS_LABELS,
        yticklabels=CLASS_LABELS,
        cbar=True,
        ax=ax,
        annot_kws={"size": 12, "weight": "bold"},
    )
    ax.set_title(f"Confusion Matrix – {model_name}", fontsize=13, fontweight="bold", color="#0F172A", pad=12)
    ax.set_xlabel("Predicted Outcome", fontsize=11)
    ax.set_ylabel("Actual Outcome", fontsize=11)
    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


def run_classification_pipeline() -> dict:
    """Train, compare, select, and save the Member 2 classification model and artifacts."""
    df = load_dataset()
    X = df[EARLY_WARNING_FEATURES].copy()
    y = df[CLASSIFICATION_TARGET].copy()

    eda_imbalance = inspect_class_distribution(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=RANDOM_STATE
    )

    candidates = {
        "Logistic Regression": LogisticRegression(
            max_iter=1500, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "Random Forest Classifier": RandomForestClassifier(
            n_estimators=250,
            max_depth=14,
            min_samples_leaf=3,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "HistGradientBoosting Classifier": HistGradientBoostingClassifier(
            max_iter=200,
            learning_rate=0.05,
            max_depth=6,
            class_weight="balanced",
            random_state=RANDOM_STATE,
        ),
    }

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    results = []
    fitted_pipelines = {}
    predictions_map = {}

    for name, estimator in candidates.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", build_early_warning_preprocessor()),
                ("classifier", estimator),
            ]
        )
        cv_scores = cross_validate(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring={"accuracy": "accuracy", "f1_macro": "f1_macro"},
            n_jobs=-1,
        )
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)

        acc = float(accuracy_score(y_test, y_pred))
        prec_macro = float(precision_score(y_test, y_pred, average="macro", zero_division=0))
        rec_macro = float(recall_score(y_test, y_pred, average="macro", zero_division=0))
        f1_macro = float(f1_score(y_test, y_pred, average="macro", zero_division=0))
        f1_weighted = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))

        # Per-class metrics specifically for Dropout
        dropout_prec = float(
            precision_score(y_test, y_pred, labels=["Dropout"], average=None, zero_division=0)[0]
        )
        dropout_rec = float(
            recall_score(y_test, y_pred, labels=["Dropout"], average=None, zero_division=0)[0]
        )
        dropout_f1 = float(
            f1_score(y_test, y_pred, labels=["Dropout"], average=None, zero_division=0)[0]
        )

        results.append(
            {
                "Model": name,
                "CV_Accuracy": round(float(cv_scores["test_accuracy"].mean()), 4),
                "CV_F1_Macro": round(float(cv_scores["test_f1_macro"].mean()), 4),
                "Test_Accuracy": round(acc, 4),
                "Precision_Macro": round(prec_macro, 4),
                "Recall_Macro": round(rec_macro, 4),
                "F1_Macro": round(f1_macro, 4),
                "F1_Weighted": round(f1_weighted, 4),
                "Dropout_Precision": round(dropout_prec, 4),
                "Dropout_Recall": round(dropout_rec, 4),
                "Dropout_F1": round(dropout_f1, 4),
            }
        )
        fitted_pipelines[name] = pipeline
        predictions_map[name] = y_pred

    results_df = (
        pd.DataFrame(results)
        .sort_values(by=["Dropout_F1", "Dropout_Recall", "F1_Macro"], ascending=[False, False, False])
        .reset_index(drop=True)
    )

    best_model_name = str(results_df.loc[0, "Model"])
    best_pipeline = fitted_pipelines[best_model_name]
    best_preds = predictions_map[best_model_name]

    # Save model pipeline
    MEMBER2_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipeline, MEMBER2_MODEL_PATH)

    # Save results CSV
    MEMBER2_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    results_df.to_csv(MEMBER2_RESULTS_DIR / "classification_results.csv", index=False)

    # Save confusion matrix
    cm = confusion_matrix(y_test, best_preds, labels=CLASS_LABELS)
    save_confusion_matrix_plot(cm, best_model_name, MEMBER2_RESULTS_DIR / "confusion_matrix.png")

    # Save classification report
    report_text = classification_report(y_test, best_preds, labels=CLASS_LABELS, digits=4)
    report_dict = classification_report(y_test, best_preds, labels=CLASS_LABELS, output_dict=True)
    with open(MEMBER2_RESULTS_DIR / "classification_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Selected Model: {best_model_name}\n")
        f.write("Selection Criterion: Highest Dropout-class F1-score (tie-broken by Dropout Recall and Macro F1)\n\n")
        f.write(report_text)

    # Demo prediction
    sample_row = X_test.iloc[[0]]
    sample_actual = str(y_test.iloc[0])
    sample_pred = str(best_pipeline.predict(sample_row)[0])
    sample_probs = best_pipeline.predict_proba(sample_row)[0]
    classes = list(best_pipeline.classes_)
    prob_map = {cls: round(float(p), 4) for cls, p in zip(classes, sample_probs)}
    risk_label, risk_desc = get_dropout_risk_level(prob_map.get("Dropout", 0.0))

    metrics_payload = {
        "member": "Member 2 - Student Outcome Classification (Dropout Detection)",
        "target": CLASSIFICATION_TARGET,
        "classes": CLASS_LABELS,
        "feature_count": len(EARLY_WARNING_FEATURES),
        "train_samples": int(len(X_train)),
        "test_samples": int(len(X_test)),
        "eda_imbalance": eda_imbalance,
        "selection_criterion": "Highest Dropout-class F1-score (tie-broken by Dropout Recall and Macro F1)",
        "selected_model": best_model_name,
        "best_metrics": results_df.iloc[0].to_dict(),
        "model_comparison": results_df.to_dict(orient="records"),
        "confusion_matrix": cm.tolist(),
        "confusion_matrix_labels": CLASS_LABELS,
        "classification_report": report_dict,
        "demo_prediction": {
            "actual_outcome": sample_actual,
            "predicted_outcome": sample_pred,
            "probabilities": prob_map,
            "confidence": round(float(max(sample_probs)), 4),
            "risk_indicator": risk_label,
            "risk_explanation": risk_desc,
        },
    }

    with open(MEMBER2_RESULTS_DIR / "classification_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUTS_DIR / "classification_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    return metrics_payload


if __name__ == "__main__":
    summary = run_classification_pipeline()
    print("=== Member 2: Classification Pipeline Complete ===")
    print(f"Selected Model: {summary['selected_model']}")
    print(pd.DataFrame(summary["model_comparison"]).to_string(index=False))
    demo = summary["demo_prediction"]
    print(
        f"\nDemo Prediction -> Actual: {demo['actual_outcome']}, "
        f"Predicted: {demo['predicted_outcome']}, "
        f"Dropout Prob: {demo['probabilities'].get('Dropout')}, "
        f"Risk: {demo['risk_indicator']}"
    )
