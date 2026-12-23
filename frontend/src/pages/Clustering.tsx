import React, { useEffect, useState } from "react";
import {
  CartesianGrid,
  ResponsiveContainer,
  Scatter,
  ScatterChart,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { PRESET_STUDENTS, StudentForm } from "../components/forms/StudentForm";
import { ClusterScene } from "../components/ThreeD/ClusterScene";
import {
  extractApiError,
  fetchClusteringPoints,
  fetchClusteringSummary,
  predictClustering,
} from "../services/api";
import type {
  ClusteringPointsResponse,
  ClusteringPredictionResponse,
  ClusteringSummaryResponse,
  StudentFeaturesPayload,
} from "../types/api";

export const Clustering: React.FC = () => {
  const [form, setForm] = useState<StudentFeaturesPayload>({
    ...PRESET_STUDENTS["High-Engagement Student"],
  });
  const [summary, setSummary] = useState<ClusteringSummaryResponse | null>(null);
  const [pointsData, setPointsData] = useState<ClusteringPointsResponse | null>(null);
  const [assigned, setAssigned] = useState<ClusteringPredictionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([fetchClusteringSummary(), fetchClusteringPoints(700)])
      .then(([sum, pts]) => {
        setSummary(sum);
        setPointsData(pts);
      })
      .catch((err) => setError(extractApiError(err)));
  }, []);

  const handleAssign = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await predictClustering(form);
      setAssigned(res);
    } catch (err) {
      setError(extractApiError(err));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">
          Student Profile Clustering (Member 3)
        </h2>
        <p className="text-sm text-slate-600">
          Unsupervised K-Means clustering (K=3) and 2D/3D PCA visualization from saved scaler, PCA, and KMeans models.
        </p>
      </div>

      {error && (
        <div className="card border-red-200 bg-red-50 text-red-800 text-sm">{error}</div>
      )}

      {summary && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="card border-t-4 border-t-teal-700">
            <div className="text-xs font-semibold uppercase text-slate-500">Selected Clusters</div>
            <div className="text-2xl font-extrabold text-navy-900 mt-1">K = {summary.selected_k}</div>
          </div>
          <div className="card border-t-4 border-t-blue-700">
            <div className="text-xs font-semibold uppercase text-slate-500">Silhouette Score</div>
            <div className="text-2xl font-extrabold text-navy-900 mt-1">
              {summary.silhouette_score}
            </div>
          </div>
          <div className="card border-t-4 border-t-emerald-600">
            <div className="text-xs font-semibold uppercase text-slate-500">Students Clustered</div>
            <div className="text-2xl font-extrabold text-navy-900 mt-1">
              {summary.total_students.toLocaleString()}
            </div>
          </div>
        </div>
      )}

      <StudentForm
        value={form}
        onChange={setForm}
        onSubmit={handleAssign}
        submitLabel="Assign Student Engagement Cluster"
        loading={loading}
      />

      {assigned && (
        <div className="card bg-teal-50/70 border-teal-200">
          <div className="text-sm font-bold text-teal-900">
            Assigned Cluster {assigned.assigned_cluster}: {assigned.cluster_label}
          </div>
          <p className="text-xs text-teal-800 mt-1">{assigned.description}</p>
          <p className="text-xs text-slate-600 mt-1">
            PCA Coordinates: ({assigned.pca_coordinates[0].toFixed(2)}, {assigned.pca_coordinates[1].toFixed(2)})
          </p>
        </div>
      )}

      {pointsData && (
        <div className="card space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h3 className="font-bold text-navy-900">3D Student Cluster Network (Actual PCA + K-Means)</h3>
            <span className="text-xs text-slate-500">
              Showing {pointsData.returned_records} of {pointsData.total_records} records (deterministic sample for smooth laptop rendering)
            </span>
          </div>
          <ClusterScene
            points={pointsData.points}
            highlightedPca={assigned ? assigned.pca_coordinates : null}
          />
        </div>
      )}

      {pointsData && (
        <div className="card">
          <h3 className="font-bold text-navy-900 mb-3">2D PCA Cluster Scatter Plot</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ScatterChart>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis type="number" dataKey="PCA_1" name="PCA 1" />
                <YAxis type="number" dataKey="PCA_2" name="PCA 2" />
                <Tooltip cursor={{ strokeDasharray: "3 3" }} />
                <Scatter
                  name="Strong Engagement"
                  data={pointsData.points.filter((p) => p.Cluster === 1)}
                  fill="#0F766E"
                />
                <Scatter
                  name="Moderate Engagement"
                  data={pointsData.points.filter((p) => p.Cluster === 0)}
                  fill="#2563EB"
                />
                <Scatter
                  name="Additional Support"
                  data={pointsData.points.filter((p) => p.Cluster === 2)}
                  fill="#D97706"
                />
              </ScatterChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      {summary && (
        <div className="card overflow-x-auto">
          <h3 className="font-bold text-navy-900 mb-3">Cluster Profile Report</h3>
          <table className="w-full text-xs text-left border-collapse">
            <thead>
              <tr className="border-b border-slate-200 text-slate-500">
                <th className="py-2 pr-3">Cluster</th>
                <th className="py-2 pr-3">Pattern Label</th>
                <th className="py-2 pr-3">Students</th>
                <th className="py-2 pr-3">Share (%)</th>
                <th className="py-2 pr-3">Mean 1st Sem Grade</th>
                <th className="py-2 pr-3">Mean Approved Units</th>
              </tr>
            </thead>
            <tbody>
              {summary.cluster_profiles.map((row) => (
                <tr key={String(row.Cluster)} className="border-b border-slate-100">
                  <td className="py-2 pr-3 font-semibold">{row.Cluster}</td>
                  <td className="py-2 pr-3">{row.Pattern_Label}</td>
                  <td className="py-2 pr-3">{row.Student_Count}</td>
                  <td className="py-2 pr-3">{row.Share_Percent}%</td>
                  <td className="py-2 pr-3">{row["Curricular units 1st sem (grade)"]}</td>
                  <td className="py-2 pr-3">{row["Curricular units 1st sem (approved)"]}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
