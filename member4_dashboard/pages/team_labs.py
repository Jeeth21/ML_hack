"""Section 5: Team Technical Contributions – Four Independent Member Labs."""

import pandas as pd
import streamlit as st

from shared.config import (
    MEMBER1_MODEL_PATH,
    MEMBER1_RESULTS_DIR,
    MEMBER2_MODEL_PATH,
    MEMBER2_RESULTS_DIR,
    MEMBER3_MODEL_PATH,
    MEMBER3_RESULTS_DIR,
)


def render_team_labs_page(models: dict, metrics: dict) -> None:
    """Render four independent Technical Module Labs for hackathon judge demonstration."""
    st.subheader("Core Technical Modules – Independent Module Labs")
    st.caption(
        "Each technical module, its evaluation artifacts, and execution instructions can be "
        "demonstrated separately below."
    )

    lab1, lab2, lab3, lab4 = st.tabs(
        [
            "Student Performance Prediction",
            "Student Dropout Risk Analysis",
            "Student Segmentation & Clustering",
            "Interactive Dashboard & Student Support",
        ]
    )

    with lab1:
        m1 = metrics["m1"]
        st.markdown("### Student Performance Prediction (Regression Lab)")
        st.write(
            f"**Objective:** Predict `{m1['target']}` using {m1['feature_count']} admission and "
            "1st-semester features without future-data leakage."
        )
        st.markdown("**Algorithms Compared:** Ridge Regression, Random Forest Regressor, Gradient Boosting Regressor")
        st.dataframe(pd.DataFrame(m1["model_comparison"]), use_container_width=True, hide_index=True)
        st.success(f"**Selected Final Model:** `{m1['selected_model']}` ({m1['selection_criterion']})")
        st.image(str(MEMBER1_RESULTS_DIR / "regression_visualization.png"), use_container_width=True)
        st.markdown("**Independent Execution Instructions:**")
        st.code("cd member1_regression\npython regression.py", language="powershell")
        st.caption(f"Saved Pipeline Artifact: `{MEMBER1_MODEL_PATH}`")

    with lab2:
        m2 = metrics["m2"]
        st.markdown("### Student Dropout Risk Analysis (Classification Lab)")
        st.write(
            f"**Objective:** Classify `{m2['target']}` (`Dropout`, `Enrolled`, `Graduate`) using "
            "stratified 80/20 splitting and `class_weight='balanced'`."
        )
        st.markdown("**Algorithms Compared:** Logistic Regression, Random Forest Classifier, HistGradientBoosting Classifier")
        st.dataframe(pd.DataFrame(m2["model_comparison"]), use_container_width=True, hide_index=True)
        best_m2 = m2["best_metrics"]
        st.success(
            f"**Selected Final Model:** `{m2['selected_model']}` | "
            f"Dropout Recall: `{best_m2['Dropout_Recall']}` | Dropout F1: `{best_m2['Dropout_F1']}`"
        )
        c1, c2 = st.columns([1.0, 1.1])
        with c1:
            st.image(str(MEMBER2_RESULTS_DIR / "confusion_matrix.png"), use_container_width=True)
        with c2:
            st.text_area("Classification Report", metrics["classification_report_txt"], height=310)
        st.markdown("**Independent Execution Instructions:**")
        st.code("cd member2_classification\npython classification.py", language="powershell")
        st.caption(f"Saved Pipeline Artifact: `{MEMBER2_MODEL_PATH}`")

    with lab3:
        m3 = metrics["m3"]
        st.markdown("### Student Segmentation & Clustering (Clustering Lab)")
        st.write(
            f"**Objective:** Group {m3['total_students']} students into descriptive academic & "
            "engagement patterns using StandardScaler, K-Means (`K=2..8`), and 2D PCA (Target excluded)."
        )
        st.info(
            f"**Selected K:** `{m3['selected_k']}` | **Silhouette Score:** `{m3['selected_k_silhouette_score']}`"
        )
        c1, c2 = st.columns(2)
        with c1:
            st.image(str(MEMBER3_RESULTS_DIR / "elbow_method.png"), use_container_width=True)
        with c2:
            st.image(str(MEMBER3_RESULTS_DIR / "cluster_visualization.png"), use_container_width=True)
        st.markdown("**Cluster Profile Report:**")
        st.dataframe(metrics["cluster_profiles"], use_container_width=True, hide_index=True)
        st.markdown("**Independent Execution Instructions:**")
        st.code("cd member3_clustering\npython clustering.py", language="powershell")
        st.caption(f"Saved Model Artifact: `{MEMBER3_MODEL_PATH}`")

    with lab4:
        st.markdown("### Interactive Dashboard & Student Support (Integration Lab)")
        st.write(
            "**Objective:** Integrate the pre-trained Joblib pipelines into "
            "a unified, responsive decision-support dashboard without retraining."
        )
        st.markdown(
            """
            **Dashboard Architecture & Workflow:**
            1. **Shared Schema & Validation (`shared/config.py`, `shared/preprocessing.py`):** Enforces a unified 30-feature early-warning input contract and validates numeric ranges & logical constraints (e.g., approved units ≤ enrolled units).
            2. **Cached Artifact Loader (`components/model_loader.py`):** Loads `regression_model.pkl`, `dropout_model.pkl`, `scaler.pkl`, `pca_transformer.pkl`, and `clustering_model.pkl` via `@st.cache_resource`.
            3. **Unified Prediction Flow:** Student input -> `validate_student_input()` -> Member 1 Grade Prediction + Member 2 Dropout Risk Indicator + Member 3 Cluster & PCA Assignment -> Supportive Advisor Recommendations.
            4. **What-If Simulator:** Runs baseline vs. hypothetical inputs through all three saved models side-by-side without modifying `dataset/data.csv`.
            """
        )
        st.success(f"**Loaded Models Verified:** {', '.join(models.keys())}")
        st.markdown("**Independent Execution Instructions:**")
        st.code("streamlit run member4_dashboard/app.py", language="powershell")
