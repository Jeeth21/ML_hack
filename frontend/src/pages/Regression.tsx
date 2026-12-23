import React, { useState } from "react";
import { PRESET_STUDENTS, StudentForm } from "../components/forms/StudentForm";
import { extractApiError, predictRegression } from "../services/api";
import type { RegressionPredictionResponse, StudentFeaturesPayload } from "../types/api";

export const Regression: React.FC = () => {
  const [form, setForm] = useState<StudentFeaturesPayload>({
    ...PRESET_STUDENTS["High-Engagement Student"],
  });
  const [result, setResult] = useState<RegressionPredictionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handlePredict = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await predictRegression(form);
      setResult(res);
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
          Academic Performance Prediction (Member 1)
        </h2>
        <p className="text-sm text-slate-600">
          Predicts 2nd-semester grade (0–20) using Member 1's saved regression pipeline.
        </p>
      </div>

      <StudentForm
        value={form}
        onChange={setForm}
        onSubmit={handlePredict}
        submitLabel="Predict 2nd Semester Grade"
        loading={loading}
      />

      {error && (
        <div className="card border-red-200 bg-red-50 text-red-800 text-sm">{error}</div>
      )}

      {result && (
        <div className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="card border-t-4 border-t-teal-700">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Predicted 2nd Sem Grade
              </div>
              <div className="text-3xl font-extrabold text-navy-900 mt-1">
                {result.predicted_grade.toFixed(2)} / 20
              </div>
              <div className="text-xs text-slate-500 mt-1">
                1st Sem Input: {form["Curricular units 1st sem (grade)"].toFixed(2)} / 20
              </div>
            </div>

            <div className="card border-t-4 border-t-blue-700">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Model Information
              </div>
              <div className="text-lg font-bold text-navy-900 mt-1">{result.model_name}</div>
              <div className="text-xs text-slate-500 mt-1">
                Test R²: {result.test_r2} | MAE: {result.test_mae} | RMSE: {result.test_rmse}
              </div>
            </div>

            <div className="card border-t-4 border-t-emerald-600">
              <div className="text-xs font-semibold uppercase text-slate-500">
                Validation Scope
              </div>
              <p className="text-xs text-slate-700 mt-1 leading-relaxed">
                {result.validation_summary}
              </p>
            </div>
          </div>

          <div className="card bg-teal-50/60 border-teal-200">
            <h4 className="font-bold text-teal-900 text-sm mb-1">
              Interpretation (Statistical Estimate)
            </h4>
            <p className="text-sm text-teal-900">{result.interpretation}</p>
            <p className="text-xs text-teal-700 mt-2">
              Note: This prediction is an indicator based on historical cohort patterns, not a guaranteed grade.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};
