"""Special Feature: Student Support What-If Simulator."""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from member4_dashboard.components.student_form import PRESET_PROFILES
from shared.config import EARLY_WARNING_FEATURES
from shared.preprocessing import get_clustering_input, get_dropout_risk_level


def _predict_all(models: dict, metrics: dict, record: dict) -> dict:
    """Run one validated student dictionary through all 3 saved models."""
    df_row = pd.DataFrame([{f: record[f] for f in EARLY_WARNING_FEATURES}])
    pred_grade = float(np.clip(models["regression"].predict(df_row)[0], 0.0, 20.0))

    cls_model = models["classification"]
    probs = cls_model.predict_proba(df_row)[0]
    prob_map = {c: float(p) for c, p in zip(cls_model.classes_, probs)}
    dropout_prob = prob_map.get("Dropout", 0.0)
    pred_outcome = str(cls_model.predict(df_row)[0])
    risk_label, _ = get_dropout_risk_level(dropout_prob)

    x_clu = get_clustering_input(df_row)
    cluster_id = int(models["clustering"].predict(models["scaler"].transform(x_clu))[0])
    cluster_name = metrics["m3"]["cluster_names"].get(str(cluster_id), f"Cluster {cluster_id}")

    return {
        "grade": pred_grade,
        "outcome": pred_outcome,
        "dropout_prob": dropout_prob,
        "risk_label": risk_label,
        "cluster_id": cluster_id,
        "cluster_name": cluster_name,
    }


def render_what_if_simulator_page(models: dict, metrics: dict) -> None:
    """Render interactive What-If Simulator comparing Baseline vs Hypothetical Support."""
    st.subheader("Student Support What-If Simulator")
    st.markdown(
        '<div class="warning-box"><strong>Hypothetical Simulation Notice:</strong> This tool '
        'illustrates how trained model predictions respond to hypothetical changes in academic and '
        'engagement inputs. It <strong>does not modify the dataset</strong> and <strong>is not '
        'causal proof</strong> that a specific intervention will guarantee an improved outcome.</div>',
        unsafe_allow_html=True,
    )

    base_choice = st.selectbox(
        "Select Starting Student Profile",
        options=["Higher-Risk Student (Needs Early Support)", "Moderate-Risk Student", "High-Engagement Student"],
        key="sim_base_profile",
    )
    baseline = dict(PRESET_PROFILES[base_choice])

    st.markdown("#### Adjust Hypothetical Support & Engagement Inputs")
    s1, s2, s3 = st.columns(3)
    with s1:
        sim_grade = st.slider(
            "1st Sem Average Grade (0–20)",
            min_value=0.0,
            max_value=20.0,
            value=float(baseline["Curricular units 1st sem (grade)"]),
            step=0.5,
        )
        sim_approved = st.slider(
            "1st Sem Units Approved",
            min_value=0,
            max_value=int(baseline["Curricular units 1st sem (enrolled)"]),
            value=int(baseline["Curricular units 1st sem (approved)"]),
        )
    with s2:
        sim_eval = st.slider(
            "1st Sem Evaluations Attended",
            min_value=0,
            max_value=15,
            value=int(baseline["Curricular units 1st sem (evaluations)"]),
        )
        sim_no_eval = st.slider(
            "1st Sem Units Without Evaluations",
            min_value=0,
            max_value=int(baseline["Curricular units 1st sem (enrolled)"]),
            value=int(baseline["Curricular units 1st sem (without evaluations)"]),
        )
    with s3:
        sim_tuition = st.selectbox(
            "Tuition Fees Up to Date",
            options=[1, 0],
            index=0 if baseline["Tuition fees up to date"] == 1 else 1,
            format_func=lambda x: "Yes" if x == 1 else "No",
            key="sim_tuit",
        )
        sim_scholarship = st.selectbox(
            "Scholarship / Financial Support",
            options=[1, 0],
            index=0 if baseline["Scholarship holder"] == 1 else 1,
            format_func=lambda x: "Yes" if x == 1 else "No",
            key="sim_schol",
        )

    simulated = dict(baseline)
    simulated["Curricular units 1st sem (grade)"] = float(sim_grade)
    simulated["Curricular units 1st sem (approved)"] = int(sim_approved)
    simulated["Curricular units 1st sem (evaluations)"] = int(sim_eval)
    simulated["Curricular units 1st sem (without evaluations)"] = int(sim_no_eval)
    simulated["Tuition fees up to date"] = int(sim_tuition)
    simulated["Scholarship holder"] = int(sim_scholarship)
    if sim_tuition == 1:
        simulated["Debtor"] = 0

    base_res = _predict_all(models, metrics, baseline)
    sim_res = _predict_all(models, metrics, simulated)

    st.markdown("### Baseline vs. Simulated Predictions")
    c1, c2, c3 = st.columns(3)
    c1.metric(
        "Predicted 2nd Sem Grade",
        f"{sim_res['grade']:.2f} / 20",
        delta=f"{sim_res['grade'] - base_res['grade']:+.2f}",
    )
    c2.metric(
        "Predicted Dropout Probability",
        f"{sim_res['dropout_prob'] * 100:.1f}%",
        delta=f"{(sim_res['dropout_prob'] - base_res['dropout_prob']) * 100:+.1f}%",
        delta_color="inverse",
    )
    c3.metric(
        "Simulated Engagement Cluster",
        sim_res["cluster_name"],
        delta="Changed" if sim_res["cluster_id"] != base_res["cluster_id"] else "Unchanged",
    )

    fig = go.Figure(
        data=[
            go.Bar(
                name="Baseline",
                x=["Predicted 2nd Sem Grade (0–20)", "Dropout Probability (%)"],
                y=[base_res["grade"], base_res["dropout_prob"] * 100],
                marker_color="#1E3A8A",
            ),
            go.Bar(
                name="Simulated",
                x=["Predicted 2nd Sem Grade (0–20)", "Dropout Probability (%)"],
                y=[sim_res["grade"], sim_res["dropout_prob"] * 100],
                marker_color="#0F766E",
            ),
        ]
    )
    fig.update_layout(
        barmode="group",
        title="Baseline vs. Hypothetical Simulation Comparison",
        height=340,
        margin=dict(t=45, b=15, l=10, r=10),
    )
    st.plotly_chart(fig, use_container_width=True)
