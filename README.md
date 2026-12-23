# ShikshaSetu – Bridging Students to Success

> **"Predict Early. Support Better. Help Every Student Succeed."**

**Hackathon Track:** Machine Learning Hackathon – Problem Statement 06 (Student Dropout Detection and Academic Support)  
**Social Cause:** Inclusive and Equitable Education  
**Dataset:** [UCI Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success) (4,424 records, 37 columns)

---

## Full-Stack Architecture (v2.0)

```
React + TypeScript + Tailwind + Three.js (frontend/, port 5173)
        │
        │  Axios REST API (VITE_API_BASE_URL)
        ▼
FastAPI + Pydantic + Uvicorn (backend/, port 8000)
        │
        │  Loaded once at startup via Joblib (no retraining)
        ▼
Existing Four-Member Scikit-learn Pipelines
  ├── member1_regression/models/regression_model.pkl
  ├── member2_classification/models/dropout_model.pkl
  └── member3_clustering/models/{clustering_model,scaler,pca_transformer}.pkl
```

### Legacy Streamlit Dashboard (Preserved)
The original Member 4 Streamlit application is preserved in `member4_dashboard/app.py`:
```powershell
streamlit run member4_dashboard/app.py
```

---

## Four-Member Work Distribution & Actual Results

1. **Member 1 (`member1_regression/`) – Academic Outcome Prediction**
   - Algorithms: Ridge Regression, Random Forest Regressor, Gradient Boosting Regressor (`Curricular units 2nd sem (grade)`)
   - Selected: **Ridge Regression** (Test RMSE: `2.6403`, Test MAE: `1.5645`, Test R²: `0.7425`)
   - Run independently: `python member1_regression/regression.py`

2. **Member 2 (`member2_classification/`) – Student Outcome Classification**
   - Algorithms: Logistic Regression, Random Forest Classifier, HistGradientBoosting Classifier (`Dropout`, `Enrolled`, `Graduate`, `class_weight='balanced'`)
   - Selected: **Logistic Regression** (Test Accuracy: `0.6994`, Dropout Precision: `0.7823`, Dropout Recall: `0.6831`, Dropout F1: `0.7293`)
   - Run independently: `python member2_classification/classification.py`

3. **Member 3 (`member3_clustering/`) – Student Profile Clustering**
   - Method: `StandardScaler` + `KMeans` (`K=2..8`) + 2D `PCA` (Target excluded)
   - Selected: **`K = 3`** (Silhouette Score: `0.3260`) — Strong (`76.92%`), Moderate (`6.37%`), Additional Academic Support Recommended (`16.70%`)
   - Run independently: `python member3_clustering/clustering.py`

4. **Member 4 (`backend/`, `frontend/`, legacy `member4_dashboard/`) – Full-Stack Integration & 3D Visualization**
   - **FastAPI Backend:** `/api/health`, `/api/dashboard/stats`, `/api/predict/regression`, `/api/predict/classification`, `/api/predict/clustering`, `/api/clustering/summary`, `/api/clustering/points`, `/api/models/metrics`
   - **React + Three.js Frontend:** 9 routes including 3D Digital Campus (`CampusScene`), 3D Student Cluster Network (`ClusterScene` using actual PCA + K-Means), 3D Prediction Probability View (`PredictionScene`), Recharts analytics, and the **Student Support What-If Simulator**.

---

## Running the Upgraded Project (Windows PowerShell)

### Terminal 1 – FastAPI Backend (`http://localhost:8000`)
```powershell
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```
Swagger API Docs: `http://localhost:8000/docs`

### Terminal 2 – React + Three.js Frontend (`http://localhost:5173`)
```powershell
cd frontend
npm install
npm run dev
```

Or double-click **`run_project.bat`** to launch both terminals automatically.

---

## Ethical Considerations & Limitations
- ShikshaSetu is designed to **support students, never to punish or label them**.
- Predictions are statistical indicators, not guaranteed outcomes.
- Human advisor review is required before any intervention.
- The What-If Simulator explores hypothetical inputs without modifying `dataset/data.csv` and does not prove causal intervention effectiveness.
