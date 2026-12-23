import React from "react";
import { Line, OrbitControls, Text } from "@react-three/drei";
import { WebGLCanvasWrapper } from "./WebGLCanvasWrapper";

interface PredictionSceneProps {
  predictedOutcome: string;
  probabilities: Record<string, number>;
}

const OUTCOME_CFG = [
  { key: "Graduate", x: -2.4, color: "#0D9488" },
  { key: "Enrolled", x: 0.0, color: "#2563EB" },
  { key: "Dropout", x: 2.4, color: "#DC2626" },
];

export const PredictionScene: React.FC<PredictionSceneProps> = ({
  predictedOutcome,
  probabilities,
}) => {
  return (
    <WebGLCanvasWrapper
      cameraPosition={[0, 3.2, 7.5]}
      heightClass="h-72"
      fallbackTitle="3D Prediction View unavailable (WebGL disabled)."
    >
      <color attach="background" args={["#0F172A"]} />
      <ambientLight intensity={0.75} />
      <directionalLight position={[4, 8, 4]} intensity={1.0} />

      {/* Central Student Profile Node */}
      <mesh position={[0, 0.4, 2.2]}>
        <sphereGeometry args={[0.35, 16, 16]} />
        <meshStandardMaterial color="#E2E8F0" />
      </mesh>
      <Text position={[0, -0.2, 2.2]} fontSize={0.24} color="#CBD5E1" anchorX="center">
        Student Profile ({predictedOutcome})
      </Text>

      {/* Outcome Probability Pillars */}
      {OUTCOME_CFG.map(({ key, x, color }) => {
        const prob = probabilities[key] ?? 0;
        const height = Math.max(0.25, prob * 3.4);
        const isWinner = key === predictedOutcome;
        return (
          <group key={key}>
            <mesh position={[x, height / 2, -0.6]}>
              <cylinderGeometry args={[0.42, 0.42, height, 20]} />
              <meshStandardMaterial
                color={color}
                emissive={isWinner ? color : "#000000"}
                emissiveIntensity={isWinner ? 0.4 : 0}
              />
            </mesh>
            <Text position={[x, height + 0.35, -0.6]} fontSize={0.24} color="#F8FAFC" anchorX="center">
              {key}: {(prob * 100).toFixed(1)}%
            </Text>
            <Line
              points={[
                [0, 0.4, 2.2],
                [x, height / 2, -0.6],
              ]}
              color={color}
              lineWidth={isWinner ? 2.5 : 1}
            />
          </group>
        );
      })}

      <OrbitControls enablePan={false} minDistance={5} maxDistance={13} />
    </WebGLCanvasWrapper>
  );
};
