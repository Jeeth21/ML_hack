"""Reusable, validated student input form for ShikshaSetu dashboard."""

from typing import Dict, Tuple, Union
import pandas as pd
import streamlit as st

from shared.config import (
    ATTENDANCE_LABELS,
    COURSE_LABELS,
    GENDER_LABELS,
    MARITAL_STATUS_LABELS,
    YES_NO_LABELS,
)
from shared.preprocessing import validate_student_input


PRESET_PROFILES: Dict[str, Dict[str, Union[int, float]]] = {
    "High-Engagement Student": {
        "Marital status": 1,
        "Application mode": 1,
        "Application order": 1,
        "Course": 9500,
        "Daytime/evening attendance": 1,
        "Previous qualification": 1,
        "Previous qualification (grade)": 142.0,
        "Nacionality": 1,
        "Mother's qualification": 1,
        "Father's qualification": 1,
        "Mother's occupation": 4,
        "Father's occupation": 4,
        "Admission grade": 140.0,
        "Displaced": 0,
        "Educational special needs": 0,
        "Debtor": 0,
        "Tuition fees up to date": 1,
        "Gender": 0,
        "Scholarship holder": 1,
        "Age at enrollment": 19,
        "International": 0,
        "Curricular units 1st sem (credited)": 0,
        "Curricular units 1st sem (enrolled)": 6,
        "Curricular units 1st sem (evaluations)": 6,
        "Curricular units 1st sem (approved)": 6,
        "Curricular units 1st sem (grade)": 14.5,
        "Curricular units 1st sem (without evaluations)": 0,
        "Unemployment rate": 10.8,
        "Inflation rate": 1.4,
        "GDP": 1.74,
    },
    "Moderate-Risk Student": {
        "Marital status": 1,
        "Application mode": 17,
        "Application order": 2,
        "Course": 9147,
        "Daytime/evening attendance": 1,
        "Previous qualification": 1,
        "Previous qualification (grade)": 122.0,
        "Nacionality": 1,
        "Mother's qualification": 19,
        "Father's qualification": 19,
        "Mother's occupation": 5,
        "Father's occupation": 7,
        "Admission grade": 118.0,
        "Displaced": 1,
        "Educational special needs": 0,
        "Debtor": 0,
        "Tuition fees up to date": 1,
        "Gender": 1,
        "Scholarship holder": 0,
        "Age at enrollment": 22,
        "International": 0,
        "Curricular units 1st sem (credited)": 0,
        "Curricular units 1st sem (enrolled)": 6,
        "Curricular units 1st sem (evaluations)": 7,
        "Curricular units 1st sem (approved)": 3,
        "Curricular units 1st sem (grade)": 11.2,
        "Curricular units 1st sem (without evaluations)": 1,
        "Unemployment rate": 12.4,
        "Inflation rate": 0.5,
        "GDP": 1.79,
    },
    "Higher-Risk Student (Needs Early Support)": {
        "Marital status": 1,
        "Application mode": 39,
        "Application order": 1,
        "Course": 9119,
        "Daytime/evening attendance": 1,
        "Previous qualification": 1,
        "Previous qualification (grade)": 115.0,
        "Nacionality": 1,
        "Mother's qualification": 37,
        "Father's qualification": 37,
        "Mother's occupation": 9,
        "Father's occupation": 9,
        "Admission grade": 110.0,
        "Displaced": 1,
        "Educational special needs": 0,
        "Debtor": 1,
        "Tuition fees up to date": 0,
        "Gender": 1,
        "Scholarship holder": 0,
        "Age at enrollment": 26,
        "International": 0,
        "Curricular units 1st sem (credited)": 0,
        "Curricular units 1st sem (enrolled)": 6,
        "Curricular units 1st sem (evaluations)": 4,
        "Curricular units 1st sem (approved)": 1,
        "Curricular units 1st sem (grade)": 8.5,
        "Curricular units 1st sem (without evaluations)": 2,
        "Unemployment rate": 13.9,
        "Inflation rate": -0.3,
        "GDP": -1.7,
    },
}


def render_student_input_form(key_prefix: str = "main") -> Tuple[bool, list, pd.DataFrame, dict]:
    """Render student input form, validate inputs, and return (is_valid, errors, df_row, raw_dict)."""
    preset_choice = st.selectbox(
        "Load Sample Student Profile (or customize below)",
        options=list(PRESET_PROFILES.keys()),
        key=f"{key_prefix}_preset",
    )
    defaults = PRESET_PROFILES[preset_choice]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1st Semester Academic & Engagement")
        sem1_enrolled = st.number_input(
            "1st Sem Units Enrolled", min_value=0, max_value=30, value=int(defaults["Curricular units 1st sem (enrolled)"]), key=f"{key_prefix}_enr"
        )
        sem1_eval = st.number_input(
            "1st Sem Evaluations Attended", min_value=0, max_value=50, value=int(defaults["Curricular units 1st sem (evaluations)"]), key=f"{key_prefix}_eval"
        )
        sem1_approved = st.number_input(
            "1st Sem Units Approved (Passed)", min_value=0, max_value=30, value=int(defaults["Curricular units 1st sem (approved)"]), key=f"{key_prefix}_app"
        )
        sem1_grade = st.number_input(
            "1st Sem Average Grade (0–20)", min_value=0.0, max_value=20.0, value=float(defaults["Curricular units 1st sem (grade)"]), step=0.1, key=f"{key_prefix}_grd"
        )
        sem1_no_eval = st.number_input(
            "1st Sem Units Without Evaluations", min_value=0, max_value=30, value=int(defaults["Curricular units 1st sem (without evaluations)"]), key=f"{key_prefix}_noev"
        )
        sem1_credited = st.number_input(
            "1st Sem Units Credited", min_value=0, max_value=30, value=int(defaults["Curricular units 1st sem (credited)"]), key=f"{key_prefix}_cred"
        )

    with col2:
        st.markdown("#### Admission & Financial Indicators")
        admission_grade = st.number_input(
            "Admission Grade (0–200)", min_value=0.0, max_value=200.0, value=float(defaults["Admission grade"]), step=0.5, key=f"{key_prefix}_adm"
        )
        prev_grade = st.number_input(
            "Previous Qualification Grade (0–200)", min_value=0.0, max_value=200.0, value=float(defaults["Previous qualification (grade)"]), step=0.5, key=f"{key_prefix}_prevg"
        )
        age = st.number_input(
            "Age at Enrollment", min_value=15, max_value=80, value=int(defaults["Age at enrollment"]), key=f"{key_prefix}_age"
        )
        course_options = list(COURSE_LABELS.keys())
        course_idx = course_options.index(int(defaults["Course"])) if int(defaults["Course"]) in course_options else 0
        course = st.selectbox(
            "Course / Program",
            options=course_options,
            index=course_idx,
            format_func=lambda c: f"{COURSE_LABELS[c]} ({c})",
            key=f"{key_prefix}_course",
        )
        tuition = st.selectbox(
            "Tuition Fees Up to Date",
            options=[1, 0],
            index=0 if defaults["Tuition fees up to date"] == 1 else 1,
            format_func=lambda x: YES_NO_LABELS[x],
            key=f"{key_prefix}_tuit",
        )
        scholarship = st.selectbox(
            "Scholarship Holder",
            options=[1, 0],
            index=0 if defaults["Scholarship holder"] == 1 else 1,
            format_func=lambda x: YES_NO_LABELS[x],
            key=f"{key_prefix}_schol",
        )
        debtor = st.selectbox(
            "Debtor Status",
            options=[0, 1],
            index=0 if defaults["Debtor"] == 0 else 1,
            format_func=lambda x: YES_NO_LABELS[x],
            key=f"{key_prefix}_debt",
        )

    with st.expander("Additional Demographic & Socioeconomic Context (Optional)", expanded=False):
        c1, c2, c3 = st.columns(3)
        with c1:
            attendance = st.selectbox(
                "Attendance Mode", options=[1, 0], index=0 if defaults["Daytime/evening attendance"] == 1 else 1,
                format_func=lambda x: ATTENDANCE_LABELS[x], key=f"{key_prefix}_att"
            )
            gender = st.selectbox(
                "Gender", options=[0, 1], index=0 if defaults["Gender"] == 0 else 1,
                format_func=lambda x: GENDER_LABELS[x], key=f"{key_prefix}_gen"
            )
            marital = st.selectbox(
                "Marital Status", options=list(MARITAL_STATUS_LABELS.keys()),
                index=list(MARITAL_STATUS_LABELS.keys()).index(int(defaults["Marital status"])),
                format_func=lambda x: MARITAL_STATUS_LABELS[x], key=f"{key_prefix}_mar"
            )
        with c2:
            displaced = st.selectbox(
                "Displaced Student", options=[0, 1], index=0 if defaults["Displaced"] == 0 else 1,
                format_func=lambda x: YES_NO_LABELS[x], key=f"{key_prefix}_disp"
            )
            special_needs = st.selectbox(
                "Educational Special Needs", options=[0, 1], index=0 if defaults["Educational special needs"] == 0 else 1,
                format_func=lambda x: YES_NO_LABELS[x], key=f"{key_prefix}_spec"
            )
            international = st.selectbox(
                "International Student", options=[0, 1], index=0 if defaults["International"] == 0 else 1,
                format_func=lambda x: YES_NO_LABELS[x], key=f"{key_prefix}_intl"
            )
        with c3:
            unemp = st.number_input("Unemployment Rate (%)", value=float(defaults["Unemployment rate"]), step=0.1, key=f"{key_prefix}_unemp")
            infl = st.number_input("Inflation Rate (%)", value=float(defaults["Inflation rate"]), step=0.1, key=f"{key_prefix}_infl")
            gdp = st.number_input("GDP Growth (%)", value=float(defaults["GDP"]), step=0.1, key=f"{key_prefix}_gdp")

    record = {
        "Marital status": int(marital),
        "Application mode": int(defaults["Application mode"]),
        "Application order": int(defaults["Application order"]),
        "Course": int(course),
        "Daytime/evening attendance": int(attendance),
        "Previous qualification": int(defaults["Previous qualification"]),
        "Previous qualification (grade)": float(prev_grade),
        "Nacionality": int(defaults["Nacionality"]),
        "Mother's qualification": int(defaults["Mother's qualification"]),
        "Father's qualification": int(defaults["Father's qualification"]),
        "Mother's occupation": int(defaults["Mother's occupation"]),
        "Father's occupation": int(defaults["Father's occupation"]),
        "Admission grade": float(admission_grade),
        "Displaced": int(displaced),
        "Educational special needs": int(special_needs),
        "Debtor": int(debtor),
        "Tuition fees up to date": int(tuition),
        "Gender": int(gender),
        "Scholarship holder": int(scholarship),
        "Age at enrollment": int(age),
        "International": int(international),
        "Curricular units 1st sem (credited)": int(sem1_credited),
        "Curricular units 1st sem (enrolled)": int(sem1_enrolled),
        "Curricular units 1st sem (evaluations)": int(sem1_eval),
        "Curricular units 1st sem (approved)": int(sem1_approved),
        "Curricular units 1st sem (grade)": float(sem1_grade),
        "Curricular units 1st sem (without evaluations)": int(sem1_no_eval),
        "Unemployment rate": float(unemp),
        "Inflation rate": float(infl),
        "GDP": float(gdp),
    }

    is_valid, errors, df_row = validate_student_input(record)
    return is_valid, errors, df_row, record
