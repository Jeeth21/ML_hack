export interface StudentFeaturesPayload {
  "Marital status": number;
  "Application mode": number;
  "Application order": number;
  "Course": number;
  "Daytime/evening attendance": number;
  "Previous qualification": number;
  "Previous qualification (grade)": number;
  "Nacionality": number;
  "Mother's qualification": number;
  "Father's qualification": number;
  "Mother's occupation": number;
  "Father's occupation": number;
  "Admission grade": number;
  "Displaced": number;
  "Educational special needs": number;
  "Debtor": number;
  "Tuition fees up to date": number;
  "Gender": number;
  "Scholarship holder": number;
  "Age at enrollment": number;
  "International": number;
  "Curricular units 1st sem (credited)": number;
  "Curricular units 1st sem (enrolled)": number;
  "Curricular units 1st sem (evaluations)": number;
  "Curricular units 1st sem (approved)": number;
  "Curricular units 1st sem (grade)": number;
  "Curricular units 1st sem (without evaluations)": number;
  "Unemployment rate": number;
  "Inflation rate": number;
  "GDP": number;
}

export interface HealthResponse {
  status: string;
  version: string;
  models_available: Record<string, boolean>;
  all_models_loaded: boolean;
}

export interface DashboardStatsResponse {
  total_students: number;
  graduate_count: number;
  dropout_count: number;
  enrolled_count: number;
  outcome_distribution: Array<{ outcome: string; count: number; percentage: number }>;
  cluster_distribution: Array<{ cluster: number; label: string; count: number; percentage: number }>;
  academic_insights: {
    mean_1st_sem_grade_graduate: number;
    mean_1st_sem_grade_dropout: number;
    mean_2nd_sem_grade_graduate: number;
    mean_2nd_sem_grade_dropout: number;
    tuition_overdue_dropout_pct: number;
  };
  model_availability: Record<string, boolean>;
}

export interface RegressionPredictionResponse {
  predicted_grade: number;
  raw_predicted_grade: number;
  model_name: string;
  test_r2: number;
  test_mae: number;
  test_rmse: number;
  validation_summary: string;
  interpretation: string;
}

export interface ClassificationPredictionResponse {
  predicted_outcome: string;
  probabilities: Record<string, number>;
  confidence: number;
  dropout_probability: number | null;
  risk_indicator: string;
  risk_explanation: string;
  model_name: string;
  supportive_suggestions: string[];
}

export interface ClusteringPredictionResponse {
  assigned_cluster: number;
  cluster_label: string;
  pca_coordinates: [number, number];
  cluster_profile: Record<string, number | string>;
  description: string;
}

export interface ClusterPoint {
  Cluster: number;
  Pattern_Label: string;
  PCA_1: number;
  PCA_2: number;
  sem1_grade: number;
  sem1_approved: number;
  admission_grade: number;
}

export interface ClusteringPointsResponse {
  total_records: number;
  returned_records: number;
  is_sampled: boolean;
  points: ClusterPoint[];
}

export interface ClusteringSummaryResponse {
  selected_k: number;
  silhouette_score: number;
  total_students: number;
  pca_explained_variance_ratio: [number, number];
  k_evaluations: Array<{ K: number; Inertia: number; Silhouette_Score: number }>;
  cluster_names: Record<string, string>;
  cluster_profiles: Array<Record<string, number | string>>;
}

export interface AllModelsMetricsResponse {
  regression: {
    selected_model: string;
    selection_criterion: string;
    feature_count: number;
    model_comparison: Array<Record<string, string | number>>;
    top_features: Array<{ feature: string; importance: number }>;
  };
  classification: {
    selected_model: string;
    selection_criterion: string;
    model_comparison: Array<Record<string, string | number>>;
    confusion_matrix: number[][];
    confusion_matrix_labels: string[];
  };
  clustering: ClusteringSummaryResponse;
  classification_report_text: string;
}
