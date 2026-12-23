import React from "react";

export const About: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-navy-900">About ShikshaSetu</h2>
        <p className="text-sm text-slate-600">
          Inclusive and Equitable Education — Machine Learning Hackathon (Problem Statement 06).
        </p>
      </div>

      <div className="card space-y-3">
        <h3 className="font-bold text-navy-900">Architecture & Legacy Preservation</h3>
        <p className="text-sm text-slate-700 leading-relaxed">
          ShikshaSetu has been upgraded to a modern{" "}
          <strong>React + TypeScript + Three.js → FastAPI → Scikit-learn/Joblib</strong>{" "}
          full-stack architecture while preserving all original four-member ML pipelines,
          notebooks, evaluation reports, and the legacy Streamlit dashboard in{" "}
          <code>member4_dashboard/app.py</code>.
        </p>
      </div>

      <div className="card space-y-3">
        <h3 className="font-bold text-navy-900">Dataset Attribution & Ethical Principles</h3>
        <p className="text-sm text-slate-700 leading-relaxed">
          <strong>Dataset:</strong> UCI Machine Learning Repository –{" "}
          <em>Predict Students' Dropout and Academic Success</em> (4,424 records, 37 attributes).
        </p>
        <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1">
          <li>Predictions are early-warning indicators, never guaranteed outcomes.</li>
          <li>Human advisor review is mandatory before any intervention or outreach.</li>
          <li>All 2nd-semester columns are excluded from early-warning inputs to prevent leakage.</li>
        </ul>
      </div>
    </div>
  );
};
