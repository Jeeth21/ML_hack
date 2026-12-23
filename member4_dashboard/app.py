"""Member 4: ShikshaSetu – Bridging Students to Success (Streamlit Dashboard)."""

import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from member4_dashboard.components.model_loader import (
    load_all_metrics,
    load_all_models,
    load_dashboard_dataset,
)
from member4_dashboard.pages.academic_prediction import render_academic_prediction_page
from member4_dashboard.pages.about_team import render_about_team_page
from member4_dashboard.pages.clustering_view import render_clustering_page
from member4_dashboard.pages.dropout_detection import render_dropout_detection_page
from member4_dashboard.pages.home import render_home_page
from member4_dashboard.pages.model_performance import render_model_performance_page
from member4_dashboard.pages.support_centre import render_support_centre_page
from member4_dashboard.pages.team_labs import render_team_labs_page
from member4_dashboard.pages.what_if_simulator import render_what_if_simulator_page


st.set_page_config(
    page_title="ShikshaSetu – Bridging Students to Success",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

css_path = Path(__file__).resolve().parent / "assets" / "styles.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-title">ShikshaSetu – Bridging Students to Success</div>
        <div class="hero-tagline">Predict Early. Support Better. Help Every Student Succeed.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

PAGES = [
    "Home Dashboard",
    "Academic Prediction",
    "Dropout Detection",
    "Student Clustering",
    "Student Support Centre",
    "What-If Simulator",
    "Model Performance",
    "Team Technical Contributions",
    "About Our Team",
]

with st.sidebar:
    st.markdown("### Navigation")
    selected_page = st.radio("Go to", PAGES, label_visibility="collapsed")
    st.divider()
    st.caption("Problem Statement 06: Student Dropout Detection & Academic Support")
    st.caption("Human review is required before any intervention.")

try:
    df = load_dashboard_dataset()
    models = load_all_models()
    metrics = load_all_metrics()
except Exception as exc:
    st.error(f"Startup Error: {exc}")
    st.stop()

if selected_page == "Home Dashboard":
    render_home_page(df)
elif selected_page == "Academic Prediction":
    render_academic_prediction_page(models, metrics)
elif selected_page == "Dropout Detection":
    render_dropout_detection_page(models, metrics)
elif selected_page == "Student Clustering":
    render_clustering_page(models, metrics)
elif selected_page == "Student Support Centre":
    render_support_centre_page(models, metrics)
elif selected_page == "What-If Simulator":
    render_what_if_simulator_page(models, metrics)
elif selected_page == "Model Performance":
    render_model_performance_page(metrics)
elif selected_page == "Team Technical Contributions":
    render_team_labs_page(models, metrics)
elif selected_page == "About Our Team":
    render_about_team_page()
