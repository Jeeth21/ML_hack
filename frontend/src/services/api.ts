import axios from "axios";
import type {
  AllModelsMetricsResponse,
  ClassificationPredictionResponse,
  ClusteringPointsResponse,
  ClusteringPredictionResponse,
  ClusteringSummaryResponse,
  DashboardStatsResponse,
  HealthResponse,
  RegressionPredictionResponse,
  StudentFeaturesPayload,
} from "../types/api";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 15000,
  headers: {
    "Content-Type": "application/json",
  },
});

export function extractApiError(err: unknown): string {
  if (axios.isAxiosError(err)) {
    const detail = err.response?.data?.detail;
    if (typeof detail === "string") return detail;
    if (Array.isArray(detail) && detail.length > 0) {
      return detail.map((d) => d.msg || JSON.stringify(d)).join("; ");
    }
    if (err.code === "ERR_NETWORK") {
      return `Cannot reach FastAPI backend at ${API_BASE_URL}. Ensure uvicorn is running on port 8000.`;
    }
    return err.message;
  }
  return "An unexpected error occurred.";
}

export async function fetchHealth(): Promise<HealthResponse> {
  const { data } = await apiClient.get<HealthResponse>("/api/health");
  return data;
}

export async function fetchDashboardStats(): Promise<DashboardStatsResponse> {
  const { data } = await apiClient.get<DashboardStatsResponse>("/api/dashboard/stats");
  return data;
}

export async function predictRegression(
  payload: StudentFeaturesPayload
): Promise<RegressionPredictionResponse> {
  const { data } = await apiClient.post<RegressionPredictionResponse>(
    "/api/predict/regression",
    payload
  );
  return data;
}

export async function predictClassification(
  payload: StudentFeaturesPayload
): Promise<ClassificationPredictionResponse> {
  const { data } = await apiClient.post<ClassificationPredictionResponse>(
    "/api/predict/classification",
    payload
  );
  return data;
}

export async function predictClustering(
  payload: StudentFeaturesPayload
): Promise<ClusteringPredictionResponse> {
  const { data } = await apiClient.post<ClusteringPredictionResponse>(
    "/api/predict/clustering",
    payload
  );
  return data;
}

export async function fetchClusteringSummary(): Promise<ClusteringSummaryResponse> {
  const { data } = await apiClient.get<ClusteringSummaryResponse>(
    "/api/clustering/summary"
  );
  return data;
}

export async function fetchClusteringPoints(
  limit = 800
): Promise<ClusteringPointsResponse> {
  const { data } = await apiClient.get<ClusteringPointsResponse>(
    `/api/clustering/points?limit=${limit}`
  );
  return data;
}

export async function fetchModelMetrics(): Promise<AllModelsMetricsResponse> {
  const { data } = await apiClient.get<AllModelsMetricsResponse>(
    "/api/models/metrics"
  );
  return data;
}
