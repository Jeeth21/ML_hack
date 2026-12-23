"""Automated API tests for ShikshaSetu FastAPI backend."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fastapi.testclient import TestClient

from backend.main import app


SAMPLE_STUDENT = {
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
}


def test_all_backend_endpoints():
    with TestClient(app) as client:
        # 1. Health
        r_health = client.get("/api/health")
        assert r_health.status_code == 200
        health_data = r_health.json()
        assert health_data["status"] == "ok"
        assert health_data["all_models_loaded"] is True

        # 2. Dashboard stats
        r_dash = client.get("/api/dashboard/stats")
        assert r_dash.status_code == 200
        dash = r_dash.json()
        assert dash["total_students"] == 4424
        assert dash["graduate_count"] == 2209
        assert dash["dropout_count"] == 1421
        assert dash["enrolled_count"] == 794

        # 3. Regression prediction
        r_reg = client.post("/api/predict/regression", json=SAMPLE_STUDENT)
        assert r_reg.status_code == 200
        reg = r_reg.json()
        assert 0.0 <= reg["predicted_grade"] <= 20.0
        assert reg["model_name"] == "Ridge Regression"

        # 4. Classification prediction
        r_cls = client.post("/api/predict/classification", json=SAMPLE_STUDENT)
        assert r_cls.status_code == 200
        cls_data = r_cls.json()
        assert cls_data["predicted_outcome"] in ["Dropout", "Enrolled", "Graduate"]
        assert "Dropout" in cls_data["probabilities"]

        # 5. Clustering prediction + summary + points
        r_clu = client.post("/api/predict/clustering", json=SAMPLE_STUDENT)
        assert r_clu.status_code == 200
        clu = r_clu.json()
        assert clu["assigned_cluster"] in [0, 1, 2]
        assert len(clu["pca_coordinates"]) == 2

        r_sum = client.get("/api/clustering/summary")
        assert r_sum.status_code == 200
        assert r_sum.json()["selected_k"] == 3

        r_pts = client.get("/api/clustering/points?limit=300")
        assert r_pts.status_code == 200
        assert r_pts.json()["returned_records"] == 300

        # 6. Model metrics
        r_met = client.get("/api/models/metrics")
        assert r_met.status_code == 200
        met = r_met.json()
        assert "regression" in met and "classification" in met and "clustering" in met

        # 7. Invalid input validation (approved > enrolled)
        bad_student = dict(SAMPLE_STUDENT)
        bad_student["Curricular units 1st sem (approved)"] = 10
        bad_student["Curricular units 1st sem (enrolled)"] = 6
        r_bad = client.post("/api/predict/regression", json=bad_student)
        assert r_bad.status_code == 422


if __name__ == "__main__":
    test_all_backend_endpoints()
    print("ALL BACKEND API TESTS PASSED")
