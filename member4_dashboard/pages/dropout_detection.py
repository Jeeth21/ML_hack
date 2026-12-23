"""Page 3: Dropout Detection (Member 2 Classification Integration)."""

import pandas as pd
import plotly.express as px
import streamlit as st

from member4_dashboard.components.student_form import render_student_input_form
from shared.preprocessing import get_dropout_risk_level


def render_dropout_detection_page(models: dict, metrics: dict) -> None:
    """Render Member 2's early-warning dropout classification workflow."""
    st.subheader("Dropout Detection & Early Warning (Member 2 Model)")
    st.caption(
        "Estimates early-warning outcome probabilities (Dropout, Enrolled, Graduate) for supportive advisor review."
    )

    is_valid, errors, df_row, raw_record = render_student_input_form(key_prefix="cls")
    if not is_valid:
        for err in errors:
            st.error(err)
        return

    if st.button("Assess Student Support Risk", type="primary", key="btn_predict_dropout"):
        cls_model = models["classification"]
        pred_class = str(cls_model.predict(df_row)[0])
        probs = cls_model.predict_proba(df_row)[0]
        classes = list(cls_model.classes_)
        prob_map = {c: float(p) for c, p in zip(classes, probs)}

        dropout_prob = prob_map.get("Dropout", 0.0)
        confidence = float(max(probs))
        risk_label, risk_desc = get_dropout_risk_level(dropout_prob)

        st.session_state["last_student_df"] = df_row
        st.session_state["last_student_record"] = raw_record

        badge_cls = (
            "risk-badge-high"
            if dropout_prob >= 0.60
            else "risk-badge-mod"
            if dropout_prob >= 0.30
            else "risk-badge-low"
        )

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">Predicted Outcome</div>'
                f'<p class="kpi-value">{pred_class}</p>'
                f'<div class="kpi-sub">Model Confidence: {confidence * 100:.1f}%</div></div>',
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#D97706;"><div class="kpi-label">Dropout Probability</div>'
                f'<p class="kpi-value">{dropout_prob * 100:.1f}%</p>'
                f'<div class="kpi-sub"><span class="{badge_cls}">{risk_label}</span></div></div>',
                unsafe_allow_html=True,
            )
        with c3:
            m2_info = metrics["m2"]
            best_m = m2_info["best_metrics"]
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#1D4ED8;"><div class="kpi-label">Active Classifier</div>'
                f'<p class="kpi-value" style="font-size:1.15rem;">{m2_info["selected_model"]}</p>'
                f'<div class="kpi-sub">Dropout Recall: {best_m["Dropout_Recall"]} | F1: {best_m["Dropout_F1"]}</div></div>',
                unsafe_allow_html=True,
            )

        prob_df = pd.DataFrame(
            {"Outcome": list(prob_map.keys()), "Probability (%)": [round(v * 100, 2) for v in prob_map.values()]}
        )
        fig = px.bar(
            prob_df,
            x="Outcome",
            y="Probability (%)",
            color="Outcome",
            title="Predicted Class Probability Distribution",
            color_discrete_map={"Graduate": "#0F766E", "Dropout": "#DC2626", "Enrolled": "#1D4ED8"},
        )
        fig.update_layout(height=310, margin=dict(t=40, b=15, l=10, r=10), showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Supportive Next-Step Suggestions (For Human Review)")
        st.info(f"**Risk Indicator Explanation:** {risk_desc}")
        if dropout_prob >= 0.60:
            st.write(
                "- Schedule a supportive one-on-one check-in with an academic advisor.\n"
                "- Review 1st-semester course load and connect with peer tutoring or subject mentoring.\n"
                "- Check financial aid / tuition installment options if tuition fees are overdue."
            )
        elif dropout_prob >= 0.30:
            st.write(
                "- Offer proactive mid-semester check-in and study-skills workshop.\n"
                "- Encourage regular evaluation attendance and faculty office hours."
            )
        else:
            st.write(
                "- Student shows strong early-warning indicators; continue standard academic advising."
            )

        with st.expander("Documented Risk Thresholds & Ethical Safeguards"):
            st.markdown(
                "- **Higher predicted dropout risk:** Dropout probability `>= 60%`\n"
                "- **Moderate predicted dropout risk:** Dropout probability `30% – 59.9%`\n"
                "- **Lower predicted dropout risk:** Dropout probability `< 30%`\n\n"
                "These thresholds are supportive triage indicators, **not** definitive judgments of a student's future."
            )
