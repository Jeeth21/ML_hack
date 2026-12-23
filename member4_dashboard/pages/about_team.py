"""Page 7: About Our Team."""

import streamlit as st


def render_about_team_page() -> None:
    """Render system architecture, technical modules, and ethical principles."""
    st.subheader("About ShikshaSetu – Integrated Technical Modules")
    st.write(
        "ShikshaSetu was built for the Machine Learning Hackathon (Problem Statement 06: "
        "Student Dropout Detection and Academic Support) as one unified system composed of four core modules."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            '<div class="section-card"><h4>Student Performance Prediction</h4>'
            '<p><strong>Module:</strong> <code>member1_regression/</code></p>'
            '<p>Leak-free regression pipeline predicting 2nd-semester grades using Ridge, '
            'Random Forest, and Gradient Boosting Regressors evaluated with MAE, RMSE, and R².</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="section-card"><h4>Student Segmentation &amp; Clustering</h4>'
            '<p><strong>Module:</strong> <code>member3_clustering/</code></p>'
            '<p>Unsupervised K-Means clustering (K=2..8) with StandardScaler, Elbow Method, '
            'Silhouette Score evaluation, and 2D PCA visualization.</p></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            '<div class="section-card"><h4>Student Dropout Risk Analysis</h4>'
            '<p><strong>Module:</strong> <code>member2_classification/</code></p>'
            '<p>Stratified early-warning classifier (Dropout, Enrolled, Graduate) with '
            'class-balanced weighting, Dropout-focused recall/F1 evaluation, and confusion matrix analysis.</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="section-card"><h4>Interactive Dashboard &amp; Student Support</h4>'
            '<p><strong>Module:</strong> <code>member4_dashboard/</code></p>'
            '<p>Integrated decision-support application featuring '
            'input validation, Student Support Centre, What-If Simulator, and Module Labs.</p></div>',
            unsafe_allow_html=True,
        )

    st.markdown("### Dataset Attribution & Ethical Guardrails")
    st.info(
        "**Dataset:** UCI Machine Learning Repository – *Predict Students' Dropout and Academic Success* "
        "(4,424 student records, 37 attributes).  \n"
        "**Ethical Guardrail:** ShikshaSetu provides supportive early-warning indicators for human "
        "advisor review. Predictions are never guaranteed outcomes and must never be used to penalize students."
    )
