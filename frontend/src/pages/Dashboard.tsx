import React, { useEffect, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { extractApiError, fetchDashboardStats, fetchModelMetrics } from "../services/api";
import type { AllModelsMetricsResponse, DashboardStatsResponse } from "../types/api";

const OUTCOME_COLORS: Record<string, string> = {
  Graduate: "#0F766E",
  Dropout: "#DC2626",
  Enrolled: "#1D4ED8",
};

export const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStatsResponse | null>(null);
  const [metrics, setMetrics] = useState<AllModelsMetricsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    Promise.all([fetchDashboardStats(), fetchModelMetrics()])
      .then(([s, m]) => {
        if (!active) return;
        setStats(s);
        setMetrics(m);
      })
      .catch((err) => {
        if (active) setError(extractApiError(err));
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  if (loading) {
    return <div className="card text-sm text-slate-600">Loading real cohort statistics from FastAPI...</div>;
  }

  if (error || !stats) {
    return (
      <div className="card border-red-200 bg-red-50 text-red-800 text-sm">
        <strong>Backend Unavailable:</strong> {error || "Unable to load dashboard stats."}
      </div>
    );
  }

  const gradeComparison = [
    {
      group: "Graduate",
      sem1: stats.academic_insights.mean_1st_sem_grade_graduate,
      sem2: stats.academic_insights.mean_2nd_sem_grade_graduate,
    },
    {
      group: "Dropout",
      sem1: stats.academic_insights.mean_1st_sem_grade_dropout,
      sem2: stats.academic_insights.mean_2nd_sem_grade_dropout,
    },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">Main Institutional Dashboard</h2>
        <p className="text-sm text-slate-600">
          Real-time cohort statistics and model availability served from FastAPI.
        </p>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="card border-t-4 border-t-teal-700">
          <div className="text-xs font-semibold uppercase text-slate-500">Total Students</div>
          <div className="text-2xl font-extrabold text-navy-900 mt-1">
            {stats.total_students.toLocaleString()}
          </div>
          <div className="text-xs text-slate-500 mt-1">UCI Dataset Cohort</div>
        </div>
        <div className="card border-t-4 border-t-emerald-600">
          <div className="text-xs font-semibold uppercase text-slate-500">Graduates</div>
          <div className="text-2xl font-extrabold text-navy-900 mt-1">
            {stats.graduate_count.toLocaleString()}
          </div>
          <div className="text-xs text-slate-500 mt-1">
            {((stats.graduate_count / stats.total_students) * 100).toFixed(1)}% of cohort
          </div>
        </div>
        <div className="card border-t-4 border-t-red-600">
          <div className="text-xs font-semibold uppercase text-slate-500">Dropouts</div>
          <div className="text-2xl font-extrabold text-navy-900 mt-1">
            {stats.dropout_count.toLocaleString()}
          </div>
          <div className="text-xs text-slate-500 mt-1">
            {((stats.dropout_count / stats.total_students) * 100).toFixed(1)}% of cohort
          </div>
        </div>
        <div className="card border-t-4 border-t-blue-600">
          <div className="text-xs font-semibold uppercase text-slate-500">Enrolled</div>
          <div className="text-2xl font-extrabold text-navy-900 mt-1">
            {stats.enrolled_count.toLocaleString()}
          </div>
          <div className="text-xs text-slate-500 mt-1">
            {((stats.enrolled_count / stats.total_students) * 100).toFixed(1)}% of cohort
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="font-bold text-navy-900 mb-3">Outcome Distribution</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={stats.outcome_distribution}
                  dataKey="count"
                  nameKey="outcome"
                  innerRadius={60}
                  outerRadius={95}
                  label={({ outcome, percentage }) => `${outcome} (${percentage}%)`}
                >
                  {stats.outcome_distribution.map((entry) => (
                    <Cell
                      key={entry.outcome}
                      fill={OUTCOME_COLORS[entry.outcome] ?? "#64748B"}
                    />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card">
          <h3 className="font-bold text-navy-900 mb-3">Cluster Distribution (K = 3)</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stats.cluster_distribution}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="label" tick={{ fontSize: 11 }} />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" fill="#0F766E" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Insights & Model Summary */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="font-bold text-navy-900 mb-3">Mean Grade Comparison (Graduates vs Dropouts)</h3>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={gradeComparison}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="group" />
                <YAxis domain={[0, 20]} />
                <Tooltip />
                <Bar dataKey="sem1" name="1st Sem Grade" fill="#1E3A8A" radius={[4, 4, 0, 0]} />
                <Bar dataKey="sem2" name="2nd Sem Grade" fill="#0D9488" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card space-y-3">
          <h3 className="font-bold text-navy-900">Academic Insights & Active Models</h3>
          <div className="rounded-lg bg-slate-50 p-3 text-sm text-slate-700">
            Students with overdue tuition fees had a{" "}
            <strong>{stats.academic_insights.tuition_overdue_dropout_pct}%</strong> dropout rate,
            reinforcing the value of early financial-aid referrals.
          </div>
          {metrics && (
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-1">
              <div className="rounded-lg border border-slate-200 p-3">
                <div className="text-[11px] font-semibold text-slate-500">PERFORMANCE PREDICTION</div>
                <div className="text-sm font-bold text-navy-900 mt-0.5">
                  {metrics.regression.selected_model}
                </div>
              </div>
              <div className="rounded-lg border border-slate-200 p-3">
                <div className="text-[11px] font-semibold text-slate-500">DROPOUT RISK ANALYSIS</div>
                <div className="text-sm font-bold text-navy-900 mt-0.5">
                  {metrics.classification.selected_model}
                </div>
              </div>
              <div className="rounded-lg border border-slate-200 p-3">
                <div className="text-[11px] font-semibold text-slate-500">SEGMENTATION &amp; CLUSTERING</div>
                <div className="text-sm font-bold text-navy-900 mt-0.5">
                  K-Means (K={metrics.clustering.selected_k})
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
