# ShikshaSetu – Bridging Students to Success

> **"Predict Early. Support Better. Help Every Student Succeed."**

**Hackathon Track:** Machine Learning Hackathon – Problem Statement 06 (Student Dropout Detection and Academic Support)  
**Social Cause:** Inclusive and Equitable Education  
**Dataset:** [UCI Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success) (4,424 records, 37 columns)

---

## Project Architecture & 4-Member Separation

- **`member1_regression/`** – Academic Outcome Prediction (Ridge, Random Forest, Gradient Boosting Regressors -> `Curricular units 2nd sem (grade)`)
- **`member2_classification/`** – Early-Warning Dropout Detection (Logistic Regression, Random Forest, HistGradientBoosting -> `Target`)
- **`member3_clustering/`** – Student Profile Clustering (StandardScaler, K-Means `K=2..8`, Elbow Method, Silhouette Score, 2D PCA)
- **`member4_dashboard/`** – Integrated Streamlit Dashboard (9 views including What-If Simulator, Student Support Centre, and 4 Independent Member Labs)
- **`shared/`** – Centralized schema, dataset loader, validation, and model contracts
- **`documentation/`** – Project report, architecture, member contributions, and ethical guardrails

---

## Quick Start (Windows)

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run Each Member Module Independently
```powershell
python member1_regression/regression.py
python member2_classification/classification.py
python member3_clustering/clustering.py
```

### 3. Launch Integrated Dashboard
```powershell
streamlit run member4_dashboard/app.py
```
Or simply double-click **`run_project.bat`**.

---

## Ethical Commitment
ShikshaSetu is designed to **support students, never to punish or label them**. All predictions are early-warning indicators for human advisor review, not guaranteed outcomes.
