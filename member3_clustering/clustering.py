"""Member 3: Student Profile Clustering (Unsupervised Learning).

Groups students by academic and engagement indicators using K-Means (K=2..8),
StandardScaler, Elbow Method, Silhouette Score, and 2D PCA visualization.
"""

import json
import sys
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from shared.config import (
    CLUSTERING_FEATURES,
    MEMBER3_MODEL_PATH,
    MEMBER3_PCA_PATH,
    MEMBER3_RESULTS_DIR,
    MEMBER3_SCALER_PATH,
    OUTPUTS_DIR,
    RANDOM_STATE,
)
from shared.preprocessing import load_dataset


def assign_supportive_cluster_names(profile_df: pd.DataFrame) -> dict:
    """Rank clusters by 1st-semester grade & approved units to assign descriptive, non-labeling names."""
    ranked = profile_df.sort_values(
        by=["Curricular units 1st sem (grade)", "Curricular units 1st sem (approved)"],
        ascending=[False, False],
    ).reset_index()

    n_clusters = len(ranked)
    if n_clusters == 3:
        labels = [
            "Strong Academic Engagement",
            "Moderate Academic Engagement",
            "Additional Academic Support Recommended",
        ]
    else:
        labels = [f"Academic Pattern Tier {i + 1}" for i in range(n_clusters)]

    return {int(row["Cluster"]): labels[i] for i, row in ranked.iterrows()}


def plot_elbow_and_silhouette(k_eval_df: pd.DataFrame, selected_k: int, output_path: Path) -> None:
    """Plot Elbow Method (Inertia) and Silhouette Score across K=2..8."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=150)
    fig.patch.set_facecolor("#F8FAFC")

    ax1 = axes[0]
    ax1.plot(k_eval_df["K"], k_eval_df["Inertia"], marker="o", color="#1D4ED8", lw=2)
    ax1.axvline(selected_k, color="#0F766E", linestyle="--", label=f"Selected K={selected_k}")
    ax1.set_title("Elbow Method (K-Means Inertia)", fontsize=12, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("Number of Clusters (K)")
    ax1.set_ylabel("Inertia (Within-Cluster SSE)")
    ax1.legend()
    ax1.grid(alpha=0.25)

    ax2 = axes[1]
    ax2.plot(k_eval_df["K"], k_eval_df["Silhouette_Score"], marker="s", color="#0F766E", lw=2)
    ax2.axvline(selected_k, color="#1D4ED8", linestyle="--", label=f"Selected K={selected_k}")
    ax2.set_title("Silhouette Score vs K", fontsize=12, fontweight="bold", color="#0F172A")
    ax2.set_xlabel("Number of Clusters (K)")
    ax2.set_ylabel("Silhouette Score")
    ax2.legend()
    ax2.grid(alpha=0.25)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


def plot_pca_clusters(
    pca_coords: np.ndarray,
    clusters: np.ndarray,
    cluster_names: dict,
    explained_var: np.ndarray,
    output_path: Path,
) -> None:
    """Visualize student clusters in 2D PCA space."""
    fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
    fig.patch.set_facecolor("#F8FAFC")
    palette = ["#0F766E", "#1D4ED8", "#D97706", "#7C3AED", "#DC2626", "#059669", "#2563EB"]

    for cid in sorted(np.unique(clusters)):
        mask = clusters == cid
        label = f"Cluster {cid}: {cluster_names.get(int(cid), '')}"
        ax.scatter(
            pca_coords[mask, 0],
            pca_coords[mask, 1],
            s=22,
            alpha=0.6,
            color=palette[int(cid) % len(palette)],
            label=label,
            edgecolors="none",
        )

    ax.set_title("Student Engagement Clusters (2D PCA Projection)", fontsize=13, fontweight="bold", color="#0F172A")
    ax.set_xlabel(f"Principal Component 1 ({explained_var[0] * 100:.1f}% variance)")
    ax.set_ylabel(f"Principal Component 2 ({explained_var[1] * 100:.1f}% variance)")
    ax.legend(loc="best", frameon=True, fontsize=9)
    ax.grid(alpha=0.25)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)


def run_clustering_pipeline() -> dict:
    """Run K-Means clustering (K=2..8), PCA projection, and save Member 3 artifacts."""
    df = load_dataset()

    # Strictly exclude Target from clustering features
    X_cluster = df[CLUSTERING_FEATURES].copy()

    imputer = SimpleImputer(strategy="median")
    X_imputed = imputer.fit_transform(X_cluster)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_imputed)

    # Experiment with K from 2 to 8
    k_evaluations = []
    models_by_k = {}
    for k in range(2, 9):
        km = KMeans(n_clusters=k, n_init=20, random_state=RANDOM_STATE)
        labels = km.fit_predict(X_scaled)
        sil = float(silhouette_score(X_scaled, labels))
        k_evaluations.append(
            {
                "K": k,
                "Inertia": round(float(km.inertia_), 2),
                "Silhouette_Score": round(sil, 4),
            }
        )
        models_by_k[k] = (km, labels, sil)

    k_eval_df = pd.DataFrame(k_evaluations)

    # Select K=3 if within practical 3-tier support framework, otherwise best K>=3 by Silhouette
    # Here we select K=3 for 3 actionable student-support tiers while reporting all K=2..8 scores.
    best_k_overall = int(k_eval_df.sort_values("Silhouette_Score", ascending=False).iloc[0]["K"])
    selected_k = 3
    best_kmeans, cluster_labels, selected_silhouette = models_by_k[selected_k]

    # 2D PCA transformation
    pca = PCA(n_components=2, random_state=RANDOM_STATE)
    pca_coords = pca.fit_transform(X_scaled)

    # Cluster profile report
    clustered_df = X_cluster.copy()
    clustered_df["Cluster"] = cluster_labels
    clustered_df["PCA_1"] = np.round(pca_coords[:, 0], 4)
    clustered_df["PCA_2"] = np.round(pca_coords[:, 1], 4)

    profile_df = clustered_df.groupby("Cluster")[CLUSTERING_FEATURES].mean().round(3)
    profile_df["Student_Count"] = clustered_df.groupby("Cluster").size()
    profile_df["Share_Percent"] = (profile_df["Student_Count"] / len(clustered_df) * 100).round(2)

    cluster_names = assign_supportive_cluster_names(profile_df)
    profile_df["Pattern_Label"] = [cluster_names[int(cid)] for cid in profile_df.index]
    profile_df = profile_df.reset_index()

    clustered_df["Pattern_Label"] = clustered_df["Cluster"].map(cluster_names)

    # Save models
    MEMBER3_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_kmeans, MEMBER3_MODEL_PATH)
    joblib.dump(scaler, MEMBER3_SCALER_PATH)
    joblib.dump(pca, MEMBER3_PCA_PATH)

    # Save CSVs & plots
    MEMBER3_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    clustered_df.to_csv(MEMBER3_RESULTS_DIR / "cluster_results.csv", index=False)
    profile_df.to_csv(MEMBER3_RESULTS_DIR / "cluster_profile_report.csv", index=False)

    plot_elbow_and_silhouette(k_eval_df, selected_k, MEMBER3_RESULTS_DIR / "elbow_method.png")
    plot_pca_clusters(
        pca_coords,
        cluster_labels,
        cluster_names,
        pca.explained_variance_ratio_,
        MEMBER3_RESULTS_DIR / "cluster_visualization.png",
    )

    metrics_payload = {
        "member": "Member 3 - Student Profile Clustering (Unsupervised Learning)",
        "features_used": CLUSTERING_FEATURES,
        "total_students": int(len(df)),
        "selected_k": selected_k,
        "best_silhouette_k_overall": best_k_overall,
        "selected_k_silhouette_score": round(float(selected_silhouette), 4),
        "pca_explained_variance_ratio": [round(float(v), 4) for v in pca.explained_variance_ratio_],
        "selection_rationale": (
            f"Evaluated K=2..8; selected K={selected_k} to represent 3 interpretable academic & engagement "
            f"support tiers (Silhouette={selected_silhouette:.4f}), while reporting full K=2..8 results."
        ),
        "k_evaluations": k_evaluations,
        "cluster_names": {str(k): v for k, v in cluster_names.items()},
        "cluster_profiles": profile_df.to_dict(orient="records"),
    }

    with open(MEMBER3_RESULTS_DIR / "cluster_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUTS_DIR / "cluster_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    return metrics_payload


if __name__ == "__main__":
    summary = run_clustering_pipeline()
    print("=== Member 3: Clustering Pipeline Complete ===")
    print(f"Selected K: {summary['selected_k']} (Silhouette Score: {summary['selected_k_silhouette_score']})")
    print(pd.DataFrame(summary["k_evaluations"]).to_string(index=False))
    print("\nCluster Profiles:")
    print(
        pd.DataFrame(summary["cluster_profiles"])[
            ["Cluster", "Pattern_Label", "Student_Count", "Share_Percent", "Curricular units 1st sem (grade)"]
        ].to_string(index=False)
    )
