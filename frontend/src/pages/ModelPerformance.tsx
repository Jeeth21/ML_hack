import React, { useEffect, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { extractApiError, fetchModelMetrics } from "../services/api";
import type { AllModelsMetricsResponse } from "../types/api";

export const ModelPerformance: React.FC = () => {
  const [data, setData] = useState<AllModelsMetricsResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchModelMetrics()
      .then(setData)
      .catch((err) => setError(extractApiError(err)));
  }, []);

  if (error) {
    return <div className="card border-red-200 bg-red-50 text-red-800 text-sm">{error}</div>;
  }
  if (!data) {
    return <div className="card text-sm text-slate-600">Loading model evaluation metrics...</div>;
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">
          Model Performance – Actual Evaluation Results
        </h2>
        <p className="text-sm text-slate-600">
          Loaded directly from saved Regression, Classification, and Clustering evaluation artifacts.
        </p>
      </div>

      {/* Student Performance Prediction (Regression) */}
      <div className="card space-y-4">
        <div>
          <h3 className="font-bold text-navy-900">Student Performance Prediction – Regression Comparison</h3>
          <p className="text-xs text-slate-500">
            Selected: <strong>{data.regression.selected_model}</strong> ({data.regression.selection_criterion})
          </p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead>
              <tr className="border-b border-slate-200 text-slate-500">
                <th className="py-2 pr-3">Model</th>
                <th className="py-2 pr-3">CV RMSE</th>
                <th className="py-2 pr-3">CV R²</th>
                <th className="py-2 pr-3">Test MAE</th>
                <th className="py-2 pr-3">Test RMSE</th>
                <th className="py-2 pr-3">Test R²</th>
              </tr>
            </thead>
            <tbody>
              {data.regression.model_comparison.map((row) => (
                <tr key={String(row.Model)} className="border-b border-slate-100">
                  <td className="py-2 pr-3 font-semibold">{row.Model}</td>
                  <td className="py-2 pr-3">{row.CV_RMSE_Mean}</td>
                  <td className="py-2 pr-3">{row.CV_R2_Mean}</td>
                  <td className="py-2 pr-3">{row.Test_MAE}</td>
                  <td className="py-2 pr-3">{row.Test_RMSE}</td>
                  <td className="py-2 pr-3">{row.Test_R2}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="h-60">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data.regression.model_comparison}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="Model" tick={{ fontSize: 11 }} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="Test_MAE" name="Test MAE" fill="#0F766E" />
              <Bar dataKey="Test_RMSE" name="Test RMSE" fill="#1E3A8A" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Student Dropout Risk Analysis (Classification) */}
      <div className="card space-y-4">
        <div>
          <h3 className="font-bold text-navy-900">Student Dropout Risk Analysis – Classification Comparison &amp; Confusion Matrix</h3>
          <p className="text-xs text-slate-500">
            Selected: <strong>{data.classification.selected_model}</strong> ({data.classification.selection_criterion})
          </p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead>
              <tr className="border-b border-slate-200 text-slate-500">
                <th className="py-2 pr-3">Model</th>
                <th className="py-2 pr-3">Test Accuracy</th>
                <th className="py-2 pr-3">Macro Precision</th>
                <th className="py-2 pr-3">Macro Recall</th>
                <th className="py-2 pr-3">Macro F1</th>
                <th className="py-2 pr-3">Dropout Recall</th>
                <th className="py-2 pr-3">Dropout F1</th>
              </tr>
            </thead>
            <tbody>
              {data.classification.model_comparison.map((row) => (
                <tr key={String(row.Model)} className="border-b border-slate-100">
                  <td className="py-2 pr-3 font-semibold">{row.Model}</td>
                  <td className="py-2 pr-3">{row.Test_Accuracy}</td>
                  <td className="py-2 pr-3">{row.Precision_Macro}</td>
                  <td className="py-2 pr-3">{row.Recall_Macro}</td>
                  <td className="py-2 pr-3">{row.F1_Macro}</td>
                  <td className="py-2 pr-3">{row.Dropout_Recall}</td>
                  <td className="py-2 pr-3 font-semibold text-teal-700">{row.Dropout_F1}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h4 className="text-xs font-bold uppercase text-slate-500 mb-2">
              Confusion Matrix ({data.classification.selected_model})
            </h4>
            <table className="w-full text-xs text-center border border-slate-200">
              <thead>
                <tr className="bg-slate-100">
                  <th className="p-2 border">Actual \ Pred</th>
                  {data.classification.confusion_matrix_labels.map((lbl) => (
                    <th key={lbl} className="p-2 border">{lbl}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {data.classification.confusion_matrix.map((row, idx) => (
                  <tr key={idx}>
                    <td className="p-2 border font-semibold bg-slate-50">
                      {data.classification.confusion_matrix_labels[idx]}
                    </td>
                    {row.map((val, cidx) => (
                      <td key={cidx} className="p-2 border font-mono">
                        {val}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div>
            <h4 className="text-xs font-bold uppercase text-slate-500 mb-2">
              Classification Report
            </h4>
            <pre className="text-[11px] bg-slate-900 text-slate-100 p-3 rounded-lg overflow-x-auto">
              {data.classification_report_text}
            </pre>
          </div>
        </div>
      </div>

      {/* Student Segmentation & Clustering */}
      <div className="card space-y-4">
        <div>
          <h3 className="font-bold text-navy-900">
            Student Segmentation &amp; Clustering Evaluation (Selected K = {data.clustering.selected_k}, Silhouette = {data.clustering.silhouette_score})
          </h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data.clustering.k_evaluations}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="K" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="Silhouette_Score" stroke="#0F766E" strokeWidth={2.5} />
              </LineChart>
            </ResponsiveContainer>
          </div>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data.clustering.k_evaluations}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="K" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="Inertia" name="Elbow Inertia" stroke="#1E3A8A" strokeWidth={2.5} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};
