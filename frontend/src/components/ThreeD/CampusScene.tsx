import React, { useMemo, useRef } from "react";
import { useFrame } from "@react-three/fiber";
import { Line, OrbitControls, Text } from "@react-three/drei";
import * as THREE from "three";
import { WebGLCanvasWrapper } from "./WebGLCanvasWrapper";

const BUILDINGS = [
  { pos: [-3.2, 0.8, -1.6] as [number, number, number], size: [1.6, 1.6, 1.6] as [number, number, number], color: "#0D9488", label: "Academic Hub" },
  { pos: [3.2, 1.0, -1.4] as [number, number, number], size: [1.5, 2.0, 1.5] as [number, number, number], color: "#1D4ED8", label: "Advisory Wing" },
  { pos: [-2.4, 0.65, 2.6] as [number, number, number], size: [1.4, 1.3, 1.4] as [number, number, number], color: "#0F766E", label: "Mentoring Lab" },
  { pos: [2.6, 0.75, 2.4] as [number, number, number], size: [1.5, 1.5, 1.5] as [number, number, number], color: "#2563EB", label: "Support Centre" },
];

const CampusContent: React.FC = () => {
  const ringRef = useRef<THREE.Group>(null);

  const studentNodes = useMemo(() => {
    const pts: Array<[number, number, number]> = [];
    for (let i = 0; i < 12; i++) {
      const angle = (i / 12) * Math.PI * 2;
      pts.push([Math.cos(angle) * 4.5, 0.45 + (i % 3) * 0.2, Math.sin(angle) * 3.8]);
    }
    return pts;
  }, []);

  useFrame((_, delta) => {
    if (ringRef.current) {
      ringRef.current.rotation.y += delta * 0.14;
    }
  });

  return (
    <>
      <color attach="background" args={["#0F172A"]} />
      <ambientLight intensity={0.7} />
      <directionalLight position={[6, 10, 6]} intensity={1.1} />

      {/* Campus Ground */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}>
        <circleGeometry args={[6.5, 48]} />
        <meshStandardMaterial color="#1E293B" />
      </mesh>

      {/* Central Beacon */}
      <mesh position={[0, 1.1, 0]}>
        <cylinderGeometry args={[0.35, 0.55, 2.2, 16]} />
        <meshStandardMaterial color="#14B8A6" emissive="#0F766E" emissiveIntensity={0.35} />
      </mesh>
      <Text position={[0, 2.55, 0]} fontSize={0.34} color="#CCFBF1" anchorX="center">
        ShikshaSetu
      </Text>

      {/* Learning Zone Buildings & Connections */}
      {BUILDINGS.map((b) => (
        <group key={b.label}>
          <mesh position={b.pos}>
            <boxGeometry args={b.size} />
            <meshStandardMaterial color={b.color} />
          </mesh>
          <Text position={[b.pos[0], b.pos[1] + b.size[1] / 2 + 0.35, b.pos[2]]} fontSize={0.24} color="#E2E8F0" anchorX="center">
            {b.label}
          </Text>
          <Line
            points={[
              [0, 0.8, 0],
              [b.pos[0], b.pos[1], b.pos[2]],
            ]}
            color="#2DD4BF"
            lineWidth={1.5}
          />
        </group>
      ))}

      {/* Orbiting Student Nodes */}
      <group ref={ringRef}>
        {studentNodes.map((pos, idx) => (
          <mesh key={idx} position={pos}>
            <sphereGeometry args={[0.14, 12, 12]} />
            <meshStandardMaterial color={idx % 3 === 0 ? "#F59E0B" : "#2DD4BF"} />
          </mesh>
        ))}
      </group>

      <OrbitControls enablePan={false} maxPolarAngle={Math.PI / 2.15} minDistance={6} maxDistance={16} />
    </>
  );
};

export const CampusScene: React.FC = () => {
  return (
    <WebGLCanvasWrapper cameraPosition={[0, 5.5, 10.5]} heightClass="h-80 md:h-96">
      <CampusContent />
    </WebGLCanvasWrapper>
  );
};
