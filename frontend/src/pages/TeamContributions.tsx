import React from "react";

const MEMBERS = [
  {
    role: "Member 1 – Regression & Academic Performance Prediction",
    folder: "member1_regression/",
    summary:
      "Built the leak-free regression pipeline predicting 2nd-semester grades using Ridge, Random Forest, and Gradient Boosting Regressors evaluated with MAE, RMSE, and R².",
    cmd: "python member1_regression/regression.py",
  },
  {
    role: "Member 2 – Dropout Detection & Classification",
    folder: "member2_classification/",
    summary:
      "Built the stratified 3-class early-warning classifier (Dropout, Enrolled, Graduate) with balanced class weights, Dropout recall/F1 optimization, and confusion matrix evaluation.",
    cmd: "python member2_classification/classification.py",
  },
  {
    role: "Member 3 – K-Means Student Clustering",
    folder: "member3_clustering/",
    summary:
      "Developed unsupervised K-Means clustering (K=2..8) with StandardScaler, Elbow Method, Silhouette Score evaluation (K=3, 0.3260), and 2D/3D PCA projections.",
    cmd: "python member3_clustering/clustering.py",
  },
  {
    role: "Member 4 – Full-Stack Integration, API & 3D Visualization",
    folder: "backend/ & frontend/ (legacy Streamlit in member4_dashboard/)",
    summary:
      "Built the FastAPI REST backend serving all pre-trained Joblib models and the React + TypeScript + Tailwind + Three.js frontend with What-If Simulator.",
    cmd: "uvicorn backend.main:app --reload --port 8000",
  },
];

export const TeamContributions: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">
          Team Technical Contributions
        </h2>
        <p className="text-sm text-slate-600">
          Four-member separation preserved across independent ML modules and full-stack integration.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {MEMBERS.map((m) => (
          <div key={m.role} className="card space-y-3 border-t-4 border-t-teal-700">
            <h3 className="font-bold text-navy-900">{m.role}</h3>
            <div className="text-xs font-mono text-teal-800 bg-teal-50 px-2.5 py-1 rounded w-fit">
              {m.folder}
            </div>
            <p className="text-sm text-slate-600 leading-relaxed">{m.summary}</p>
            <div>
              <div className="text-[11px] font-semibold uppercase text-slate-400 mb-1">
                Independent Execution
              </div>
              <pre className="text-xs bg-slate-900 text-slate-100 p-2.5 rounded-lg overflow-x-auto">
                {m.cmd}
              </pre>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
