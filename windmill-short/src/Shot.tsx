import React, { useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { direct, makeStage } from "./direction";
import { look } from "./kit";
import { WORDS } from "./cues";

const Scene: React.FC<{ gray: boolean }> = ({ gray }) => {
  const f = useCurrentFrame(); const { scene, camera, gl } = useThree();
  const s = useMemo(() => { look.gray = gray; return makeStage(); }, [gray]);
  gl.toneMapping = THREE.NoToneMapping; gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap; scene.background = null; scene.fog = s.W.scene.fog;
  if (!scene.children.includes(s.W.scene)) scene.add(s.W.scene);
  direct(f, s, camera as THREE.PerspectiveCamera); return null;
};
const Caption: React.FC = () => {
  const t = useCurrentFrame() / 30; let w = ""; for (const x of WORDS) if (t >= x.s - 0.02) w = x.w;
  return <div style={{ position: "absolute", top: "70.5%", width: "100%", textAlign: "center", fontFamily: "'Arial Black','DejaVu Sans',sans-serif", fontWeight: 900, fontSize: 84, color: "#fff", WebkitTextStroke: "14px #241726", paintOrder: "stroke fill" }}>{w}</div>;
};
export const Shot: React.FC<{ gray: boolean; audio: boolean }> = ({ gray, audio }) => (
  <AbsoluteFill style={{ backgroundColor: "#777" }}>
    <ThreeCanvas width={1080} height={1920} shadows camera={{ fov: 50, near: 0.1, far: 1200 }} gl={{ antialias: true, preserveDrawingBuffer: true }}><Scene gray={gray} /></ThreeCanvas>
    <Caption />
    {audio ? <Audio src={staticFile("mix.wav")} /> : null}
  </AbsoluteFill>
);
