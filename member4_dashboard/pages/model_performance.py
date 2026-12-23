"""Page 6: Model Performance (Actual Evaluation Results Across All 3 Models)."""

import pandas as pd
import plotly.express as px
import streamlit as st

from shared.config import MEMBER1_RESULTS_DIR, MEMBER2_RESULTS_DIR, MEMBER3_RESULTS_DIR


def render_model_performance_page(metrics: dict) -> None:
    """Display actual saved evaluation metrics and charts from all analytical modules."""
    st.subheader("Model Performance – Actual Evaluation Results")
    st.caption("All tables and figures below are loaded directly from saved model evaluation outputs.")

    m1 = metrics["m1"]
    m2 = metrics["m2"]
    m3 = metrics["m3"]

    tab1, tab2, tab3 = st.tabs(
        [
            "Student Performance Prediction",
            "Student Dropout Risk Analysis",
            "Student Segmentation & Clustering",
        ]
    )

    with tab1:
        st.markdown(f"**Selected Final Model:** `{m1['selected_model']}` ({m1['selection_criterion']})")
        m1_df = pd.DataFrame(m1["model_comparison"])
        st.dataframe(m1_df, use_container_width=True, hide_index=True)

        fig_r = px.bar(
            m1_df,
            x="Model",
            y=["Test_MAE", "Test_RMSE"],
            barmode="group",
            title="Regression Error Comparison (Lower is Better)",
            color_discrete_sequence=["#0F766E", "#1E3A8A"],
        )
        st.plotly_chart(fig_r, use_container_width=True)
        st.image(str(MEMBER1_RESULTS_DIR / "regression_visualization.png"), use_container_width=True)

    with tab2:
        st.markdown(f"**Selected Final Model:** `{m2['selected_model']}` ({m2['selection_criterion']})")
        m2_df = pd.DataFrame(m2["model_comparison"])
        st.dataframe(m2_df, use_container_width=True, hide_index=True)

        col_a, col_b = st.columns(2)
        with col_a:
            fig_c = px.bar(
                m2_df,
                x="Model",
                y=["Test_Accuracy", "F1_Macro", "Dropout_Recall", "Dropout_F1"],
                barmode="group",
                title="Classification Metrics Comparison (Higher is Better)",
            )
            st.plotly_chart(fig_c, use_container_width=True)
        with col_b:
            st.image(str(MEMBER2_RESULTS_DIR / "confusion_matrix.png"), use_container_width=True)

    with tab3:
        st.markdown(
            f"**Selected K:** `{m3['selected_k']}` | **Silhouette Score:** `{m3['selected_k_silhouette_score']}`"
        )
        k_df = pd.DataFrame(m3["k_evaluations"])
        fig_k = px.line(
            k_df,
            x="K",
            y="Silhouette_Score",
            markers=True,
            title="Silhouette Score Across K = 2..8",
        )
        st.plotly_chart(fig_k, use_container_width=True)

        c1, c2 = st.columns(2)
        with c1:
            st.image(str(MEMBER3_RESULTS_DIR / "elbow_method.png"), use_container_width=True)
        with c2:
            st.image(str(MEMBER3_RESULTS_DIR / "cluster_visualization.png"), use_container_width=True)
