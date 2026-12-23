"""Page 7: About Our Team."""

import streamlit as st


def render_about_team_page() -> None:
    """Render team member roles, technical ownership, and ethical principles."""
    st.subheader("About Our Team – Four-Member Work Distribution")
    st.write(
        "ShikshaSetu was built for the Machine Learning Hackathon (Problem Statement 06: "
        "Student Dropout Detection and Academic Support) with clear, independent ownership across four members."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            '<div class="section-card"><h4>Member 1 – Academic Outcome Prediction</h4>'
            '<p><strong>Folder:</strong> <code>member1_regression/</code></p>'
            '<p>Built the leak-free regression pipeline predicting 2nd-semester grades using Ridge, '
            'Random Forest, and Gradient Boosting Regressors evaluated with MAE, RMSE, and R².</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="section-card"><h4>Member 3 – Student Profile Clustering</h4>'
            '<p><strong>Folder:</strong> <code>member3_clustering/</code></p>'
            '<p>Developed unsupervised K-Means clustering (K=2..8) with StandardScaler, Elbow Method, '
            'Silhouette Score evaluation, and 2D PCA visualization.</p></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            '<div class="section-card"><h4>Member 2 – Student Outcome Classification</h4>'
            '<p><strong>Folder:</strong> <code>member2_classification/</code></p>'
            '<p>Built the stratified early-warning classifier (Dropout, Enrolled, Graduate) with '
            'class-balanced weighting, Dropout-focused recall/F1 evaluation, and confusion matrix analysis.</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="section-card"><h4>Member 4 – Integration & Dashboard</h4>'
            '<p><strong>Folder:</strong> <code>member4_dashboard/</code></p>'
            '<p>Integrated all saved models into the ShikshaSetu Streamlit application, including '
            'input validation, Student Support Centre, What-If Simulator, and Member Labs.</p></div>',
            unsafe_allow_html=True,
        )

    st.markdown("### Dataset Attribution & Ethical Guardrails")
    st.info(
        "**Dataset:** UCI Machine Learning Repository – *Predict Students' Dropout and Academic Success* "
        "(4,424 student records, 37 attributes).  \n"
        "**Ethical Guardrail:** ShikshaSetu provides supportive early-warning indicators for human "
        "advisor review. Predictions are never guaranteed outcomes and must never be used to penalize students."
    )
