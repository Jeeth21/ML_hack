import React, { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import {
  Activity,
  BarChart3,
  GraduationCap,
  HeartHandshake,
  Home,
  Info,
  Menu,
  Network,
  ShieldAlert,
  TrendingUp,
  Users,
  X,
} from "lucide-react";

const NAV_ITEMS = [
  { to: "/", label: "Home", icon: Home },
  { to: "/dashboard", label: "Dashboard", icon: BarChart3 },
  { to: "/regression", label: "Academic Prediction", icon: TrendingUp },
  { to: "/classification", label: "Dropout Detection", icon: ShieldAlert },
  { to: "/clustering", label: "Student Clustering", icon: Network },
  { to: "/support", label: "Support & Simulator", icon: HeartHandshake },
  { to: "/performance", label: "Model Performance", icon: Activity },
  { to: "/team", label: "Team Contributions", icon: Users },
  { to: "/about", label: "About", icon: Info },
];

export const Layout: React.FC = () => {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <div className="min-h-screen flex flex-col bg-slate-50">
      <header className="sticky top-0 z-30 bg-navy-900 text-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-3 flex items-center justify-between">
          <NavLink to="/" className="flex items-center gap-2.5">
            <div className="p-2 rounded-lg bg-teal-600 text-white">
              <GraduationCap className="w-5 h-5" />
            </div>
            <div>
              <div className="font-bold text-base tracking-tight leading-none">
                ShikshaSetu
              </div>
              <div className="text-[11px] text-teal-200">
                Predict Early. Support Better.
              </div>
            </div>
          </NavLink>

          <nav className="hidden lg:flex items-center gap-1">
            {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                end={to === "/"}
                className={({ isActive }) =>
                  `flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium transition-colors ${
                    isActive
                      ? "bg-teal-700 text-white"
                      : "text-slate-200 hover:bg-slate-800 hover:text-white"
                  }`
                }
              >
                <Icon className="w-3.5 h-3.5" />
                {label}
              </NavLink>
            ))}
          </nav>

          <button
            type="button"
            onClick={() => setMobileOpen(!mobileOpen)}
            className="lg:hidden p-2 rounded-lg hover:bg-slate-800"
            aria-label="Toggle navigation"
          >
            {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>

        {mobileOpen && (
          <nav className="lg:hidden border-t border-slate-800 px-4 py-2 space-y-1">
            {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                end={to === "/"}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium ${
                    isActive ? "bg-teal-700 text-white" : "text-slate-200 hover:bg-slate-800"
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                {label}
              </NavLink>
            ))}
          </nav>
        )}
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 py-6">
        <Outlet />
      </main>

      <footer className="bg-white border-t border-slate-200 py-4 text-center text-xs text-slate-500">
        ShikshaSetu – Bridging Students to Success | Inclusive & Equitable Education | Human review required before any intervention.
      </footer>
    </div>
  );
};
