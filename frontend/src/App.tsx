import React from "react";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import { Layout } from "./components/layout/Layout";
import { About } from "./pages/About";
import { Classification } from "./pages/Classification";
import { Clustering } from "./pages/Clustering";
import { Dashboard } from "./pages/Dashboard";
import { Home } from "./pages/Home";
import { ModelPerformance } from "./pages/ModelPerformance";
import { Regression } from "./pages/Regression";
import { StudentSupport } from "./pages/StudentSupport";
import { TeamContributions } from "./pages/TeamContributions";

export const App: React.FC = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="regression" element={<Regression />} />
          <Route path="classification" element={<Classification />} />
          <Route path="clustering" element={<Clustering />} />
          <Route path="support" element={<StudentSupport />} />
          <Route path="performance" element={<ModelPerformance />} />
          <Route path="team" element={<TeamContributions />} />
          <Route path="about" element={<About />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
};

export default App;
