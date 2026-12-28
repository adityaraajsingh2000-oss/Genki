// DIRECTION: camera + every character as a pure function of the frame. Beats hang on words (cues.ts).
import * as THREE from "three";
import { clamp, hash, hit, idle, lerp, minJerk, span, wobble } from "./anim";
import { Actor, type ActorOpts, type Pose, type V2 } from "./actor";
import { at, DURATION } from "./cues";
import { makeBlade, makeCup, makeWindmill, makeWorld3D, NY } from "./world";
import { makeBurst, makeCable, makeClip, makeCow, makeFeetSign, makeField, makeGrid, makeKnobSign, makePlug, makeScale, makeTank, makeValley } from "./props";
import { box, v3 } from "./kit";
export { DURATION };

const CAST: Record<string, ActorOpts> = {
  op: { h: 1.75, seed: 3, jacket: "#3f7fc0", strap: "#2d5f9c", pants: "#2d4f80", boots: "#241726", hat: "cap", cap: "#d8432f" },
  eng: { h: 1.8, seed: 8, jacket: "#a8693a", pants: "#4a3a3a", boots: "#241726", hat: "hair", hair: "#5a3422", moustache: "#5a3422", buttons: "#f2dfb0" },
  gramps: { h: 1.6, seed: 14, jacket: "#5d8f52", strap: "#c9b48a", pants: "#4a4a5a", boots: "#241726", hat: null, moustache: "#e9e6e0", beard: "#f2efe9" },
  c1: { h: 1.75, seed: 21, jacket: "#e0a02f", strap: "#c97f1f", pants: "#4a4a5a", boots: "#241726", hat: "cap", cap: "#f2c93c" },
  c2: { h: 1.62, seed: 33, jacket: "#c9563f", strap: "#a83f2f", pants: "#4a4a5a", boots: "#241726", hat: "cap", cap: "#f2c93c", moustache: "#2a201a", build: "stout" },
  t1: { h: 1.7, seed: 41, jacket: "#7b5ac9", pants: "#3b3f52", boots: "#241726", hat: "tophat" },
  t2: { h: 1.6, seed: 52, jacket: "#d9789a", pants: "#3b3f52", boots: "#241726", hat: "bonnet" },
  sol: { h: 1.7, seed: 63, jacket: "#6f7f4a", pants: "#4b5633", boots: "#241726", hat: "cap", cap: "#59683a" },
};

// ---- shot list: every cut sits on a word ----
const C = {
  hook: 0, grid: at("You see,") - 2, build: at("So one engineer") - 2, knob: at("called, and this") - 3, two: at("Two blades.") - 3, day1: at("And on day") - 2, valley: at("The valley") - 3, why: at("But why") - 3,
  flex: at("Every turn,") - 3, root: at("And near the") - 3, crew: at("The crew") - 3, war: at("But there's") - 3, patch: at("So they patch") - 3, three: at("Then, at three") - 4, sky: at("Outside, eight") - 4, land: at("and lands") - 3,
  other: at("The other blade") - 3, crawl: at("He crawls") - 3, nobody: at("Nobody built") - 3, field: at("Today, one") - 3, end: at("And the man") - 3,
};
export const CUTS = C; export type ShotId = keyof typeof C; const ORDER = Object.keys(C) as ShotId[];
export const shotAt = (f: number): ShotId => { let r: ShotId = "hook"; for (const k of ORDER) if (f >= C[k]) r = k; return r; };

export function makeStage() {
  const W = makeWorld3D(), M = makeWindmill(); W.scene.add(M.g);
  const A: Record<string, Actor> = {}; for (const k in CAST) { A[k] = new Actor(CAST[k]); W.scene.add(A[k].group); }
  const S = (g: THREE.Object3D) => { W.scene.add(g); return g; };
  const plug = makePlug(), cable = makeCable(), grid = makeGrid(), sign = makeKnobSign(), scale = makeScale(), b1 = makeBlade(7.5, 1.45), b2 = makeBlade(7.5, 1.45), clip = makeClip(), tank = makeTank(), cow = makeCow(), ft = makeFeetSign(), dust = makeBurst(16, "#efe6d8"), spark = makeBurst(12, "#ffe27a", true), valley = makeValley(), field = makeField(), loose = makeBlade(13, 1.7), cup2 = makeCup();
  const plat = new THREE.Group(); box(plat, 5.6, 0.16, 1.3, "#d9a05c", 0, -0.08, 0, 0.03); box(plat, 5.6, 0.08, 0.08, "#8a5f3c", 0, 0.75, -0.6); for (const x of [-2.7, 0, 2.7]) box(plat, 0.08, 0.8, 0.08, "#8a5f3c", x, 0.38, -0.6);
  valley.g.position.x = 1000; field.g.position.x = 2000;
  const P = { plug, cable: cable.g, grid, sign: sign.g, scale: scale.g, b1: b1.g, b2: b2.g, clip: clip.g, tank: tank.g, cow: cow.g, ft, dust: dust.g, spark: spark.g, valley: valley.g, field: field.g, loose: loose.g, cup2, plat }; for (const k in P) S(P[k as keyof typeof P]);
  return { W, M, A, P, cable, sign, scale, clip, tank, cow, dust, spark, valley, field, loose, b1, b2 };
}
export type Stage = ReturnType<typeof makeStage>;

const hide = (s: Stage) => {
  for (const k in s.A) { s.A[k].group.visible = false; s.A[k].group.scale.setScalar(1); s.A[k].beardLen = 0; } for (const k in s.P) { const o = s.P[k as keyof typeof s.P]; o.visible = false; }
  s.M.g.visible = true; s.M.g.position.set(0, 0, 0); s.M.g.rotation.set(0, 0, 0); s.M.g.scale.setScalar(1); s.M.cab.visible = true; s.M.cab.rotation.set(0, 0, 0); s.M.cab.position.set(0, NY, 0); s.M.tower.forEach((t) => { t.visible = true; t.scale.setScalar(1); }); s.M.rotor.visible = true; s.M.rotor.scale.setScalar(1); s.M.pa.visible = s.M.pb.visible = true; s.M.pa.scale.setScalar(1); s.M.pb.scale.setScalar(1);
  s.M.A.bend(0); s.M.B.bend(0); s.M.crack(0); s.M.patch.visible = false; s.M.lamp.rotation.z = 0; s.M.lever.rotation.z = -0.5; s.M.cup.visible = true; s.M.cup.position.set(1.8, 0.72, 0.35); s.M.cup.rotation.set(0, 0, 0); s.M.stool.rotation.set(0, 0, 0); s.M.stool.position.set(0.75, 0, 0.35); s.M.crate.position.set(1.85, 0, 0.25); s.M.light.intensity = 14; s.W.hill.visible = true; s.W.sun.visible = true;
};
type Key = [f: number, pos: V3, look: V3, fov?: number]; type V3 = [number, number, number];
/** camera through keys: each leg is one smooth bell; a slow push keeps it alive while it rests */
const camera = (cam: THREE.PerspectiveCamera, f: number, keys: Key[], roll = 0, drift = 0.0009) => {
  let i = 0; while (i < keys.length - 2 && f >= keys[i + 1][0]) i++; const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)], t = b === a ? 1 : span(f, a[0], b[0]);
  const p = v3(...a[1]).lerp(v3(...b[1]), t), l = v3(...a[2]).lerp(v3(...b[2]), t); p.sub(l).multiplyScalar(1 - drift * (f - keys[0][0])).add(l);
  cam.position.copy(p); cam.up.set(Math.sin(roll), Math.cos(roll), 0); cam.lookAt(l); const fv = lerp(a[3] ?? 50, b[3] ?? a[3] ?? 50, t); if (cam.fov !== fv) { cam.fov = fv; } cam.near = 0.1; cam.far = 1200; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
};
const TURN = 0.115; // rotor radians per frame
const HOOK0 = -3.32;  // rotor angle at frame 0; the last frame lands on it again

export function direct(f: number, s: Stage, cam: THREE.PerspectiveCamera) {
  const id = shotAt(f), t0 = C[id], u = f - t0, { W, M, A, P } = s; hide(s);
  let tint = new THREE.Color(1, 1, 1); const show: [Actor, Pose][] = [];
  const act = (k: string, x: number, y: number, z: number, p: Pose) => { A[k].at(x, y, z).group.visible = true; show.push([A[k], p]); return A[k]; };
  const w = (ph: string, k = 0) => at(ph, k);
  const sway = (seed: number, a = 1) => 0.05 * idle(f, seed, a);
  const sit: Pose = { crouch: 0.56, fL: [-0.36, 0], fR: [0.3, 0] }; // hips on the stool (0.62 m)

  if (id === "hook") {
    // He sips, the camera falls back to show WHERE he is; on "blades" one lets go.
    tint = W.setMood("night", v3(0, 18, 0), 24); W.moon.position.set(-62, 66, -300);
    const go = w("blades left."), k = f - go, jolt = k > 0 ? 0.22 * wobble(f, go, 0.35, 12) : 0; M.spin(HOOK0 + f * TURN * 1.3); M.A.bend(0.25); M.B.bend(0.25 + 0.1 * Math.sin(f * 0.4));
    M.g.rotation.z = 0.02 * Math.sin(f * 0.3) * (f > go - 20 ? 1 : 0.2) + jolt * 0.12; M.lamp.rotation.z = 0.18 * Math.sin(f * 0.17) + jolt;
    if (k >= 0) { M.pa.visible = false; const L = P.loose; L.visible = true; const a0 = HOOK0 + go * TURN * 1.3, d = v3(-Math.sin(a0), Math.cos(a0), 0); void d; const tt = k / 30; L.position.set(lerp(d.x * 0.45, 1.5, clamp(tt)), 21.75 + d.y * 0.45 + 9 * tt - 5 * tt * tt, -3 + 31 * tt); L.rotation.set(0.5 * tt, 0, a0 + k * 0.1); s.loose.bend(0.1); }
    const sip = f < 34 ? 0.5 + 0.5 * Math.sin(f * 0.18 - 1.0) : 0; M.cup.visible = false; P.cup2.visible = true;
    const sh = f >= go + 4, R: V2 = sh ? [0.55, 0.62 + 0.03 * Math.sin(f)] : [lerp(0.4, 0.13, sip), lerp(0.05, 0.42, sip)];
    act("op", 0.75, NY, 0.72, { ...sit, face: sh ? "shock" : f > 62 ? "nervous" : sip > 0.6 ? "smile_closed" : "smile", look: f > 62 ? 0.5 : 0, R, L: sh ? [-0.55, 0.65] : [-0.33, -0.35], bendL: sh ? -1 : -1, headDrop: sh ? 0.4 : 0, lift: sh ? 0.18 * Math.abs(wobble(f, go + 4, 0.3, 8)) : 0, headTilt: sway(1) });
    camera(cam, f, [[-16, [0.35, 21.55, 5.2], [0.35, 21.35, 0]], [84, [3, 22, 40], [0, 21, 0]], [140, [2, 23, 47], [-0.5, 21.5, 0]]]);
  } else if (id === "grid") {
    // The engineer drags a giant plug across the field to the grid; two locals judge him.
    tint = W.setMood("day", v3(0, 0, 26), 14); M.g.visible = false; const pl = w("plugged a"), z = 28, end = w("power grid.", 1), x = lerp(-3.0, -0.53, span(f, t0 - 20, end - 5)), lunge = hit(f, end - 8, { antic: 5, act: 3, settle: 8, over: 0.12 });
    P.grid.visible = true; P.grid.position.set(1.65, -0.25, z); const px = x + 0.85 + 0.36 * lunge, py = 1.1 + 0.02 * Math.sin(f * 0.7); P.plug.visible = true; P.plug.position.set(px, py, z + 0.12); P.cable.visible = true; s.cable.set(v3(-9, 0.06, z + 1.5), v3(px - 0.5, py, z + 0.12));
    const plugged = f >= end + 2; s.spark.g.position.set(1.25, 1.1, z + 0.3); s.spark.set((f - end - 2) / 30, 1.3);
    const wk = A.eng.walk(x); act("eng", x - 0.1, 0, z - 0.1, { ...(f < end - 8 ? wk : { fL: [-0.35, 0], fR: [0.35 + 0.1 * lunge, 0], lean: 0.18 * lunge }), face: plugged ? "grin" : u < 30 ? "stern" : "pained", facing: 1, L: [0.42 + 0.14 * lunge, 0.04], R: [0.58 + 0.16 * lunge, 0.02], bendL: 1, bendR: 1, sy: plugged ? 1 + 0.05 * Math.sin((f - end) * 1.1) : 1 });
    act("t1", -1.9, 0, z - 2.6, { face: f > pl ? "stern" : "neutral", facing: 1, look: 0.5, headTilt: 0.09 * Math.sin(f * 0.25), L: [-0.2, -0.1], R: [0.2, -0.1] }); act("t2", -0.75, 0, z - 3.1, { face: plugged ? "shock" : "neutral", facing: f > pl ? -1 : 1, headTilt: 0.12 * Math.sin(f * 0.2 + 1), R: f > pl && !plugged ? [0.5, 0.1 + 0.1 * Math.sin(f * 0.5)] : undefined });
    camera(cam, f, [[t0 - 12, [-1.9, 1.8, z + 9.4], [-1.2, 1.7, z]], [end + 10, [0.55, 1.6, z + 8.6], [0.65, 1.6, z]]]);
  } else if (id === "build") {
    // The tower stacks itself up behind him; the rotor lands on "mountain".
    tint = W.setMood("day", v3(0, 8, 4), 36); const b0 = w("engineer built"), b1 = w("a mountain in", 1), n = M.tower.length;
    M.tower.forEach((g, i) => { const q = b0 + (i * (b1 - b0 - 8)) / n; g.visible = f >= q; const k = Math.max(0.01, hit(f, q, { antic: 0, act: 3, settle: 7, over: 0.3 })); g.scale.set(1 + 0.12 * (1 - k), k, 1 + 0.12 * (1 - k)); });
    const kc = clamp((f - (b1 - 9)) / 6); M.cab.visible = kc > 0; M.cab.position.y = NY + 16 * (1 - kc) ** 2 - 0.5 * wobble(f, b1 - 3, 0.3, 4); const kr = Math.max(0.01, hit(f, b1, { antic: 0, act: 3, settle: 9, over: 0.25 })); M.rotor.visible = f >= b1; M.pa.scale.setScalar(kr); M.pb.scale.setScalar(kr); M.spin(0.6 + Math.max(0, f - b1) * 0.05);
    const ham = Math.sin(f * 0.75), done = f > b1 + 6;
    act("eng", -0.95, 0, 27, { face: done ? "grin" : ham > 0.3 ? "stern" : "grin", facing: done ? 0 : 1, R: done ? [0.6, 0.75 + 0.05 * Math.sin(f * 0.8)] : [0.55, 0.1 + 0.45 * ham], L: done ? [-0.6, 0.75] : [-0.35, -0.3], lift: done ? 0.18 * Math.abs(Math.sin((f - b1) * 0.28)) : 0, lean: done ? 0 : 0.1 - 0.08 * ham });
    act("c1", 1.25, 0, 25.6, { face: f > b1 ? "shock" : "neutral", facing: -1, headTilt: -0.15, R: f > b1 ? [0.35, 0.62] : undefined, ...(f < b1 ? {} : { crouch: 0.1 }) });
    camera(cam, f, [[t0 - 10, [-0.4, 1.7, 33.2], [-0.3, 3.4, 26], 56], [b1 + 8, [0.4, 1.5, 38], [0.3, 11.5, 10], 62]]);
  } else if (id === "knob") {
    // Deadpan: he points at the sign, then the actual grandpa leans in.
    tint = W.setMood("day", v3(0, 0, 26), 14); M.spin(f * 0.06); const z = 27, re = w("is real,", 1), kn = w("Knob."), gp = w("Grandpa's Knob.");
    P.sign.visible = true; P.sign.position.set(0.05, 0, z); s.sign.b.rotation.z = -0.05 + 0.09 * wobble(f, w("called, and"), 0.4, 8) + 0.1 * wobble(f, kn, 0.5, 8);
    act("eng", -1.5, 0, z + 0.45, { face: f < w("and this is") ? "smile" : f < gp ? "neutral" : f < kn + 8 ? "neutral" : "nervous", lid: f > re && f < re + 5 ? 1 : 0, facing: f < w("and this is") ? 1 : 0, R: f > re - 2 ? [0.6, 0.3 + 0.05 * wobble(f, re, 0.5, 6)] : [0.3, -0.35], L: [-0.36, -0.35], headTilt: sway(2) });
    const pop = clamp(hit(f, gp - 2, { antic: 3, act: 3, settle: 8, over: 0.15 }), 0, 1.2); act("gramps", lerp(3.6, 1.5, pop), 0, z + 0.5, { face: f > kn ? "grin" : "smile_closed", facing: -1, L: f > kn ? [-0.42, 0.42 + 0.04 * Math.sin(f)] : [-0.3, -0.1], R: [0.38, -0.3], lean: -0.2 * pop + 0.06 * wobble(f, gp + 4, 0.4, 8), sy: f > kn ? 1 + 0.04 * Math.abs(Math.sin((f - kn) * 0.5)) : 1 });
    camera(cam, f, [[t0 - 8, [-0.7, 1.4, z + 9.6], [-0.2, 2.0, z]], [gp + 6, [0.1, 1.35, z + 9.4], [0.03, 1.8, z]]]);
  } else if (id === "two") {
    // Two blades slam down on a scale; the crew leaves the ground each time.
    tint = W.setMood("day", v3(0, 0, 24), 16); M.g.visible = false; const z = 28, h1 = w("Two blades.") + 3, h2 = w("blades. Eight") + 4, e = w("Eight tons"), e2 = w("tons each."); P.scale.visible = true; P.scale.position.set(-0.2, 0, z);
    ([[P.b1, h1, -1.1], [P.b2, h2, 0.55]] as const).forEach(([b, h, x], i) => { const k = clamp((f - h + 7) / 7); b.visible = k > 0; b.position.set(x - 0.2, 0.62 + 7 * (1 - k * k) + 0.12 * Math.abs(wobble(f, h, 0.3, 5)), z - 0.1); b.rotation.set(-Math.PI / 2 + 0.03 * wobble(f, h, 0.4, 6), 0, 0.02 * (i ? 1 : -1)); });
    s.scale.set(clamp(0.45 * clamp((f - h1) / 4) + 0.55 * clamp((f - h2) / 4) + 0.05 * wobble(f, h2, 0.5, 8))); s.scale.d.rotation.z = 0.12 * wobble(f, h1, 0.5, 6) + 0.18 * wobble(f, e, 0.5, 10); s.scale.d.position.y = 2.15 + 0.12 * Math.abs(wobble(f, e2, 0.35, 8));
    const hop = (h: number, d: number) => { const q = (f - h - d) / 14; return q > 0 && q < 1 ? 0.75 * 4 * q * (1 - q) : 0; }; const lastHit = Math.max(hop(h1, 1), hop(h2, 1)), l2 = Math.max(hop(h1, 3), hop(h2, 3));
    s.dust.g.position.set(-0.4, 0.3, z + 0.3); s.dust.set(f >= h2 ? (f - h2) / 30 : (f - h1) / 30, 1.5);
    act("c1", -1.45, 0, z + 1.3, { face: lastHit > 0.1 ? "shock" : f > e ? "nervous" : "neutral", facing: 1, lift: lastHit, L: lastHit ? [-0.6, 0.5] : [-0.35, -0.3], R: lastHit ? [0.6, 0.5] : f > e ? [0.3, 0.52] : [0.35, -0.3], fL: [-0.2, lastHit * 0.2], fR: [0.2, -lastHit * 0.1], headTilt: sway(5) });
    act("c2", 1.8, 0, z + 0.9, { face: l2 > 0.1 ? "shock" : f > e2 ? "dazed" : "neutral", facing: -1, lift: l2, L: l2 ? [-0.6, 0.55] : [-0.35, -0.3], R: l2 ? [0.6, 0.55] : [0.35, -0.3], headTilt: sway(6) + (f > e2 ? 0.1 * Math.sin(f * 0.3) : 0) });
    camera(cam, f, [[t0 - 10, [-0.6, 3.6, z + 11], [0, 1.6, z - 1]], [e2 + 8, [0.5, 2.5, z + 8.8], [0.2, 1.6, z - 0.6]]]);
  } else if (id === "day1") {
    tint = W.setMood("dusk", v3(0, 8, 8), 36); const it = w("it worked.", 1), sp = span(f, t0, it + 12); M.spin(1 + u * 0.03 + 3.5 * sp * (u / 45)); M.A.bend(0.12); M.B.bend(0.12);
    const J = (d: number, h: number) => (f > it + d ? h * Math.abs(Math.sin((f - it - d) * 0.25)) : 0), up = (d: number, q: number): Partial<Pose> => (f > it + d ? { face: "laugh", L: [-0.5, 0.78 + 0.08 * Math.sin(f * 0.6 + q)], R: [0.5, 0.78 + 0.08 * Math.cos(f * 0.6 + q)], lift: J(d, 0.45) } : { face: "nervous", L: [-0.12, 0.05], R: [0.12, 0.05], headTilt: -0.12 });
    act("eng", 0, 0, 27.5, { ...up(0, 0), facing: 0 }); act("t1", -1.45, 0, 26.6, { ...up(4, 1), facing: 1 }); act("t2", 1.35, 0, 26.6, { ...up(6, 2), facing: -1 }); act("c1", -2.5, 0, 25.2, up(9, 3)); act("c2", 2.5, 0, 25.2, up(8, 4));
    camera(cam, f, [[t0 - 12, [0.6, 1.3, 33.6], [0.2, 6.5, 18], 62], [C.valley + 6, [-0.6, 1.4, 36], [0, 9.5, 14], 62]]);
  } else if (id === "valley") {
    // Windows light one by one, toward the windmill on the hill.
    tint = W.setMood("dusk", v3(1000, 0, -5), 24); W.sun.intensity *= 0.55; P.valley.visible = true; W.hill.visible = false; M.g.position.set(1004, 15.6, -62); M.spin(f * TURN * 0.8);
    const li = w("light made") - 5; s.valley.H.forEach((h, i) => { const q = li - 12 + i * 5; h.lit(f >= q); h.g.scale.y = 1 + 0.14 * wobble(f, q, 0.35, 6); });
    const on = f > li; act("t2", 999.2, 0, 3.4, { face: on ? "grin" : "neutral", facing: on ? 0 : 1, L: on ? [-0.5, 0.7] : undefined, R: on ? [0.5, 0.7 + 0.06 * Math.sin(f * 0.7)] : undefined, lift: on ? 0.2 * Math.abs(Math.sin((f - li) * 0.3)) : 0 }); act("gramps", 1001.1, 0, 3.0, { face: f > li + 7 ? "shock" : "neutral", facing: -1, R: f > li + 7 ? [0.4, 0.6] : undefined, headTilt: sway(4) });
    P.cow.visible = true; P.cow.position.set(1002.6, 0, 1.2); P.cow.scale.setScalar(0.9); s.cow.shock(f > li + 14); s.cow.head.rotation.z = 0.1 * Math.sin(f * 0.2);
    camera(cam, f, [[t0 - 10, [1000, 2.0, 9.6], [1000, 1.9, 0], 56], [C.why + 8, [1000.8, 4.2, 13.5], [1000.8, 5.2, -10], 58]]);
  } else if (id === "why") {
    // Same man, a giant paper clip: bend, bend, bend, SNAP.
    tint = W.setMood("day", v3(0, 20, 0), 14); M.spin(f * TURN * 0.8); M.cup.visible = true; const b1 = w("Bend a paper"), no = w("nothing happens."), kp = w("Keep bending"), sn = w("snap."), done = f >= sn;
    let a = 0; if (f >= b1) a = 0.7 * hit(f, b1, { antic: 4, act: 5, settle: 9, over: 0.1 }) * (1 - span(f, no, no + 10)); if (f >= kp) a = 0.95 * Math.sin((f - kp) * 0.62) * clamp((f - kp) / 5); if (done) a = 0;
    const cy = 0.12 + 0.02 * Math.sin(f * 0.3), hx = 0.4, ex = 0.75, k = Math.max(0, f - sn); P.clip.visible = f >= b1 - 16; const rise = span(f, b1 - 16, b1 - 4), cyy = lerp(-0.7, cy, rise);
    P.clip.position.set(ex, NY + A.op.ll * 0.55 + 0.6 * A.op.HH + cyy, 1.0); s.clip.a.rotation.z = a * 0.6; s.clip.b.rotation.z = -a * 0.6; s.clip.a.position.set(-k * 0.05 * Math.exp(-k / 6) * 6, k ? 0.02 * k : 0, 0); s.clip.b.position.set(k * 0.09, k * 0.12 - 0.006 * k * k, 0); s.clip.b.rotation.z -= k * 0.5; if (k > 24) s.clip.b.visible = false; else s.clip.b.visible = true;
    const c = Math.cos(a * 0.6), si = Math.sin(a * 0.6); s.spark.g.position.set(ex, P.clip.position.y, 1.1); s.spark.set((f - sn) / 30, 0.8);
    const shr = f < b1 - 14; act("op", ex, NY, 0.72, { ...sit, face: done ? (k < 16 ? "shock" : "nervous") : f >= kp ? (Math.sin((f - kp) * 0.62) > 0 ? "pained" : "stern") : f > no ? "neutral" : shr ? "neutral" : "smile", lid: f > no + 8 && f < no + 12 ? 1 : 0,
      L: shr ? [-0.55, 0.1 + 0.12 * Math.sin(u * 0.2)] : done ? [-hx - 0.12, cy + 0.1] : [-hx * c, cyy - hx * si], R: shr ? [0.55, 0.1 + 0.12 * Math.sin(u * 0.2)] : done ? [hx + 0.2, cy + 0.35] : [hx * c, cyy - hx * si], headTilt: shr ? 0.14 * Math.sin(u * 0.16) : done ? 0.03 * Math.sin(f * 0.5) : 0.08 * a, headDrop: done ? 0.35 * Math.exp(-k / 20) : 0, sy: 1 + 0.03 * Math.abs(a) });
    M.lamp.rotation.z = 0.06 * Math.sin(f * 0.1);
    camera(cam, f, [[t0 - 10, [-0.2, 21.6, 6.0], [0.3, 21.35, 0]], [kp, [0.7, 21.45, 4.1], [0.72, 21.35, 0.3]], [C.flex + 10, [0.8, 21.4, 3.5], [0.75, 21.4, 0.4]]]);
  } else if (id === "flex") {
    // Seen from the side: every turn the wind pushes the blades back like a fishing rod.
    tint = W.setMood("day", v3(0, 20, 0), 30); const b = w("bends the"); M.spin(0.4 + u * TURN * 1.05); const amp = lerp(0.25, 0.95, span(f, b - 8, b + 14)), ph = M.rotor.rotation.z; M.A.bend(-amp * (0.65 + 0.45 * Math.cos(ph))); M.B.bend(-amp * (0.65 - 0.45 * Math.cos(ph)));
    M.g.rotation.x = -0.012 * Math.sin(f * 0.3); act("op", 0.2, NY, 0.7, { face: f > b ? "nervous" : "neutral", look: -0.5, facing: -1, fL: [-0.35, 0], fR: [0.35, 0], L: [-0.55, 0.2 + 0.1 * Math.sin(f * 0.5)], R: [0.45, 0.45], lean: -0.08 * Math.sin(f * 0.23) });
    camera(cam, f, [[t0 - 10, [26, 23, 19], [0, 21, -2], 56], [C.root + 8, [32, 24, 6], [0, 21, -4], 52]]);
  } else if (id === "root" || id === "crew" || id === "patch") {
    // Locked to the blade root, seen from behind the rotor. The same spot tells three beats.
    tint = W.setMood("day", v3(0, 23, -4), 14); const R = NY + 1.75, zz = M.rotor.position.z, py = R + 1.35; let rot = 0;
    const g0 = w("crack is"), g1 = C.crew + 10; M.crack(id === "root" ? span(f, g0 - 4, g1) * 0.85 + 0.02 : 1); const pt = w("patch it,"), kp = w("keep spinning.");
    if (id === "root") { rot = 0.05 * Math.sin(f * 0.35); M.A.bend(-0.35 * Math.sin(f * 0.35)); M.spin(rot);
      camera(cam, f, [[t0 - 6, [-1.6, R + 3.4, zz - 9.5], [0, R + 2.6, zz]], [g0 + 26, [-0.3, R + 2.35, zz - 4.4], [0, R + 2.5, zz]]], 0.1 * Math.sin(f * 0.07));
    } else {
      P.plat.visible = true; const go = id === "patch" ? Math.max(0, f - kp) : 0; P.plat.position.set(0, py - 0.03 * go * go * 0.4, zz - 1.0); const Y = P.plat.position.y, sp = w("weak spot.", 1), slap = hit(f, pt - 6, { antic: 5, act: 2, settle: 7, over: 0.1 });
      M.spin(go * go * 0.0045); if (id === "patch") { M.patch.visible = f >= pt; const k = 1 + 0.5 * wobble(f, pt, 0.3, 5); M.patch.scale.set(k, k, 1); s.dust.g.position.set(0, R + 2.4, zz - 0.8); s.dust.set((f - pt) / 30, 0.8); }
      if (id === "crew") { // from behind, screen right = world -x
        act("c1", 1.3, Y, zz - 1.0, { face: f < sp - 4 ? "neutral" : f < sp + 10 ? "shock" : "nervous", facing: 1, look: 0.5, R: [0.52, 0.42 + 0.04 * Math.sin(f * 0.6)], L: [-0.3, -0.3], lean: 0.12, headTilt: sway(7) }); act("c2", -1.3, Y, zz - 1.0, { face: f < sp + 2 ? "stern" : "nervous", facing: -1, look: -0.5, L: [-0.2, 0.1], R: f > sp ? [0.25, 0.55] : [0.2, 0.05], lean: -0.1 + 0.05 * Math.sin(f * 0.2), headTilt: 0.1 * Math.sin(f * 0.22) });
        camera(cam, f, [[t0 - 8, [1.0, R + 2.7, zz - 10], [0, R + 2.4, zz]], [C.war + 8, [-0.4, R + 2.5, zz - 8.2], [0, R + 2.4, zz]]]);
      } else {
        const ok = f > kp - 4; act("c1", 1.3, Y, zz - 1.0, { face: ok ? "grin" : "stern", facing: ok ? 0 : 1, R: ok ? [0.35, 0.5 + 0.03 * Math.sin(f)] : [lerp(0.15, 0.62, slap), lerp(0.6, 0.35, slap)], L: ok ? [-0.32, -0.3] : [lerp(-0.2, 0.42, slap), 0.35], lean: 0.2 * slap * (ok ? 0 : 1) }); act("c2", -1.3, Y, zz - 1.0, { face: ok ? "grin" : f > pt ? "smile" : "nervous", facing: ok ? 0 : -1, L: ok ? [-0.35, 0.5] : f > pt ? [-0.5, 0.4 + 0.1 * Math.sin(f * 1.1)] : [-0.2, 0.1], headTilt: sway(8, 2) });
        camera(cam, f, [[t0 - 8, [0.6, R + 2.5, zz - 8.8], [0, R + 2.4, zz]], [pt + 8, [0.2, R + 2.4, zz - 7.8], [0, R + 2.4, zz]], [C.three + 4, [-1.5, R + 3.0, zz - 17], [0, R + 1.6, zz]]]);
      }
    }
  } else if (id === "war") {
    // The steel they need drives past, waving.
    tint = W.setMood("day", v3(0, 0, 25), 16); M.spin(1.2 + f * 0.04); const z = 25.5, tk = w("tanks."), x = lerp(-6.8, 3.3, clamp((f - t0 + 6) / (C.patch - t0 + 6))); P.tank.visible = true; P.tank.position.set(x, 0.04 * Math.abs(Math.sin(f * 0.8)), z); P.tank.rotation.z = 0.012 * Math.sin(f * 0.8); s.tank.wh.forEach((g) => (g.rotation.z = -x / 0.36)); s.tank.t.rotation.y = 0.12 * Math.sin(f * 0.07);
    act("sol", x - 0.3, 2.5 - A.sol.ll + 0.1 + P.tank.position.y, z + 0.02, { face: f > tk - 6 ? "grin" : "smile", facing: 0, R: [0.32, 0.55 + 0.05 * Math.sin(f * 0.9)], L: [-0.5, 0.45 + 0.25 * Math.sin(f * 0.5)], fL: [-0.1, 0.4], fR: [0.1, 0.4] });
    const lk = clamp(x / 2, -1, 1); act("c1", -1.1, 0, z + 2.6, { face: f > w("good steel") ? "pained" : "neutral", facing: x < -1.1 ? -1 : 1, look: lk > 0 ? 0.5 : -0.5, R: f > w("good steel") ? [0.62, 0.3 + 0.05 * Math.sin(f * 0.7)] : [0.36, -0.3], L: [-0.36, -0.3], headTilt: sway(9) }); act("c2", 1.05, 0, z + 2.7, { face: f > tk ? "nervous" : "stern", facing: x < 1.3 ? -1 : 1, L: [-0.2, 0.0], R: [0.2, 0.04], headTilt: 0.07 * Math.sin(f * 0.21) });
    camera(cam, f, [[t0 - 8, [-1.4, 1.7, z + 9.2], [-0.8, 1.7, z]], [tk + 10, [0.8, 1.6, z + 7.9], [0.3, 1.75, z]]]);
  } else if (id === "three") {
    // Sleepy sip under the clock. On "jumps" the room jumps and he does not come down with it.
    tint = W.setMood("night", v3(0, 20, 0), 14); W.moon.position.set(28, 48, -300); const j = w("tower jumps.", 1), fl = w("hits the"), dn = w("floor. Outside,"); M.spin(2 + u * TURN * (f > j ? 0.95 : 0.8)); if (f > j) M.pa.visible = false;
    const q = Math.max(0, f - j), big = f >= j ? wobble(f, j, 0.22, 16) : 0; M.g.rotation.z = 0.09 * big; M.g.position.y = 0.3 * Math.abs(wobble(f, j, 0.28, 7)); M.lamp.rotation.z = 0.06 * Math.sin(f * 0.12) + (q ? 0.9 * Math.sin(q * 0.33) * Math.exp(-q / 40) : 0); M.minute.rotation.z = -1.047 - (q ? 0.9 * q : 0);
    M.cup.visible = false; P.cup2.visible = true; const fall = minJerk(clamp((f - j) / (dn - j - 2))), ground = f >= dn - 2, ex = lerp(0.75, 0.25, fall), nod = Math.sin(u * 0.13), lift = q && !ground ? 1.25 * Math.sin(Math.PI * clamp(q / (dn - j))) : 0;
    M.stool.rotation.z = q ? -1.45 * minJerk(q / 10) : 0; M.stool.position.x = 0.75 + (q ? 0.55 * minJerk(q / 14) : 0); M.stool.position.y = q ? 0.25 * Math.exp(-q / 30) : 0;
    if (!q) act("op", ex, NY, 0.72, { ...sit, face: f > w("three in") ? "neutral" : "smile_closed", lid: nod > 0.3 ? 1 : 0, headTilt: 0.12 * nod, headDrop: 0.15 + 0.15 * nod, R: [0.28, 0.12 + 0.05 * nod], L: [-0.3, -0.35] });
    else act("op", ex, NY + M.g.position.y + (ground ? 0.28 : 0), 0.6, { face: ground ? (f > dn + 8 ? "dazed" : "pained") : "shock", crouch: 0.2, roll: ground ? 1.5 + 0.08 * wobble(f, dn - 2, 0.35, 5) : lerp(0, 1.5, fall), lift: 0, L: [-0.55, 0.5 + 0.15 * Math.sin(f * 0.9)], R: [0.6, 0.45 - 0.15 * Math.sin(f * 0.9)], fL: [-0.35, 0.1 + 0.1 * Math.sin(f)], fR: [0.4, 0.05] });
    if (q) A.op.group.position.y += lift * 0.8; if (q) A.op.group.position.x = ex + 0.8 * fall; if (ground) A.op.group.position.x = 1.05;
    s.dust.g.position.set(0.3, NY + 0.1, 0.9); s.dust.set((f - dn + 2) / 30, 0.3); M.cup.visible = q > 0; if (q) { P.cup2.visible = false; M.cup.position.set(1.2 - 0.045 * q, Math.max(0.1, 1.2 + 0.13 * q - 0.0075 * q * q), 0.9); M.cup.rotation.z = Math.min(q, 26) * 0.42; }
    M.light.intensity = q ? 14 * (0.75 + 0.25 * Math.cos(q * 0.33)) : 14;
    camera(cam, f, [[t0 - 6, [0.35, 22.5, 4.6], [0.45, 22.1, -0.6]], [j - 2, [0.45, 21.55, 5.0], [0.5, 21.4, 0]], [C.sky + 8, [0.2, 21.2, 5.6], [0.35, 21.0, 0]]]);
  } else if (id === "sky") {
    // Eight tons cross the moon, turning slowly. We fly alongside.
    tint = W.setMood("night", v3(0, 40, 40), 30); M.pa.visible = false; const p = u / (C.land - t0), x = lerp(10, -30, p), y = 34 + 26 * p - 24 * p * p, z = 26; M.spin(f * TURN); M.g.rotation.z = 0.05 * Math.sin(f * 0.35); P.loose.visible = true; const a = 0.6 + u * 0.085; P.loose.position.set(x + Math.sin(a) * 6.5, y - Math.cos(a) * 6.5, z); P.loose.rotation.set(0.25, 0.15, a); W.moon.position.set(-105, 92, -300);
    camera(cam, f, [[t0 - 10, [4, 31, 62], [6, 32, 20], 56], [C.land + 8, [-20, 30, 54], [-25, 37, 24], 54]], -0.06 + 0.12 * p);
  } else if (id === "land") {
    // A cow, a sign, and a sixty-six-foot blade arriving between them.
    tint = W.setMood("night", v3(0, 0, 25), 16); M.g.visible = false; W.moon.position.set(-40, 95, -300); const z = 24, h = w("lands seven") + 4, k = clamp((f - h + 9) / 9); P.loose.visible = f > h - 9; P.loose.position.set(lerp(9, 0.2, k), lerp(26, 12.2, k * k), z); P.loose.rotation.set(0, 0, Math.PI + 0.9 * (1 - k) + 0.07 * wobble(f, h, 0.28, 16)); s.loose.bend(0.25 * wobble(f, h, 0.3, 14));
    s.dust.g.position.set(0.2, 0, z + 0.6); s.dust.set((f - h) / 30, 2.2); P.cow.visible = true; const hop = clamp((f - h - 1) / 13); P.cow.position.set(-1.65, 0.9 * 4 * hop * (1 - hop), z + 1.6); s.cow.shock(f >= h && f < w("fifty feet")); s.cow.head.rotation.z = f < h ? 0.12 * Math.sin(f * 0.4) : 0.05 * Math.sin(f * 0.15); s.cow.head.position.y = f < h ? 0.95 + 0.06 * Math.sin(f * 0.6) : 1.12;
    const sg = w("seven hundred"), kk = hit(f, sg, { antic: 0, act: 4, settle: 9, over: 0.25 }); P.ft.visible = f >= sg; P.ft.position.set(1.65, 0, z + 1.0); P.ft.scale.setScalar(Math.max(0.01, kk)); P.ft.rotation.z = -0.06 + 0.1 * wobble(f, sg + 4, 0.4, 8);
    act("gramps", 2.6, 0, z - 1.2, { face: "shock", facing: -1, L: [-0.35, 0.6], R: [0.35, 0.6], headTilt: sway(11, 2) }); if (f < w("hundred and")) A.gramps.group.visible = false; else A.gramps.at(lerp(5.4, 2.9, span(f, w("hundred and"), w("hundred and") + 22)), 0, z - 0.6);
    camera(cam, f, [[t0 - 8, [-0.9, 1.5, z + 11.5], [-0.3, 2.6, z]], [w("feet away.") + 8, [0.3, 1.4, z + 13], [0.05, 3.6, z]]]);
  } else if (id === "other") {
    // One blade left: the whole tower whips.
    tint = W.setMood("night", v3(0, 16, 0), 28); W.moon.position.set(70, 95, -300); M.pa.visible = false; const a = 1 + u * TURN * 1.25; M.spin(a); M.B.bend(0.3); M.g.rotation.z = 0.075 * Math.sin(a + 0.4); M.lamp.rotation.z = -0.6 * Math.sin(a);
    act("op", 0.9, NY, 0.6, { face: "shock", crouch: 0.25, roll: 0.35 * Math.sin(a), L: [-0.6, 0.4 + 0.2 * Math.sin(f * 0.6)], R: [0.6, 0.4 - 0.2 * Math.sin(f * 0.6)], fL: [-0.4, 0], fR: [0.4, 0.1] });
    camera(cam, f, [[t0 - 8, [-7, 14, 44], [0, 18.5, 0], 54], [C.crawl + 10, [-3, 17.5, 33], [0, 20.5, 0], 54]]);
  } else if (id === "crawl") {
    // Crawl, reach, heave. The gear stops; so does everything else.
    tint = W.setMood("night", v3(0, 20, 0), 14); W.moon.position.set(28, 48, -300); M.pa.visible = false; const lv = w("shuts it"), st = w("it down.", 1), pl = hit(f, lv - 2, { antic: 4, act: 4, settle: 7, over: 0.08 }), slow = span(f, lv + 2, st + 10), sp = 1 - slow; const a = 1.4 + u * TURN - slow * 0.6; M.spin(a - Math.max(0, f - st) * TURN * slow); 
    const rock = sp * Math.sin(f * 0.21); M.g.rotation.z = 0.07 * rock; M.lamp.rotation.z = -0.6 * rock; M.cup.position.set(1.0 + 0.5 * rock, 0.1, 0.7); M.cup.rotation.z = 1.57 + 2 * rock; M.stool.rotation.z = -1.45; M.stool.position.set(1.4 + 0.3 * rock, 0.25, 0.3); M.lever.rotation.z = lerp(-0.5, 0.95, clamp(pl, -0.1, 1.1)); M.light.intensity = 14 * (0.8 + 0.2 * sp * Math.cos(f * 0.4));
    const reach = lv - 12, x = lerp(1.25, -1.0, span(f, t0 - 6, reach)), cr = f < reach, c2 = Math.sin(f * 0.55); const up = span(f, reach - 4, lv - 2);
    act("op", x, NY, 0.75, cr ? { face: c2 > 0 ? "pained" : "stern", facing: -1, crouch: 0.74, lean: -0.95 + 0.06 * c2, L: [-0.42 + 0.16 * c2, 0.02], R: [-0.3 - 0.16 * c2, -0.12], fL: [0.35 - 0.14 * c2, 0], fR: [0.62 + 0.14 * c2, 0], headTilt: 0.7 } : { face: f > st + 6 ? "relief_open" : f > lv ? "pained" : "stern", facing: f > st + 6 ? 0 : -1, crouch: lerp(0.5, 0.12, up), lean: lerp(-0.6, -0.12 - 0.12 * clamp(pl), up), L: [lerp(-0.42, -0.55 - 0.2 * clamp(pl), up), lerp(0.2, 0.32 - 0.25 * clamp(pl), up)], R: f > st + 6 ? [0.36, -0.3] : [-0.2, 0.2], bendL: 1, headTilt: 0.12, fL: [-0.35, 0], fR: [0.4, 0] });
    camera(cam, f, [[t0 - 6, [0.9, 21.2, 6.2], [0.8, 21.0, 0]], [reach - 14, [-1.0, 21.35, 5.6], [-1.2, 21.25, 0]], [C.nobody + 8, [-1.0, 21.3, 4.9], [-1.25, 21.3, 0]]]);
  } else if (id === "nobody") {
    // Thirty years in three seconds: the sun races, his beard arrives.
    const ov = w("over thirty"), y = span(f, w("bigger one"), w("years. Today,") + 8); tint = W.setMood("day", v3(0, 8, 12), 36); const day = 0.5 + 0.5 * Math.cos(y * 6.283 * 4); W.sun.intensity *= 0.45 + 0.55 * day; W.sun.position.set(60 * Math.cos(y * 6.283 * 4 + 1), 50, 60); W.clouds.rotation.y = -y * 1.4; void ov;
    M.pa.visible = false; M.spin(Math.PI + 0.5 + 0.06 * Math.sin(f * 0.1)); A.eng.beardLen = Math.round(y * 10) / 10; const chk = u < 26;
    act("eng", -0.75, 0, 27.5, { face: y > 0.95 ? "neutral" : chk ? "stern" : "neutral", lid: y > 0.4 ? 0.5 : 0, facing: 0, L: [-0.34, -0.3], R: [0.12, 0.05 + 0.05 * wobble(f, w("Nobody built"), 0.4, 8)], fL: [-0.2, 0], fR: [0.24, u % 12 < 6 ? 0.05 : 0], headTilt: 0.06 * Math.sin(f * 0.3), headDrop: 0.25 * y, lean: 0.1 * y });
    act("gramps", 0.95, 0, 27.2, { face: y > 0.5 ? "smile_closed" : "smile", lid: 0, facing: -1, R: [0.4, -0.2], L: [-0.4, 0.1 + 0.12 * Math.sin(f * 0.45)], headTilt: 0.1 * Math.sin(f * 0.25) });
    camera(cam, f, [[t0 - 8, [0.5, 1.5, 34.6], [0.1, 4.6, 24], 58], [C.field + 6, [0, 1.5, 33], [0, 3.3, 24], 58]]);
  } else if (id === "field") {
    tint = W.setMood("day", v3(2000, 0, -8), 34); M.g.visible = false; W.hill.visible = false; P.field.visible = true; s.field.big.g.position.set(-1.2, 0.5, 2.5); s.field.mills.forEach((r, i) => (r.rotation.z = f * 0.05 + i)); const L = w("longer than");
    act("c1", 2002.2, 0, -1.5, { face: f > L ? "shock" : "neutral", facing: -1, L: f > L ? [-0.4, 0.62] : [-0.3, -0.2], R: f > L ? [0.4, 0.62] : [0.3, -0.3], headTilt: sway(13, 2) }); act("t1", 2003.7, 0, -4, { ...A.t1.walk(f * 0.05, -1), face: f > L + 6 ? "shock" : "smile", facing: -1, R: [0.4, 0.4 + 0.1 * Math.sin(f * 0.5)] });
    camera(cam, f, [[t0 - 12, [2002.4, 1.9, 6.5], [2001.2, 2.6, -3], 56], [C.end + 4, [2003.5, 12, 15], [2000.3, 6.5, -20], 60]]);
  } else {
    // Frame 0 again, without him.
    tint = W.setMood("night", v3(0, 18, 0), 24); W.moon.position.set(-62, 66, -300); const th = w("There isn't"); M.spin(HOOK0 + (f - DURATION) * TURN * 1.3); M.A.bend(0.25); M.B.bend(0.25); M.lamp.rotation.z = 0.18 * Math.sin((f - DURATION) * 0.17); M.stool.rotation.y = f * 0.12; M.minute.rotation.z = -f * 0.12; M.cup.position.set(1.8, 0.72 + 0.04 * Math.abs(wobble(f, th, 0.4, 8)), 0.35);
    camera(cam, f, [[t0 - 14, [2.4, 22.2, 17], [0.2, 21.3, 0]], [DURATION + 6, [0.35, 21.55, 5.2], [0.35, 21.35, 0]]]);
  }
  if (W.mood === "night" && ["hook", "three", "crawl", "other", "end"].includes(id)) tint.lerp(new THREE.Color("#fff"), 0.5);
  if (["three", "crawl"].includes(id)) { cam.position.x -= Math.sin(M.g.rotation.z) * 20.5; cam.updateMatrixWorld(); } // the camera rides the swaying cabin
  W.scene.updateMatrixWorld(true);
  for (const [a, p] of show) { a.tint(tint); a.pose(cam, p); }
  if (P.cup2.visible && show[0]) { W.scene.updateMatrixWorld(true); const h = A.op.handR.getWorldPosition(new THREE.Vector3()); P.cup2.position.copy(h).add(v3(0.03, -0.08, 0.06)); }
  // passengers of the swaying cabin follow its rotation
  if (["hook", "three", "crawl", "other"].includes(id)) { const g = A.op.group, r = M.g.rotation.z, x = g.position.x, y = g.position.y; g.position.x = x * Math.cos(r) - y * Math.sin(r); g.position.y = x * Math.sin(r) + y * Math.cos(r); if (P.cup2.visible) { P.cup2.position.x += g.position.x - x; P.cup2.position.y += g.position.y - y; } }
  void hash;
}
