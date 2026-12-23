import React, { useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { PRESET_STUDENTS, StudentForm } from "../components/forms/StudentForm";
import { PredictionScene } from "../components/ThreeD/PredictionScene";
import { extractApiError, predictClassification } from "../services/api";
import type {
  ClassificationPredictionResponse,
  StudentFeaturesPayload,
} from "../types/api";

const BAR_COLORS: Record<string, string> = {
  Graduate: "#0F766E",
  Enrolled: "#1D4ED8",
  Dropout: "#DC2626",
};

export const Classification: React.FC = () => {
  const [form, setForm] = useState<StudentFeaturesPayload>({
    ...PRESET_STUDENTS["Moderate-Risk Student"],
  });
  const [result, setResult] = useState<ClassificationPredictionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handlePredict = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await predictClassification(form);
      setResult(res);
    } catch (err) {
      setError(extractApiError(err));
    } finally {
      setLoading(false);
    }
  };

  const probChartData = result
    ? Object.entries(result.probabilities).map(([outcome, prob]) => ({
        outcome,
        probability: Number((prob * 100).toFixed(2)),
      }))
    : [];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">
          Dropout Detection & Early Warning (Member 2)
        </h2>
        <p className="text-sm text-slate-600">
          Uses Member 2's balanced classifier to estimate outcome probabilities for supportive advisor review.
        </p>
      </div>

      <StudentForm
        value={form}
        onChange={setForm}
        onSubmit={handlePredict}
        submitLabel="Assess Early-Warning Risk"
        loading={loading}
      />

      {error && (
        <div className="card border-red-200 bg-red-50 text-red-800 text-sm">{error}</div>
      )}

      {result && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="card border-t-4 border-t-teal-700">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Predicted Outcome
              </div>
              <div className="text-2xl font-extrabold text-navy-900 mt-1">
                {result.predicted_outcome}
              </div>
              <div className="text-xs text-slate-500 mt-1">
                Model Confidence: {(result.confidence * 100).toFixed(1)}%
              </div>
            </div>

            <div className="card border-t-4 border-t-amber-500">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Dropout Probability
              </div>
              <div className="text-2xl font-extrabold text-navy-900 mt-1">
                {result.dropout_probability !== null
                  ? `${(result.dropout_probability * 100).toFixed(1)}%`
                  : "N/A"}
              </div>
              <div className="text-xs font-semibold text-amber-800 mt-1">
                {result.risk_indicator}
              </div>
            </div>

            <div className="card border-t-4 border-t-blue-700">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Active Classifier
              </div>
              <div className="text-lg font-bold text-navy-900 mt-1">{result.model_name}</div>
              <div className="text-xs text-slate-500 mt-1">{result.risk_explanation}</div>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="card">
              <h3 className="font-bold text-navy-900 mb-3">Class Probability Distribution (%)</h3>
              <div className="h-72">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={probChartData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="outcome" />
                    <YAxis domain={[0, 100]} />
                    <Tooltip />
                    <Bar dataKey="probability" radius={[6, 6, 0, 0]}>
                      {probChartData.map((entry) => (
                        <Cell
                          key={entry.outcome}
                          fill={BAR_COLORS[entry.outcome] ?? "#64748B"}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="card space-y-2">
              <h3 className="font-bold text-navy-900">3D Prediction Probability View</h3>
              <PredictionScene
                predictedOutcome={result.predicted_outcome}
                probabilities={result.probabilities}
              />
            </div>
          </div>

          <div className="card bg-teal-50/60 border-teal-200 space-y-2">
            <h4 className="font-bold text-teal-900 text-sm">
              Supportive Next-Step Suggestions (Human Review Required)
            </h4>
            <ul className="list-disc pl-5 text-sm text-teal-900 space-y-1">
              {result.supportive_suggestions.map((s, i) => (
                <li key={i}>{s}</li>
              ))}
            </ul>
            <p className="text-xs text-slate-600 pt-1">
              Predictions are supportive indicators, not guaranteed outcomes or permanent labels.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};
