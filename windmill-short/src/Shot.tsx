import React, { useMemo } from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useFrame, useThree } from "@react-three/fiber";
import * as THREE from "three";
import * as grandpa from "./direction";
import * as boy from "./boy/direction";
import { look } from "./kit";
import { BOY, WORDS, type Word } from "./cues";
import { makeDof } from "./dof";

const STORY = { grandpa: { ...grandpa, WORDS, dof: false }, boy: { ...boy, WORDS: BOY.WORDS, dof: true } };
export type Story = keyof typeof STORY;
const Dof: React.FC = () => { const run = useMemo(makeDof, []); useFrame(({ gl, scene, camera }) => run(gl, scene, camera as THREE.PerspectiveCamera), 1); return null; };
const Scene: React.FC<{ gray: boolean; story: Story }> = ({ gray, story }) => {
  const f = useCurrentFrame(); const { scene, camera, gl } = useThree(), S = STORY[story];
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const s = useMemo<any>(() => { look.gray = gray; return S.makeStage(); }, [gray, S]);
  gl.toneMapping = THREE.NoToneMapping; gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap; scene.background = null; scene.fog = s.W.scene.fog;
  if (!scene.children.includes(s.W.scene)) scene.add(s.W.scene);
  S.direct(f, s, camera as THREE.PerspectiveCamera); return null;
};
const Caption: React.FC<{ words: Word[] }> = ({ words }) => {
  const f = useCurrentFrame(), t = f / 30; let c: Word | null = null; for (const x of words) if (t >= x.s - 0.02) c = x;
  const pop = c ? Math.min(1, 0.86 + 0.07 * (f - Math.round(c.s * 30) + 1)) : 1;
  return <div style={{ position: "absolute", top: "70.5%", width: "100%", textAlign: "center", fontFamily: "'Arial Black','DejaVu Sans',sans-serif", fontWeight: 900, fontSize: 84, color: "#fff", WebkitTextStroke: "14px #241726", paintOrder: "stroke fill", transform: `scale(${pop})` }}>{c?.w}</div>;
};
export const Shot: React.FC<{ gray: boolean; audio: boolean; story: Story }> = ({ gray, audio, story }) => (
  <AbsoluteFill style={{ backgroundColor: "#777" }}>
    <ThreeCanvas width={1080} height={1920} shadows camera={{ fov: 50, near: 0.1, far: 1200 }} gl={{ antialias: !STORY[story].dof, preserveDrawingBuffer: true }}><Scene gray={gray} story={story} />{STORY[story].dof ? <Dof /> : null}</ThreeCanvas>
    <Caption words={STORY[story].WORDS} />
    {audio ? <Audio src={staticFile("mix.wav")} /> : null}
  </AbsoluteFill>
);
