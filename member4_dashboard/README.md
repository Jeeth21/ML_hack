# Member 4 – ShikshaSetu Student Support Dashboard

## 1. What Was Developed
A responsive, multi-page Streamlit application (`app.py`) that integrates the pre-trained Joblib models from Members 1, 2, and 3 **without retraining**.

## 2. Dashboard Pages & Features
1. **Home Dashboard:** Cohort KPIs (4,424 students), outcome distribution, grade comparisons, and ethical pledge.
2. **Academic Prediction:** Member 1 regression model integration with validated student input form.
3. **Dropout Detection:** Member 2 classification model integration with probability distribution, documented risk thresholds (`>=60%`, `30–59%`, `<30%`), and supportive next steps.
4. **Student Clustering:** Member 3 K-Means & 2D PCA integration showing the student's projected cluster position.
5. **Student Support Centre:** Advisor-reviewed mentoring, attendance, subject-support, counselling, and financial-aid referral suggestions.
6. **What-If Simulator:** Interactive hypothetical simulation across all 3 saved models side-by-side (never modifies `dataset/data.csv`).
7. **Model Performance:** Actual evaluation metrics, confusion matrix, Elbow/Silhouette charts.
8. **Team Technical Contributions:** Four independent Member Labs for judge demonstration.
9. **About Our Team:** Team roles, dataset attribution, and ethical guardrails.

## 3. Independent Execution Instructions
Ensure Members 1, 2, and 3 have generated their `.pkl` and `.json` artifacts, then run from the project root:
```powershell
streamlit run member4_dashboard/app.py
```
