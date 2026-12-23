import React from "react";

const MODULES = [
  {
    title: "Student Performance Prediction",
    subtitle: "Regression & Continuous Grade Estimation",
    summary:
      "Leak-free regression pipeline predicting 2nd-semester grades using Ridge, Random Forest, and Gradient Boosting Regressors evaluated with MAE, RMSE, and R².",
    cmd: "python member1_regression/regression.py",
  },
  {
    title: "Student Dropout Risk Analysis",
    subtitle: "Early-Warning Outcome Classification",
    summary:
      "Stratified 3-class early-warning classifier (Dropout, Enrolled, Graduate) with balanced class weights, Dropout recall/F1 optimization, and confusion matrix evaluation.",
    cmd: "python member2_classification/classification.py",
  },
  {
    title: "Student Segmentation & Clustering",
    subtitle: "Unsupervised Engagement Pattern Discovery",
    summary:
      "Unsupervised K-Means clustering (K=2..8) with StandardScaler, Elbow Method, Silhouette Score evaluation (K=3, 0.3260), and 2D/3D PCA projections.",
    cmd: "python member3_clustering/clustering.py",
  },
  {
    title: "Interactive Dashboard & Student Support",
    subtitle: "Full-Stack API, 3D Visualization & What-If Simulator",
    summary:
      "FastAPI REST backend serving all pre-trained Joblib models and the React + TypeScript + Tailwind + Three.js frontend with interactive 3D scenes and What-If Simulator.",
    cmd: "uvicorn backend.main:app --reload --port 8000",
  },
];

export const TeamContributions: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">
          Core Technical Modules &amp; Architecture
        </h2>
        <p className="text-sm text-slate-600">
          ShikshaSetu integrates four modular analytical and engineering components into one unified student support platform.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {MODULES.map((m) => (
          <div key={m.title} className="card space-y-3 border-t-4 border-t-teal-700">
            <div>
              <h3 className="font-bold text-navy-900">{m.title}</h3>
              <div className="text-xs font-medium text-teal-700 mt-0.5">{m.subtitle}</div>
            </div>
            <p className="text-sm text-slate-600 leading-relaxed">{m.summary}</p>
            <div>
              <div className="text-[11px] font-semibold uppercase text-slate-400 mb-1">
                Module Execution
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
