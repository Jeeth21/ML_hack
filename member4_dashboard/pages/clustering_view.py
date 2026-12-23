"""Page 4: Student Clustering (Member 3 Integration)."""

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from member4_dashboard.components.student_form import render_student_input_form
from shared.preprocessing import get_clustering_input


def render_clustering_page(models: dict, metrics: dict) -> None:
    """Render Member 3's K-Means clustering, PCA map, and cluster profile insights."""
    st.subheader("Student Profile Clustering (Member 3 Model)")
    st.caption(
        "Groups students into descriptive engagement patterns using K-Means and 2D PCA. "
        "These patterns describe current academic indicators, not permanent student identities."
    )

    m3_info = metrics["m3"]
    cluster_points = metrics["cluster_points"]
    cluster_profiles = metrics["cluster_profiles"]

    is_valid, errors, df_row, _ = render_student_input_form(key_prefix="clu")
    if not is_valid:
        for err in errors:
            st.error(err)
        return

    student_pca_point = None
    assigned_cluster = None
    assigned_label = None

    if st.button("Assign Student Engagement Pattern", type="primary", key="btn_assign_cluster"):
        x_clu = get_clustering_input(df_row)
        x_scaled = models["scaler"].transform(x_clu)
        assigned_cluster = int(models["clustering"].predict(x_scaled)[0])
        assigned_label = m3_info["cluster_names"].get(str(assigned_cluster), f"Cluster {assigned_cluster}")
        student_pca_point = models["pca"].transform(x_scaled)[0]

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">Assigned Cluster</div>'
                f'<p class="kpi-value">Cluster {assigned_cluster}</p>'
                f'<div class="kpi-sub">{assigned_label}</div></div>',
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#1D4ED8;"><div class="kpi-label">Optimal K Selected</div>'
                f'<p class="kpi-value">K = {m3_info["selected_k"]}</p>'
                f'<div class="kpi-sub">Silhouette Score: {m3_info["selected_k_silhouette_score"]}</div></div>',
                unsafe_allow_html=True,
            )
        with c3:
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#059669;"><div class="kpi-label">PCA Coordinates</div>'
                f'<p class="kpi-value" style="font-size:1.35rem;">({student_pca_point[0]:.2f}, {student_pca_point[1]:.2f})</p>'
                f'<div class="kpi-sub">2D Projection Position</div></div>',
                unsafe_allow_html=True,
            )

    col_left, col_right = st.columns([1.3, 1.0])

    with col_left:
        fig_pca = px.scatter(
            cluster_points,
            x="PCA_1",
            y="PCA_2",
            color="Pattern_Label",
            opacity=0.6,
            title="2D PCA Cluster Map (All 4,424 Students)",
            color_discrete_sequence=["#0F766E", "#1D4ED8", "#D97706"],
        )
        if student_pca_point is not None:
            fig_pca.add_trace(
                go.Scatter(
                    x=[student_pca_point[0]],
                    y=[student_pca_point[1]],
                    mode="markers+text",
                    marker=dict(size=16, color="#DC2626", symbol="star", line=dict(width=2, color="#FFFFFF")),
                    text=["Selected Student"],
                    textposition="top center",
                    name="Selected Student",
                )
            )
        fig_pca.update_layout(height=410, margin=dict(t=45, b=15, l=10, r=10))
        st.plotly_chart(fig_pca, use_container_width=True)

    with col_right:
        fig_dist = px.bar(
            cluster_profiles,
            x="Pattern_Label",
            y="Student_Count",
            text="Share_Percent",
            color="Pattern_Label",
            title="Cluster Distribution",
            color_discrete_sequence=["#1D4ED8", "#0F766E", "#D97706"],
        )
        fig_dist.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig_dist.update_layout(height=410, margin=dict(t=45, b=15, l=10, r=10), showlegend=False)
        st.plotly_chart(fig_dist, use_container_width=True)

    st.markdown("#### Cluster Characteristics Summary")
    display_cols = [
        "Cluster",
        "Pattern_Label",
        "Student_Count",
        "Share_Percent",
        "Admission grade",
        "Curricular units 1st sem (enrolled)",
        "Curricular units 1st sem (approved)",
        "Curricular units 1st sem (grade)",
        "Tuition fees up to date",
    ]
    st.dataframe(cluster_profiles[display_cols], use_container_width=True, hide_index=True)
