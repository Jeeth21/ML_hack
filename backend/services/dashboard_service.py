"""Dashboard statistics and insights service."""

from backend.schemas import DashboardStatsResponse
from backend.services.model_loader import registry


def get_dashboard_stats() -> DashboardStatsResponse:
    """Compute real cohort KPIs, outcome distribution, cluster distribution, and insights."""
    df = registry.dataset
    total = int(len(df))
    counts = df["Target"].value_counts()

    grad_count = int(counts.get("Graduate", 0))
    drop_count = int(counts.get("Dropout", 0))
    enr_count = int(counts.get("Enrolled", 0))

    outcome_distribution = [
        {"outcome": "Graduate", "count": grad_count, "percentage": round(grad_count / total * 100, 2)},
        {"outcome": "Dropout", "count": drop_count, "percentage": round(drop_count / total * 100, 2)},
        {"outcome": "Enrolled", "count": enr_count, "percentage": round(enr_count / total * 100, 2)},
    ]

    cluster_distribution = (
        registry.cluster_profiles[["Cluster", "Pattern_Label", "Student_Count", "Share_Percent"]]
        .rename(
            columns={
                "Cluster": "cluster",
                "Pattern_Label": "label",
                "Student_Count": "count",
                "Share_Percent": "percentage",
            }
        )
        .to_dict(orient="records")
    )

    mean_1st_grad = float(df.loc[df["Target"] == "Graduate", "Curricular units 1st sem (grade)"].mean())
    mean_1st_drop = float(df.loc[df["Target"] == "Dropout", "Curricular units 1st sem (grade)"].mean())
    mean_2nd_grad = float(df.loc[df["Target"] == "Graduate", "Curricular units 2nd sem (grade)"].mean())
    mean_2nd_drop = float(df.loc[df["Target"] == "Dropout", "Curricular units 2nd sem (grade)"].mean())
    tuition_overdue_dropout_pct = float(
        df.loc[df["Tuition fees up to date"] == 0, "Target"].eq("Dropout").mean() * 100
    )

    return DashboardStatsResponse(
        total_students=total,
        graduate_count=grad_count,
        dropout_count=drop_count,
        enrolled_count=enr_count,
        outcome_distribution=outcome_distribution,
        cluster_distribution=cluster_distribution,
        academic_insights={
            "mean_1st_sem_grade_graduate": round(mean_1st_grad, 2),
            "mean_1st_sem_grade_dropout": round(mean_1st_drop, 2),
            "mean_2nd_sem_grade_graduate": round(mean_2nd_grad, 2),
            "mean_2nd_sem_grade_dropout": round(mean_2nd_drop, 2),
            "tuition_overdue_dropout_pct": round(tuition_overdue_dropout_pct, 1),
        },
        model_availability=registry.availability(),
    )
