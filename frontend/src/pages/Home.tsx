import React from "react";
import { Link } from "react-router-dom";
import {
  ArrowRight,
  BarChart3,
  HeartHandshake,
  Network,
  ShieldAlert,
  TrendingUp,
} from "lucide-react";
import { CampusScene } from "../components/ThreeD/CampusScene";

export const Home: React.FC = () => {
  return (
    <div className="space-y-8">
      {/* Hero Section */}
      <section className="rounded-2xl bg-gradient-to-br from-navy-900 via-navy-800 to-teal-700 text-white p-6 md:p-10 shadow-lg grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div className="lg:col-span-6 space-y-4">
          <span className="inline-block px-3 py-1 rounded-full bg-teal-600/30 border border-teal-300/30 text-teal-100 text-xs font-semibold tracking-wide">
            Inclusive & Equitable Education • Problem Statement 06
          </span>
          <h1 className="text-3xl md:text-4xl font-extrabold tracking-tight leading-tight">
            ShikshaSetu – Bridging Students to Success
          </h1>
          <p className="text-teal-100 text-base font-medium">
            “Predict Early. Support Better. Help Every Student Succeed.”
          </p>
          <p className="text-slate-200 text-sm leading-relaxed">
            ShikshaSetu is an ethical, full-stack student support platform powered by
            four integrated machine learning and analytics modules (Student Performance Prediction,
            Student Dropout Risk Analysis, Student Segmentation &amp; Clustering, and Interactive
            Dashboard &amp; Student Support) built on the UCI Student Dropout &amp; Academic Success dataset.
          </p>
          <div className="flex flex-wrap gap-3 pt-2">
            <Link to="/dashboard" className="btn-primary">
              Open Main Dashboard <ArrowRight className="w-4 h-4" />
            </Link>
            <Link
              to="/support"
              className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-white/10 hover:bg-white/20 text-white text-sm font-semibold transition-colors"
            >
              Student Support & Simulator
            </Link>
          </div>
        </div>

        <div className="lg:col-span-6">
          <CampusScene />
          <p className="text-[11px] text-teal-100/80 text-center mt-2">
            Interactive 3D Digital Campus — Drag to rotate, scroll to zoom
          </p>
        </div>
      </section>

      {/* Ethical Pledge */}
      <div className="rounded-xl bg-teal-50 border-l-4 border-teal-700 p-4 text-sm text-teal-900">
        <strong>Ethical Safeguard:</strong> ShikshaSetu supports students through early
        mentoring and advisor outreach—it never punishes or permanently labels learners.
        Human review is required before any intervention.
      </div>

      {/* Main Features */}
      <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          {
            to: "/regression",
            icon: TrendingUp,
            title: "Student Performance Prediction",
            desc: "Ridge Regression pipeline estimating 2nd-semester academic grades.",
          },
          {
            to: "/classification",
            icon: ShieldAlert,
            title: "Student Dropout Risk Analysis",
            desc: "Balanced early-warning classifier estimating outcome probabilities.",
          },
          {
            to: "/clustering",
            icon: Network,
            title: "Student Segmentation & Clustering",
            desc: "K-Means & 3D PCA network revealing student engagement patterns.",
          },
          {
            to: "/dashboard",
            icon: BarChart3,
            title: "Interactive Dashboard & Student Support",
            desc: "Live cohort metrics, model performance, and What-If Simulator.",
          },
        ].map(({ to, icon: Icon, title, desc }) => (
          <Link
            key={to}
            to={to}
            className="card hover:border-teal-600 hover:shadow-md transition-all group"
          >
            <div className="p-2.5 rounded-lg bg-teal-50 text-teal-700 w-fit mb-3 group-hover:bg-teal-700 group-hover:text-white transition-colors">
              <Icon className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-navy-900 mb-1">{title}</h3>
            <p className="text-xs text-slate-600 leading-relaxed">{desc}</p>
          </Link>
        ))}
      </section>
    </div>
  );
};
