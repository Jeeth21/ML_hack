"""Member 3 Clustering service."""

from typing import Any, Dict, List
import pandas as pd

from backend.config import CLUSTERING_FEATURES
from backend.schemas import ClusteringPredictionResponse, StudentFeaturesRequest
from backend.services.model_loader import registry


def predict_student_cluster(payload: StudentFeaturesRequest) -> ClusteringPredictionResponse:
    """Assign student to a K-Means cluster and compute 2D PCA coordinates."""
    record = payload.to_model_dict()
    df_cluster = pd.DataFrame([{feat: record[feat] for feat in CLUSTERING_FEATURES}])

    scaler = registry.models["scaler"]
    kmeans = registry.models["clustering"]
    pca = registry.models["pca"]

    # Transform using numpy array to match how scaler was fitted
    x_scaled = scaler.transform(df_cluster.to_numpy())
    cluster_id = int(kmeans.predict(x_scaled)[0])
    pca_coords = [round(float(v), 4) for v in pca.transform(x_scaled)[0]]

    m3 = registry.metrics["clustering"]
    cluster_label = m3["cluster_names"].get(str(cluster_id), f"Cluster {cluster_id}")

    profile_match = registry.cluster_profiles[registry.cluster_profiles["Cluster"] == cluster_id]
    profile_dict: Dict[str, Any] = (
        profile_match.iloc[0].to_dict() if not profile_match.empty else {}
    )

    return ClusteringPredictionResponse(
        assigned_cluster=cluster_id,
        cluster_label=cluster_label,
        pca_coordinates=pca_coords,
        cluster_profile=profile_dict,
        description=(
            f"Assigned to Cluster {cluster_id} ({cluster_label}) based on 11 academic and "
            "engagement indicators. This describes current patterns, not a permanent student identity."
        ),
    )


def get_clustering_summary() -> Dict[str, Any]:
    """Return K-Means evaluation summary and cluster profile table."""
    m3 = registry.metrics["clustering"]
    return {
        "selected_k": m3["selected_k"],
        "silhouette_score": m3["selected_k_silhouette_score"],
        "total_students": m3["total_students"],
        "pca_explained_variance_ratio": m3["pca_explained_variance_ratio"],
        "k_evaluations": m3["k_evaluations"],
        "cluster_names": m3["cluster_names"],
        "cluster_profiles": registry.cluster_profiles.to_dict(orient="records"),
    }


def get_clustering_points(limit: int = 800) -> Dict[str, Any]:
    """Return deterministic stratified/uniform sample of actual PCA coordinates & cluster labels."""
    df_pts = registry.cluster_points
    total = len(df_pts)
    safe_limit = max(50, min(limit, total))

    if safe_limit < total:
        sampled = df_pts.sample(n=safe_limit, random_state=42)
        is_sampled = True
    else:
        sampled = df_pts
        is_sampled = False

    cols = [
        "Cluster",
        "Pattern_Label",
        "PCA_1",
        "PCA_2",
        "Curricular units 1st sem (grade)",
        "Curricular units 1st sem (approved)",
        "Admission grade",
    ]
    records: List[Dict[str, Any]] = sampled[cols].rename(
        columns={
            "Curricular units 1st sem (grade)": "sem1_grade",
            "Curricular units 1st sem (approved)": "sem1_approved",
            "Admission grade": "admission_grade",
        }
    ).to_dict(orient="records")

    return {
        "total_records": total,
        "returned_records": len(records),
        "is_sampled": is_sampled,
        "points": records,
    }
