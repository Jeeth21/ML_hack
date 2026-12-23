import React, { Component, Suspense, useEffect, useState } from "react";
import { Canvas } from "@react-three/fiber";

interface ErrorBoundaryState {
  hasError: boolean;
}

class ThreeErrorBoundary extends Component<
  { children: React.ReactNode; fallback: React.ReactNode },
  ErrorBoundaryState
> {
  state: ErrorBoundaryState = { hasError: false };

  static getDerivedStateFromError(): ErrorBoundaryState {
    return { hasError: true };
  }

  render() {
    if (this.state.hasError) {
      return this.props.fallback;
    }
    return this.props.children;
  }
}

function isWebGLAvailable(): boolean {
  try {
    const canvas = document.createElement("canvas");
    return !!(
      window.WebGLRenderingContext &&
      (canvas.getContext("webgl2") || canvas.getContext("webgl"))
    );
  } catch {
    return false;
  }
}

interface WebGLCanvasWrapperProps {
  children: React.ReactNode;
  cameraPosition?: [number, number, number];
  heightClass?: string;
  fallbackTitle?: string;
}

export const WebGLCanvasWrapper: React.FC<WebGLCanvasWrapperProps> = ({
  children,
  cameraPosition = [0, 5, 11],
  heightClass = "h-80",
  fallbackTitle = "Interactive 3D view unavailable (WebGL disabled on this device).",
}) => {
  const [webglOk, setWebglOk] = useState<boolean | null>(null);

  useEffect(() => {
    setWebglOk(isWebGLAvailable());
  }, []);

  const fallback = (
    <div
      className={`${heightClass} w-full rounded-xl bg-slate-100 border border-slate-200 flex flex-col items-center justify-center p-6 text-center`}
    >
      <p className="text-sm font-semibold text-navy-900">{fallbackTitle}</p>
      <p className="text-xs text-slate-500 mt-1">
        All ML predictions, charts, and support tools remain fully operational.
      </p>
    </div>
  );

  if (webglOk === null) {
    return (
      <div
        className={`${heightClass} w-full rounded-xl bg-slate-100 animate-pulse flex items-center justify-center text-xs text-slate-500`}
      >
        Initializing 3D Scene...
      </div>
    );
  }

  if (!webglOk) return fallback;

  return (
    <ThreeErrorBoundary fallback={fallback}>
      <div className={`${heightClass} w-full rounded-xl overflow-hidden bg-slate-900 border border-slate-800`}>
        <Suspense
          fallback={
            <div className="h-full flex items-center justify-center text-xs text-slate-300">
              Loading 3D geometry...
            </div>
          }
        >
          <Canvas camera={{ position: cameraPosition, fov: 45 }} dpr={[1, 1.5]}>
            {children}
          </Canvas>
        </Suspense>
      </div>
    </ThreeErrorBoundary>
  );
};
