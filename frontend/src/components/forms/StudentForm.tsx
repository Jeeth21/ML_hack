import React, { useState } from "react";
import type { StudentFeaturesPayload } from "../../types/api";

export const PRESET_STUDENTS: Record<string, StudentFeaturesPayload> = {
  "High-Engagement Student": {
    "Marital status": 1,
    "Application mode": 1,
    "Application order": 1,
    "Course": 9500,
    "Daytime/evening attendance": 1,
    "Previous qualification": 1,
    "Previous qualification (grade)": 142,
    "Nacionality": 1,
    "Mother's qualification": 1,
    "Father's qualification": 1,
    "Mother's occupation": 4,
    "Father's occupation": 4,
    "Admission grade": 140,
    "Displaced": 0,
    "Educational special needs": 0,
    "Debtor": 0,
    "Tuition fees up to date": 1,
    "Gender": 0,
    "Scholarship holder": 1,
    "Age at enrollment": 19,
    "International": 0,
    "Curricular units 1st sem (credited)": 0,
    "Curricular units 1st sem (enrolled)": 6,
    "Curricular units 1st sem (evaluations)": 6,
    "Curricular units 1st sem (approved)": 6,
    "Curricular units 1st sem (grade)": 14.5,
    "Curricular units 1st sem (without evaluations)": 0,
    "Unemployment rate": 10.8,
    "Inflation rate": 1.4,
    "GDP": 1.74,
  },
  "Moderate-Risk Student": {
    "Marital status": 1,
    "Application mode": 17,
    "Application order": 2,
    "Course": 9147,
    "Daytime/evening attendance": 1,
    "Previous qualification": 1,
    "Previous qualification (grade)": 122,
    "Nacionality": 1,
    "Mother's qualification": 19,
    "Father's qualification": 19,
    "Mother's occupation": 5,
    "Father's occupation": 7,
    "Admission grade": 118,
    "Displaced": 1,
    "Educational special needs": 0,
    "Debtor": 0,
    "Tuition fees up to date": 1,
    "Gender": 1,
    "Scholarship holder": 0,
    "Age at enrollment": 22,
    "International": 0,
    "Curricular units 1st sem (credited)": 0,
    "Curricular units 1st sem (enrolled)": 6,
    "Curricular units 1st sem (evaluations)": 7,
    "Curricular units 1st sem (approved)": 3,
    "Curricular units 1st sem (grade)": 11.2,
    "Curricular units 1st sem (without evaluations)": 1,
    "Unemployment rate": 12.4,
    "Inflation rate": 0.5,
    "GDP": 1.79,
  },
  "Higher-Risk Student": {
    "Marital status": 1,
    "Application mode": 39,
    "Application order": 1,
    "Course": 9119,
    "Daytime/evening attendance": 1,
    "Previous qualification": 1,
    "Previous qualification (grade)": 115,
    "Nacionality": 1,
    "Mother's qualification": 37,
    "Father's qualification": 37,
    "Mother's occupation": 9,
    "Father's occupation": 9,
    "Admission grade": 110,
    "Displaced": 1,
    "Educational special needs": 0,
    "Debtor": 1,
    "Tuition fees up to date": 0,
    "Gender": 1,
    "Scholarship holder": 0,
    "Age at enrollment": 26,
    "International": 0,
    "Curricular units 1st sem (credited)": 0,
    "Curricular units 1st sem (enrolled)": 6,
    "Curricular units 1st sem (evaluations)": 4,
    "Curricular units 1st sem (approved)": 1,
    "Curricular units 1st sem (grade)": 8.5,
    "Curricular units 1st sem (without evaluations)": 2,
    "Unemployment rate": 13.9,
    "Inflation rate": -0.3,
    "GDP": -1.7,
  },
};

const COURSES = [
  { id: 9500, name: "Nursing" },
  { id: 9147, name: "Management" },
  { id: 9119, name: "Informatics Engineering" },
  { id: 9238, name: "Social Service" },
  { id: 9254, name: "Tourism" },
  { id: 9773, name: "Journalism & Communication" },
  { id: 9070, name: "Communication Design" },
  { id: 9003, name: "Agronomy" },
];

interface StudentFormProps {
  value: StudentFeaturesPayload;
  onChange: (next: StudentFeaturesPayload) => void;
  onSubmit: () => void;
  submitLabel: string;
  loading?: boolean;
}

export const StudentForm: React.FC<StudentFormProps> = ({
  value,
  onChange,
  onSubmit,
  submitLabel,
  loading = false,
}) => {
  const [validationError, setValidationError] = useState<string | null>(null);

  const updateField = (key: keyof StudentFeaturesPayload, num: number) => {
    setValidationError(null);
    onChange({ ...value, [key]: num });
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (
      value["Curricular units 1st sem (approved)"] >
      value["Curricular units 1st sem (enrolled)"]
    ) {
      setValidationError(
        "1st Semester Approved Units cannot exceed Enrolled Units."
      );
      return;
    }
    onSubmit();
  };

  return (
    <form onSubmit={handleSubmit} className="card space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-3">
        <h3 className="text-base font-bold text-navy-900">
          Student Early-Warning Profile
        </h3>
        <div className="flex flex-wrap gap-2">
          {Object.keys(PRESET_STUDENTS).map((presetName) => (
            <button
              key={presetName}
              type="button"
              onClick={() => {
                setValidationError(null);
                onChange({ ...PRESET_STUDENTS[presetName] });
              }}
              className="text-xs px-3 py-1.5 rounded-full bg-slate-100 hover:bg-teal-50 hover:text-teal-700 font-medium text-slate-700 transition-colors"
            >
              {presetName}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            1st Sem Units Enrolled
          </label>
          <input
            type="number"
            min={0}
            max={30}
            value={value["Curricular units 1st sem (enrolled)"]}
            onChange={(e) =>
              updateField("Curricular units 1st sem (enrolled)", Number(e.target.value))
            }
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            1st Sem Units Approved
          </label>
          <input
            type="number"
            min={0}
            max={30}
            value={value["Curricular units 1st sem (approved)"]}
            onChange={(e) =>
              updateField("Curricular units 1st sem (approved)", Number(e.target.value))
            }
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            1st Sem Grade (0–20)
          </label>
          <input
            type="number"
            min={0}
            max={20}
            step={0.1}
            value={value["Curricular units 1st sem (grade)"]}
            onChange={(e) =>
              updateField("Curricular units 1st sem (grade)", Number(e.target.value))
            }
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            1st Sem Evaluations
          </label>
          <input
            type="number"
            min={0}
            max={50}
            value={value["Curricular units 1st sem (evaluations)"]}
            onChange={(e) =>
              updateField("Curricular units 1st sem (evaluations)", Number(e.target.value))
            }
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            Without Evaluations
          </label>
          <input
            type="number"
            min={0}
            max={30}
            value={value["Curricular units 1st sem (without evaluations)"]}
            onChange={(e) =>
              updateField("Curricular units 1st sem (without evaluations)", Number(e.target.value))
            }
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            Admission Grade (0–200)
          </label>
          <input
            type="number"
            min={0}
            max={200}
            step={0.5}
            value={value["Admission grade"]}
            onChange={(e) => updateField("Admission grade", Number(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            Course / Program
          </label>
          <select
            value={value["Course"]}
            onChange={(e) => updateField("Course", Number(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm bg-white"
          >
            {COURSES.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            Tuition Fees Up to Date
          </label>
          <select
            value={value["Tuition fees up to date"]}
            onChange={(e) => updateField("Tuition fees up to date", Number(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm bg-white"
          >
            <option value={1}>Yes</option>
            <option value={0}>No</option>
          </select>
        </div>
        <div>
          <label className="block text-xs font-semibold text-slate-600 mb-1">
            Scholarship Holder
          </label>
          <select
            value={value["Scholarship holder"]}
            onChange={(e) => updateField("Scholarship holder", Number(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm bg-white"
          >
            <option value={1}>Yes</option>
            <option value={0}>No</option>
          </select>
        </div>
      </div>

      {validationError && (
        <div className="rounded-lg bg-red-50 border border-red-200 px-3 py-2 text-sm text-red-700">
          {validationError}
        </div>
      )}

      <div className="flex justify-end">
        <button type="submit" disabled={loading} className="btn-primary">
          {loading ? "Running Model..." : submitLabel}
        </button>
      </div>
    </form>
  );
};
