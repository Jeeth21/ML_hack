"""Page 2: Academic Prediction (Member 1 Regression Integration)."""

import numpy as np
import pandas as pd
import streamlit as st

from member4_dashboard.components.student_form import render_student_input_form


def render_academic_prediction_page(models: dict, metrics: dict) -> None:
    """Render Member 1's regression prediction workflow."""
    st.subheader("Academic Performance Prediction (Member 1 Model)")
    st.caption(
        "Predicts a student's 2nd-semester grade (0–20 scale) using admission, demographic, "
        "and 1st-semester academic indicators."
    )

    is_valid, errors, df_row, raw_record = render_student_input_form(key_prefix="reg")

    if not is_valid:
        for err in errors:
            st.error(err)
        return

    if st.button("Predict 2nd Semester Grade", type="primary", key="btn_predict_grade"):
        reg_model = models["regression"]
        raw_pred = float(reg_model.predict(df_row)[0])
        clipped_pred = float(np.clip(raw_pred, 0.0, 20.0))
        st.session_state["last_student_df"] = df_row
        st.session_state["last_student_record"] = raw_record

        m1_info = metrics["m1"]
        best_m = m1_info["best_metrics"]

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">Predicted 2nd Sem Grade</div>'
                f'<p class="kpi-value">{clipped_pred:.2f} / 20</p>'
                f'<div class="kpi-sub">1st Sem Grade: {raw_record["Curricular units 1st sem (grade)"]:.2f}</div></div>',
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#1D4ED8;"><div class="kpi-label">Active Model</div>'
                f'<p class="kpi-value" style="font-size:1.25rem;">{m1_info["selected_model"]}</p>'
                f'<div class="kpi-sub">Test R²: {best_m["Test_R2"]} | MAE: {best_m["Test_MAE"]}</div></div>',
                unsafe_allow_html=True,
            )
        with c3:
            delta = clipped_pred - float(raw_record["Curricular units 1st sem (grade)"])
            st.markdown(
                f'<div class="kpi-card" style="border-top-color:#059669;"><div class="kpi-label">Expected Trajectory</div>'
                f'<p class="kpi-value">{delta:+.2f}</p>'
                f'<div class="kpi-sub">Change vs 1st Sem Grade</div></div>',
                unsafe_allow_html=True,
            )

        st.markdown("#### Input Summary")
        summary_items = {
            "1st Sem Enrolled": raw_record["Curricular units 1st sem (enrolled)"],
            "1st Sem Approved": raw_record["Curricular units 1st sem (approved)"],
            "1st Sem Grade": raw_record["Curricular units 1st sem (grade)"],
            "Admission Grade": raw_record["Admission grade"],
            "Tuition Fees Up to Date": "Yes" if raw_record["Tuition fees up to date"] == 1 else "No",
            "Scholarship Holder": "Yes" if raw_record["Scholarship holder"] == 1 else "No",
        }
        st.dataframe(pd.DataFrame([summary_items]), use_container_width=True, hide_index=True)

        st.markdown(
            '<div class="ethics-box"><strong>Interpretation Note:</strong> This grade estimate is an '
            'indicator based on historical patterns, not a guaranteed outcome.</div>',
            unsafe_allow_html=True,
        )
