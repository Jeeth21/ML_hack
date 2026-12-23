"""Page 1: Home Dashboard."""

import pandas as pd
import plotly.express as px
import streamlit as st


def render_home_page(df: pd.DataFrame) -> None:
    """Render overview KPIs, outcome distribution, academic insights, and ethical pledge."""
    st.subheader("Home Dashboard – Institutional Overview")

    total = len(df)
    counts = df["Target"].value_counts()
    grad_count = int(counts.get("Graduate", 0))
    drop_count = int(counts.get("Dropout", 0))
    enr_count = int(counts.get("Enrolled", 0))

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-label">Total Students</div>'
            f'<p class="kpi-value">{total:,}</p>'
            f'<div class="kpi-sub">UCI Dataset Records</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="kpi-card" style="border-top-color:#059669;"><div class="kpi-label">Graduates</div>'
            f'<p class="kpi-value">{grad_count:,}</p>'
            f'<div class="kpi-sub">{grad_count / total * 100:.1f}% of cohort</div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f'<div class="kpi-card" style="border-top-color:#DC2626;"><div class="kpi-label">Dropouts</div>'
            f'<p class="kpi-value">{drop_count:,}</p>'
            f'<div class="kpi-sub">{drop_count / total * 100:.1f}% of cohort</div></div>',
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f'<div class="kpi-card" style="border-top-color:#1D4ED8;"><div class="kpi-label">Currently Enrolled</div>'
            f'<p class="kpi-value">{enr_count:,}</p>'
            f'<div class="kpi-sub">{enr_count / total * 100:.1f}% of cohort</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="ethics-box"><strong>Ethical Commitment:</strong> ShikshaSetu is designed to '
        '<strong>support students, never to punish or label them</strong>. All model outputs are '
        'early-warning indicators, not guaranteed outcomes. Human advisor review is required before '
        'any academic or financial intervention.</div>',
        unsafe_allow_html=True,
    )

    col_left, col_right = st.columns([1.05, 1.25])

    with col_left:
        outcome_df = counts.reset_index()
        outcome_df.columns = ["Outcome", "Students"]
        fig_pie = px.pie(
            outcome_df,
            names="Outcome",
            values="Students",
            hole=0.52,
            title="Student Outcome Distribution",
            color="Outcome",
            color_discrete_map={
                "Graduate": "#0F766E",
                "Dropout": "#DC2626",
                "Enrolled": "#1D4ED8",
            },
        )
        fig_pie.update_layout(margin=dict(t=45, b=15, l=10, r=10), height=370)
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_right:
        avg_grades = (
            df.groupby("Target")[["Curricular units 1st sem (grade)", "Curricular units 2nd sem (grade)"]]
            .mean()
            .round(2)
            .reset_index()
            .melt(id_vars="Target", var_name="Semester", value_name="Average Grade")
        )
        avg_grades["Semester"] = avg_grades["Semester"].replace(
            {
                "Curricular units 1st sem (grade)": "1st Semester",
                "Curricular units 2nd sem (grade)": "2nd Semester",
            }
        )
        fig_bar = px.bar(
            avg_grades,
            x="Target",
            y="Average Grade",
            color="Semester",
            barmode="group",
            title="Mean Academic Grade by Outcome",
            color_discrete_map={"1st Semester": "#1E3A8A", "2nd Semester": "#0D9488"},
        )
        fig_bar.update_layout(margin=dict(t=45, b=15, l=10, r=10), height=370)
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("### Key Cohort Insights")
    i1, i2, i3 = st.columns(3)
    mean_1st_grad = df.loc[df["Target"] == "Graduate", "Curricular units 1st sem (grade)"].mean()
    mean_1st_drop = df.loc[df["Target"] == "Dropout", "Curricular units 1st sem (grade)"].mean()
    tuition_ok_drop = (
        df.loc[df["Tuition fees up to date"] == 0, "Target"].eq("Dropout").mean() * 100
    )

    with i1:
        st.info(f"**1st-Sem Grade Gap:** Graduates average **{mean_1st_grad:.2f}/20** in 1st semester vs **{mean_1st_drop:.2f}/20** for Dropouts.")
    with i2:
        st.info(f"**Financial Signal:** Among students with overdue tuition fees, **{tuition_ok_drop:.1f}%** experienced dropout — highlighting the value of timely financial-aid referrals.")
    with i3:
        st.info("**Early-Warning Design:** All predictive models rely strictly on admission & 1st-semester indicators (zero 2nd-semester leakage).")
