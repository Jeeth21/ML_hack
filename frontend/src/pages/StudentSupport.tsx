import React, { useState } from "react";
import { PRESET_STUDENTS } from "../components/forms/StudentForm";
import {
  extractApiError,
  predictClassification,
  predictClustering,
  predictRegression,
} from "../services/api";
import type { StudentFeaturesPayload } from "../types/api";

interface CombinedResult {
  grade: number;
  outcome: string;
  dropoutProb: number;
  clusterLabel: string;
  suggestions: string[];
}

export const StudentSupport: React.FC = () => {
  const [baseName, setBaseName] = useState<string>("Higher-Risk Student");
  const baseProfile = PRESET_STUDENTS[baseName];

  const [simGrade, setSimGrade] = useState<number>(baseProfile["Curricular units 1st sem (grade)"]);
  const [simApproved, setSimApproved] = useState<number>(baseProfile["Curricular units 1st sem (approved)"]);
  const [simEval, setSimEval] = useState<number>(baseProfile["Curricular units 1st sem (evaluations)"]);
  const [simTuition, setSimTuition] = useState<number>(baseProfile["Tuition fees up to date"]);

  const [baselineRes, setBaselineRes] = useState<CombinedResult | null>(null);
  const [simRes, setSimRes] = useState<CombinedResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleBaseChange = (name: string) => {
    setBaseName(name);
    const p = PRESET_STUDENTS[name];
    setSimGrade(p["Curricular units 1st sem (grade)"]);
    setSimApproved(p["Curricular units 1st sem (approved)"]);
    setSimEval(p["Curricular units 1st sem (evaluations)"]);
    setSimTuition(p["Tuition fees up to date"]);
    setBaselineRes(null);
    setSimRes(null);
  };

  const runCombined = async (payload: StudentFeaturesPayload): Promise<CombinedResult> => {
    const [reg, cls, clu] = await Promise.all([
      predictRegression(payload),
      predictClassification(payload),
      predictClustering(payload),
    ]);
    return {
      grade: reg.predicted_grade,
      outcome: cls.predicted_outcome,
      dropoutProb: cls.dropout_probability ?? 0,
      clusterLabel: clu.cluster_label,
      suggestions: cls.supportive_suggestions,
    };
  };

  const handleSimulate = async () => {
    setLoading(true);
    setError(null);
    try {
      const simPayload: StudentFeaturesPayload = {
        ...baseProfile,
        "Curricular units 1st sem (grade)": simGrade,
        "Curricular units 1st sem (approved)": Math.min(
          simApproved,
          baseProfile["Curricular units 1st sem (enrolled)"]
        ),
        "Curricular units 1st sem (evaluations)": simEval,
        "Tuition fees up to date": simTuition,
        Debtor: simTuition === 1 ? 0 : baseProfile.Debtor,
      };
      const [b, s] = await Promise.all([
        runCombined(baseProfile),
        runCombined(simPayload),
      ]);
      setBaselineRes(b);
      setSimRes(s);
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
          Student Support Centre & What-If Simulator
        </h2>
        <p className="text-sm text-slate-600">
          Supportive advisor action pathways and hypothetical simulation powered by all three ML APIs.
        </p>
      </div>

      <div className="rounded-xl bg-amber-50 border-l-4 border-amber-500 p-4 text-sm text-amber-900">
        <strong>Hypothetical Simulation & Human Review Policy:</strong> Simulated changes show how
        trained models respond to hypothetical inputs. They do <strong>not</strong> modify{" "}
        <code>dataset/data.csv</code> and do <strong>not</strong> prove causal intervention
        effectiveness. Human advisor review is required before any outreach.
      </div>

      {/* What-If Simulator */}
      <div className="card space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="font-bold text-navy-900">Student Support What-If Simulator</h3>
          <select
            value={baseName}
            onChange={(e) => handleBaseChange(e.target.value)}
            className="rounded-lg border border-slate-300 px-3 py-1.5 text-sm bg-white"
          >
            {Object.keys(PRESET_STUDENTS).map((k) => (
              <option key={k} value={k}>
                Baseline: {k}
              </option>
            ))}
          </select>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">
              1st Sem Grade: {simGrade.toFixed(1)} / 20
            </label>
            <input
              type="range"
              min={0}
              max={20}
              step={0.5}
              value={simGrade}
              onChange={(e) => setSimGrade(Number(e.target.value))}
              className="w-full accent-teal-700"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">
              1st Sem Approved: {simApproved} / {baseProfile["Curricular units 1st sem (enrolled)"]}
            </label>
            <input
              type="range"
              min={0}
              max={baseProfile["Curricular units 1st sem (enrolled)"]}
              step={1}
              value={simApproved}
              onChange={(e) => setSimApproved(Number(e.target.value))}
              className="w-full accent-teal-700"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">
              Evaluations Attended: {simEval}
            </label>
            <input
              type="range"
              min={0}
              max={15}
              step={1}
              value={simEval}
              onChange={(e) => setSimEval(Number(e.target.value))}
              className="w-full accent-teal-700"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-slate-600 mb-1">
              Tuition Fees Up to Date
            </label>
            <select
              value={simTuition}
              onChange={(e) => setSimTuition(Number(e.target.value))}
              className="w-full rounded-lg border border-slate-300 px-3 py-1.5 text-sm bg-white"
            >
              <option value={1}>Yes</option>
              <option value={0}>No</option>
            </select>
          </div>
        </div>

        <button
          type="button"
          onClick={handleSimulate}
          disabled={loading}
          className="btn-primary"
        >
          {loading ? "Simulating..." : "Run Baseline vs. Hypothetical Simulation"}
        </button>

        {error && (
          <div className="rounded-lg bg-red-50 border border-red-200 p-3 text-sm text-red-700">
            {error}
          </div>
        )}

        {baselineRes && simRes && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 space-y-1.5">
              <div className="text-xs font-bold uppercase text-slate-500">Original Baseline</div>
              <div className="text-sm">Predicted 2nd Sem Grade: <strong>{baselineRes.grade.toFixed(2)} / 20</strong></div>
              <div className="text-sm">Predicted Outcome: <strong>{baselineRes.outcome}</strong></div>
              <div className="text-sm">Dropout Probability: <strong>{(baselineRes.dropoutProb * 100).toFixed(1)}%</strong></div>
              <div className="text-sm">Cluster Pattern: <strong>{baselineRes.clusterLabel}</strong></div>
            </div>

            <div className="rounded-xl border border-teal-300 bg-teal-50 p-4 space-y-1.5">
              <div className="text-xs font-bold uppercase text-teal-800">Hypothetical Simulation</div>
              <div className="text-sm">
                Predicted 2nd Sem Grade: <strong>{simRes.grade.toFixed(2)} / 20</strong>{" "}
                <span className="text-xs text-teal-700">
                  ({simRes.grade - baselineRes.grade >= 0 ? "+" : ""}
                  {(simRes.grade - baselineRes.grade).toFixed(2)})
                </span>
              </div>
              <div className="text-sm">Predicted Outcome: <strong>{simRes.outcome}</strong></div>
              <div className="text-sm">
                Dropout Probability: <strong>{(simRes.dropoutProb * 100).toFixed(1)}%</strong>{" "}
                <span className="text-xs text-teal-700">
                  ({((simRes.dropoutProb - baselineRes.dropoutProb) * 100).toFixed(1)}%)
                </span>
              </div>
              <div className="text-sm">Cluster Pattern: <strong>{simRes.clusterLabel}</strong></div>
            </div>
          </div>
        )}
      </div>

      {/* Supportive Pathways */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {[
          {
            title: "Academic Mentoring",
            desc: "Connect students with faculty mentors and senior peer buddies for early-semester transition.",
          },
          {
            title: "Subject-Specific Practice",
            desc: "Targeted bridge workshops and study groups for foundational 1st-semester courses.",
          },
          {
            title: "Attendance Follow-Up",
            desc: "Warm advisor outreach when evaluations are missed to identify practical barriers early.",
          },
          {
            title: "Faculty Guidance",
            desc: "Structured office-hour check-ins and individualized workload planning.",
          },
          {
            title: "Counselling Referral",
            desc: "Confidential wellbeing and stress-management support through campus counselling.",
          },
          {
            title: "Financial-Support Referral",
            desc: "Connect students with overdue tuition to scholarship, emergency grant, or installment plans.",
          },
        ].map((item) => (
          <div key={item.title} className="card">
            <h4 className="font-bold text-navy-900 text-sm mb-1">{item.title}</h4>
            <p className="text-xs text-slate-600 leading-relaxed">{item.desc}</p>
          </div>
        ))}
      </div>
    </div>
  );
};
