"""Page 5: Student Support Centre (Human-in-the-Loop Recommendations)."""

import streamlit as st

from member4_dashboard.components.student_form import render_student_input_form
from shared.preprocessing import get_clustering_input, get_dropout_risk_level


def render_support_centre_page(models: dict, metrics: dict) -> None:
    """Render supportive, human-reviewed intervention recommendations."""
    st.subheader("Student Support Centre – Advisor Action Guide")
    st.markdown(
        '<div class="ethics-box"><strong>Human-in-the-Loop Policy:</strong> All recommendations below '
        'are <strong>supportive suggestions for human advisor review</strong>, never automated '
        'disciplinary or enrollment decisions.</div>',
        unsafe_allow_html=True,
    )

    is_valid, errors, df_row, raw_record = render_student_input_form(key_prefix="sup")
    if not is_valid:
        for err in errors:
            st.error(err)
        return

    if st.button("Generate Supportive Action Plan", type="primary", key="btn_support_plan"):
        pred_grade = float(models["regression"].predict(df_row)[0])
        cls_model = models["classification"]
        probs = cls_model.predict_proba(df_row)[0]
        prob_map = {c: float(p) for c, p in zip(cls_model.classes_, probs)}
        dropout_prob = prob_map.get("Dropout", 0.0)
        risk_label, _ = get_dropout_risk_level(dropout_prob)

        x_clu = get_clustering_input(df_row)
        cluster_id = int(models["clustering"].predict(models["scaler"].transform(x_clu))[0])
        cluster_name = metrics["m3"]["cluster_names"].get(str(cluster_id), f"Cluster {cluster_id}")

        c1, c2, c3 = st.columns(3)
        c1.metric("Predicted 2nd Sem Grade", f"{max(0.0, min(20.0, pred_grade)):.2f} / 20")
        c2.metric("Dropout Risk Indicator", risk_label, f"{dropout_prob * 100:.1f}% prob")
        c3.metric("Engagement Pattern", cluster_name)

        st.markdown("### Recommended Support Pathways")
        recommendations = []

        if dropout_prob >= 0.30 or raw_record["Curricular units 1st sem (approved)"] < raw_record["Curricular units 1st sem (enrolled)"]:
            recommendations.append(
                ("Academic Mentoring", "Pair student with a faculty mentor or senior peer tutor for structured 1st-to-2nd semester transition.")
            )
        if raw_record["Curricular units 1st sem (without evaluations)"] > 0 or raw_record["Curricular units 1st sem (evaluations)"] < raw_record["Curricular units 1st sem (enrolled)"]:
            recommendations.append(
                ("Attendance & Evaluation Follow-Up", "Advisor outreach to understand barriers to attending scheduled assessments and labs.")
            )
        if raw_record["Curricular units 1st sem (grade)"] < 11.0 or pred_grade < 11.0:
            recommendations.append(
                ("Subject-Specific Assistance", "Enroll in foundational bridge workshops, study groups, and formative practice sessions.")
            )
        if raw_record["Tuition fees up to date"] == 0 or raw_record["Debtor"] == 1:
            recommendations.append(
                ("Financial-Support Referral", "Connect with the institution's Financial Aid Office for scholarship, fee-installment, or emergency grant options.")
            )
        if dropout_prob >= 0.60:
            recommendations.append(
                ("Counselling & Wellbeing Support", "Offer confidential student counselling and workload planning support.")
            )

        if not recommendations:
            recommendations.append(
                ("Continued Enrichment", "Student indicators look strong. Encourage research projects, peer-mentor volunteering, and career advising.")
            )

        for title, desc in recommendations:
            st.markdown(
                f'<div class="section-card"><strong>{title}</strong><br><span style="color:#475569;">{desc}</span></div>',
                unsafe_allow_html=True,
            )
