import React, { useState } from "react";
import { OrbitControls, Text } from "@react-three/drei";
import type { ClusterPoint } from "../../types/api";
import { WebGLCanvasWrapper } from "./WebGLCanvasWrapper";

const CLUSTER_COLORS: Record<number, string> = {
  0: "#3B82F6", // Moderate
  1: "#14B8A6", // Strong
  2: "#F59E0B", // Additional Support
};

interface ClusterSceneProps {
  points: ClusterPoint[];
  highlightedPca?: [number, number] | null;
  onSelectPoint?: (pt: ClusterPoint) => void;
}

export const ClusterScene: React.FC<ClusterSceneProps> = ({
  points,
  highlightedPca,
  onSelectPoint,
}) => {
  const [hovered, setHovered] = useState<ClusterPoint | null>(null);

  return (
    <div className="space-y-2">
      <WebGLCanvasWrapper
        cameraPosition={[0, 4, 10]}
        heightClass="h-96"
        fallbackTitle="3D Cluster Network unavailable (WebGL disabled)."
      >
        <color attach="background" args={["#0F172A"]} />
        <ambientLight intensity={0.8} />
        <directionalLight position={[5, 8, 5]} intensity={0.9} />
        <gridHelper args={[12, 12, "#334155", "#1E293B"]} />

        {points.map((pt, idx) => {
          const x = pt.PCA_1 * 0.9;
          const y = (pt.sem1_grade - 10) * 0.15;
          const z = pt.PCA_2 * 0.9;
          return (
            <mesh
              key={idx}
              position={[x, y, z]}
              onPointerOver={(e) => {
                e.stopPropagation();
                setHovered(pt);
              }}
              onClick={(e) => {
                e.stopPropagation();
                onSelectPoint?.(pt);
              }}
            >
              <sphereGeometry args={[0.09, 10, 10]} />
              <meshStandardMaterial color={CLUSTER_COLORS[pt.Cluster] ?? "#94A3B8"} />
            </mesh>
          );
        })}

        {highlightedPca && (
          <group position={[highlightedPca[0] * 0.9, 0.5, highlightedPca[1] * 0.9]}>
            <mesh>
              <sphereGeometry args={[0.24, 16, 16]} />
              <meshStandardMaterial color="#EF4444" emissive="#DC2626" emissiveIntensity={0.6} />
            </mesh>
            <Text position={[0, 0.45, 0]} fontSize={0.28} color="#FCA5A5" anchorX="center">
              Selected Student
            </Text>
          </group>
        )}

        <OrbitControls enablePan={true} minDistance={4} maxDistance={20} />
      </WebGLCanvasWrapper>

      <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600 px-1">
        <div className="flex flex-wrap items-center gap-4">
          <span className="inline-flex items-center gap-1.5">
            <span className="w-2.5 h-2.5 rounded-full bg-teal-500" /> Strong Engagement
          </span>
          <span className="inline-flex items-center gap-1.5">
            <span className="w-2.5 h-2.5 rounded-full bg-blue-500" /> Moderate Engagement
          </span>
          <span className="inline-flex items-center gap-1.5">
            <span className="w-2.5 h-2.5 rounded-full bg-amber-500" /> Additional Support
          </span>
          {highlightedPca && (
            <span className="inline-flex items-center gap-1.5 font-semibold text-red-600">
              <span className="w-2.5 h-2.5 rounded-full bg-red-500" /> Selected Student
            </span>
          )}
        </div>
        {hovered && (
          <span className="font-medium text-navy-900">
            Hover: {hovered.Pattern_Label} | 1st Sem Grade: {hovered.sem1_grade.toFixed(1)} | PCA: ({hovered.PCA_1.toFixed(2)}, {hovered.PCA_2.toFixed(2)})
          </span>
        )}
      </div>
    </div>
  );
};
