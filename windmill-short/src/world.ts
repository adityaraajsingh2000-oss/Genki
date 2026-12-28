// The set, built once: hilltop, the giant windmill (nacelle = the control cabin), valley, football field.
import * as THREE from "three";
import { hash } from "./anim";
import { ball, bar, box, cyl, INKC, mat, panel, text, tone, v3 } from "./kit";

export const NY = 20; // cabin floor height
export type Mood = "day" | "dusk" | "night";
const MOOD: Record<Mood, { top: string; bot: string; sun: string; sp: number; hs: string; hg: string; hp: number; tint: string; dir: [number, number, number] }> = {
  day: { top: "#3f93e0", bot: "#d5efff", sun: "#fff1d6", sp: 2.3, hs: "#dcefff", hg: "#7a6a86", hp: 1.5, tint: "#ffffff", dir: [-0.5, 0.9, 0.7] },
  dusk: { top: "#5a4a9c", bot: "#ffb978", sun: "#ffbe7a", sp: 1.9, hs: "#ffd9b8", hg: "#5c4470", hp: 1.2, tint: "#ffeede", dir: [-0.8, 0.55, 0.6] },
  night: { top: "#0f1a45", bot: "#4a5fa8", sun: "#a8c4ff", sp: 1.1, hs: "#8ea4e8", hg: "#2c2d4e", hp: 1.0, tint: "#cfd8f5", dir: [0.6, 0.8, 0.7] },
};

export function makeBlade(len = 13, chord = 1.7) {
  const root = new THREE.Group(), N = 8, segs: THREE.Group[] = [];
  cyl(root, 0.26, 0.32, 1.6, "#8f99a6", 0, 0.8, 0);
  let par: THREE.Object3D = root;
  for (let i = 0; i < N; i++) {
    const g = new THREE.Group(); g.position.y = i ? len / N : 1.4; par.add(g); segs.push(g); par = g;
    box(g, chord, len / N + 0.01, 0.26, i % 2 ? "#d8dee6" : "#cfd6df", 0.12, len / N / 2, 0, 0.035);
    const s = box(g, 0.07, len / N, 0.3, "#9aa5b2", -0.25, len / N / 2, 0, 0); s.castShadow = false;
  }
  return { g: root, bend: (a: number) => segs.forEach((s, i) => { s.rotation.x = i ? a / N : a / N / 2; }) };
}

function crackPanel(par: THREE.Object3D, z: number, flip = false) {
  // jagged crack drawn in 6 growing steps
  const steps: THREE.Mesh[] = [];
  for (let k = 1; k <= 8; k++) steps.push(panel(par, 1.5, 1.5, (g, W, H) => {
    g.lineJoin = "miter"; const pts: [number, number][] = [];
    for (let i = 0; i <= 14 * (k / 8); i++) pts.push([W * (0.06 + 0.063 * i), H * (0.5 + (i % 2 ? 0.07 : -0.07) + 0.09 * (hash(i + 3) - 0.5))]);
    const go = (w: number, c: string) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.stroke();
      for (let i = 3; i < pts.length; i += 3) { g.beginPath(); g.moveTo(...pts[i]); g.lineTo(pts[i][0] + W * 0.05, pts[i][1] + H * (i % 2 ? 0.17 : -0.17)); g.stroke(); } };
    go(26, "#e0402a"); go(13, "#1a0c14");
  }, 0.12, 0.62, z));
  if (flip) steps.forEach((s) => (s.rotation.y = Math.PI));
  return (t: number) => { const k = Math.ceil(t * 8); steps.forEach((s, i) => (s.visible = i === k - 1)); };
}

export function makeWindmill() {
  const g = new THREE.Group(), tower: THREE.Group[] = [], H = NY - 0.3, LV = 6;
  const hw = (y: number) => 2.9 - 1.5 * (y / H);
  for (let l = 0; l < LV; l++) {
    const s = new THREE.Group(), y0 = (l * H) / LV, y1 = ((l + 1) * H) / LV, a = hw(y0), b = hw(y1), C = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
    for (let i = 0; i < 4; i++) {
      const p = C[i], q = C[(i + 1) % 4], h = y1 - y0, P0 = v3(p[0] * a, 0, p[1] * a), P1 = v3(p[0] * b, h, p[1] * b), Q0 = v3(q[0] * a, 0, q[1] * a), Q1 = v3(q[0] * b, h, q[1] * b);
      bar(s, P0, P1, 0.13, "#5f6b7a", 0.03); bar(s, P0, Q1, 0.06, "#7d8998", 0.022); bar(s, Q0, P1, 0.06, "#7d8998", 0.022); bar(s, P1, Q1, 0.08, "#7d8998", 0.022);
    }
    s.position.y = y0; g.add(s); tower.push(s);
  }
  // ladder
  for (let i = 0; i < 26; i++) { const y = 0.4 + i * 0.75, l = Math.min(LV - 1, Math.floor(y / (H / LV))); box(tower[l], 0.5, 0.05, 0.05, "#aab3bd", 0, y - tower[l].position.y, hw(y) + 0.05, 0.012); }
  // ---- the cabin (cutaway: open towards +z) ----
  const cab = new THREE.Group(); cab.position.y = NY; g.add(cab);
  const W = 5.2, D = 3, R = 3.3, wall = "#c98a52", red = "#b8402e";
  box(cab, W + 0.3, 0.25, D + 0.4, "#6d4a35", 0, -0.125, 0, 0.035);
  for (let i = 0; i < 13; i++) box(cab, W / 13 - 0.015, 0.03, D, i % 3 ? "#a8794f" : "#9b6d46", -W / 2 + (i + 0.5) * (W / 13), 0.005, 0, 0);
  // back wall with a window to the rotor
  const wx = 1.35, wy = 1.75, ww = 1.7, wh = 1.5, z = -D / 2;
  const back = (x0: number, x1: number, y0: number, y1: number, c = wall) => box(cab, x1 - x0, y1 - y0, 0.14, c, (x0 + x1) / 2, (y0 + y1) / 2, z, 0);
  back(-W / 2, wx - ww / 2, 0, R); back(wx + ww / 2, W / 2, 0, R); back(wx - ww / 2, wx + ww / 2, 0, wy - wh / 2); back(wx - ww / 2, wx + ww / 2, wy + wh / 2, R);
  for (const [x, y, w, h] of [[wx, wy - wh / 2, ww + 0.2, 0.12], [wx, wy + wh / 2, ww + 0.2, 0.12], [wx - ww / 2, wy, 0.12, wh], [wx + ww / 2, wy, 0.12, wh], [wx, wy, 0.06, wh], [wx, wy, ww, 0.06]]) box(cab, w, h, 0.2, "#f0dcb4", x, y, z + 0.04);
  for (let i = 1; i < 9; i++) if (Math.abs(-W / 2 + i * 0.58 - wx) > ww / 2 + 0.12) box(cab, 0.03, R, 0.02, "#8f5c34", -W / 2 + i * 0.58, R / 2, z + 0.08, 0);
  box(cab, W, 0.7, 0.05, "#7e5a8c", 0, 0.35, z + 0.09, 0).visible = false;
  for (const s of [-1, 1]) { box(cab, 0.16, R, D + 0.1, "#a86c3c", s * (W / 2 + 0.02), R / 2, 0, 0.03); }
  box(cab, W + 0.8, 0.24, D + 0.8, red, 0, R + 0.12, 0, 0.04); box(cab, W * 0.6, 0.3, D * 0.7, red, 0, R + 0.38, 0, 0.04);
  // gear on the wall, turning with the rotor
  const gear = new THREE.Group(); gear.position.set(-0.75, 1.95, z + 0.28); cab.add(gear);
  const wheel = cyl(gear, 0.78, 0.78, 0.2, "#e0a93a", 0, 0, 0, 0.03, 28); wheel.rotation.x = Math.PI / 2;
  for (let i = 0; i < 14; i++) { const a = (i / 14) * 6.283, t = box(gear, 0.17, 0.2, 0.2, "#e0a93a", Math.cos(a) * 0.86, Math.sin(a) * 0.86, 0, 0.022); t.rotation.z = a - Math.PI / 2; }
  for (let i = 0; i < 5; i++) { const a = (i / 5) * 6.283; const h = cyl(gear, 0.16, 0.16, 0.05, "#7d5316", Math.cos(a) * 0.47, Math.sin(a) * 0.47, 0.1, 0.015); h.rotation.x = Math.PI / 2; }
  const hubc = cyl(gear, 0.17, 0.17, 0.4, "#59616e", 0, 0, 0.1); hubc.rotation.x = Math.PI / 2;
  const small = new THREE.Group(); small.position.set(-1.82, 1.38, z + 0.28); cab.add(small);
  const sw = cyl(small, 0.36, 0.36, 0.2, "#b9c2cd", 0, 0, 0, 0.025, 20); sw.rotation.x = Math.PI / 2;
  for (let i = 0; i < 7; i++) { const a = (i / 7) * 6.283, t = box(small, 0.15, 0.18, 0.2, "#b9c2cd", Math.cos(a) * 0.42, Math.sin(a) * 0.42, 0, 0.02); t.rotation.z = a - Math.PI / 2; }
  // control desk + big lever (left)
  const desk = new THREE.Group(); desk.position.set(-1.95, 0, 0.1); cab.add(desk);
  box(desk, 0.95, 0.95, 0.6, "#3f7f78", 0, 0.475, 0); const top = box(desk, 1.0, 0.1, 0.72, "#2f5f5a", 0, 1.0, 0); void top;
  for (let i = 0; i < 3; i++) panel(desk, 0.24, 0.24, (c, w, h) => { c.fillStyle = INKC; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.fillStyle = "#fff6dc"; c.beginPath(); c.arc(w / 2, h / 2, w * 0.4, 0, 7); c.fill(); c.strokeStyle = "#d63c2a"; c.lineWidth = 5; c.beginPath(); c.moveTo(w / 2, h / 2); c.lineTo(w * (0.3 + 0.2 * i), h * 0.24); c.stroke(); }, -0.29 + i * 0.29, 0.66, 0.31, 256);
  const lever = new THREE.Group(); lever.position.set(0.22, 1.05, 0.12); desk.add(lever); cyl(lever, 0.035, 0.035, 0.62, "#c9d1da", 0, 0.31, 0); ball(lever, 0.1, "#e23b2b", 0, 0.66, 0);
  box(desk, 0.34, 0.1, 0.3, "#23303a", 0.22, 1.08, 0.12);
  // clock
  const clock = new THREE.Group(); clock.position.set(0.28, 2.72, z + 0.12); cab.add(clock);
  panel(clock, 0.62, 0.62, (c, w, h) => { c.fillStyle = INKC; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.fillStyle = "#fffdf4"; c.beginPath(); c.arc(w / 2, h / 2, w * 0.42, 0, 7); c.fill(); for (let i = 0; i < 12; i++) { const a = (i * Math.PI) / 6; c.fillStyle = INKC; c.fillRect(w / 2 + Math.cos(a) * w * 0.35 - 4, h / 2 + Math.sin(a) * w * 0.35 - 4, 8, 8); } }, 0, 0, 0, 300);
  const hand = (l: number, w: number, a: number) => { const p = new THREE.Group(); p.rotation.z = -a; p.position.z = 0.02; box(p, w, l, 0.01, INKC, 0, l / 2, 0, 0); clock.add(p); return p; };
  hand(0.14, 0.035, (3.17 / 12) * 6.283); const minute = hand(0.22, 0.022, (10 / 60) * 6.283);
  // stool, crate table, cup
  const stool = new THREE.Group(); stool.position.set(0.75, 0, 0.35); cab.add(stool);
  cyl(stool, 0.3, 0.3, 0.09, "#c23c3c", 0, 0.62, 0); cyl(stool, 0.045, 0.045, 0.58, "#59616e", 0, 0.3, 0); cyl(stool, 0.24, 0.27, 0.05, "#59616e", 0, 0.03, 0);
  const crate = new THREE.Group(); crate.position.set(1.85, 0, 0.25); cab.add(crate); box(crate, 0.8, 0.72, 0.6, "#d9a05c", 0, 0.36, 0); for (const y of [0.1, 0.36, 0.62]) box(crate, 0.82, 0.05, 0.62, "#a8703a", 0, y, 0, 0);
  const cup = makeCup(); cup.position.set(1.8, 0.72, 0.35); cab.add(cup);
  // hanging lamp
  const lamp = new THREE.Group(); lamp.position.set(0.55, R, 0.25); cab.add(lamp); cyl(lamp, 0.015, 0.015, 0.42, INKC, 0, -0.21, 0, 0); cyl(lamp, 0.06, 0.27, 0.18, "#2f7a5c", 0, -0.48, 0);
  const bulb = ball(lamp, 0.09, "#fff2b8", 0, -0.6, 0, 0); bulb.material = mat("#fff2b8", { basic: true }); bulb.castShadow = false;
  const light = new THREE.PointLight(tone("#ffc98a"), 14, 9, 1.5); light.position.set(0, -0.75, 0.35); lamp.add(light);
  // ---- rotor, downwind (behind the cabin) like the real one ----
  const rotor = new THREE.Group(); rotor.position.set(0, NY + 1.75, -D / 2 - 1.5); g.add(rotor);
  const sh = cyl(cab, 0.24, 0.24, 1.4, "#59616e", 0, 1.75, -D / 2 - 0.75); sh.rotation.x = Math.PI / 2;
  const hb = cyl(rotor, 0.62, 0.62, 0.8, "#6b7686", 0, 0, 0, 0.035); hb.rotation.x = Math.PI / 2; ball(rotor, 0.45, "#e0a93a", 0, 0, -0.45);
  const A = makeBlade(), B = makeBlade(); A.g.position.y = 0.45; B.g.position.y = 0.45; const pa = new THREE.Group(), pb = new THREE.Group(); pa.add(A.g); pb.add(B.g); pb.rotation.z = Math.PI; rotor.add(pa, pb);
  const ck = new THREE.Group(); ck.position.set(0, 1.4, 0); A.g.add(ck); const crack = crackPanel(ck, -0.16, true); crack(0);
  const patch = new THREE.Group(); patch.position.set(0.12, 2.0, -0.2); A.g.add(patch);
  for (const r of [0.6, -0.6]) { const b = box(patch, 1.7, 0.46, 0.06, "#e9b98a", 0, 0, 0, 0.025); b.rotation.z = r; } patch.visible = false;
  return { g, tower, cab, rotor, A, B, pa, pb, gear, small, lever, lamp, light, cup, stool, crate, minute, crack, patch,
    spin: (a: number) => { rotor.rotation.z = a; gear.rotation.z = -a; small.rotation.z = a * 2; } };
}
export function makeCup() { const c = new THREE.Group(); cyl(c, 0.105, 0.085, 0.2, "#f4f1ea", 0, 0.1, 0, 0.018); cyl(c, 0.085, 0.085, 0.01, "#4a2a18", 0, 0.2, 0, 0); const h = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.018, 6, 14), mat("#f4f1ea")); h.position.set(0.12, 0.1, 0); c.add(h); return c; }

function tree(par: THREE.Object3D, x: number, y: number, z: number, s: number, k: number) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); cyl(g, 0.12, 0.16, 0.7, "#6b4a34", 0, 0.35, 0, 0.02, 7);
  const c = ["#2f7d55", "#3b8f58", "#2a6e5c"][k % 3]; for (let i = 0; i < 3; i++) cyl(g, 0.02, 0.95 - i * 0.25, 1.15, c, 0, 1.1 + i * 0.7, 0, 0.035, 9); par.add(g); return g;
}
export function makeHouse(k: number) {
  const g = new THREE.Group(), c = ["#d9604c", "#e8b64c", "#5d9fc7", "#e9e0cc", "#8bbf6a"][k % 5];
  box(g, 2, 1.7, 1.7, c, 0, 0.85, 0); const rf = new THREE.Mesh(new THREE.ConeGeometry(1.75, 1.2, 4), mat("#5b3d58")); rf.rotation.y = Math.PI / 4; rf.position.y = 2.3; rf.castShadow = true; g.add(rf);
  const rk = new THREE.Mesh(new THREE.ConeGeometry(1.82, 1.27, 4), new THREE.MeshBasicMaterial({ color: INKC, side: THREE.BackSide })); rf.add(rk);
  box(g, 0.3, 0.7, 0.3, "#a5523c", 0.55, 2.5, 0.2); const door = box(g, 0.4, 0.85, 0.05, "#6d4a35", 0, 0.42, 0.87, 0.015); void door;
  const off = mat("#2a3358", { basic: true }), on = mat("#ffe58a", { basic: true }), win = [-0.62, 0.62].map((x) => { const w = box(g, 0.42, 0.45, 0.05, "#2a3358", x, 1.05, 0.87, 0.025); w.material = off; return w; });
  return { g, lit: (v: boolean) => win.forEach((w) => { w.material = v ? on : off; }) };
}

export function makeWorld3D() {
  const scene = new THREE.Scene();
  const skyM = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() } }, vertexShader: "varying vec3 p; void main(){ p=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }", fragmentShader: "varying vec3 p; uniform vec3 a,b; void main(){ float t=smoothstep(-0.12,0.6,p.y); gl_FragColor=vec4(mix(b,a,t),1.);\n#include <colorspace_fragment>\n }" });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(480, 24, 24), skyM); sky.renderOrder = -10; scene.add(sky);
  scene.fog = new THREE.Fog("#ffffff", 60, 420);
  const hemi = new THREE.HemisphereLight("#fff", "#888", 1), sun = new THREE.DirectionalLight("#fff", 2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.04; scene.add(hemi, sun, sun.target);
  const moon = new THREE.Mesh(new THREE.CircleGeometry(15, 48), new THREE.MeshBasicMaterial({ color: tone("#fff6d8"), fog: false })); scene.add(moon);
  const stars = new THREE.Group(); { const n = 260, p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const a = hash(i) * 6.283, e = 0.05 + hash(i + 900) * 1.2; p.set([440 * Math.cos(a) * Math.cos(e), 440 * Math.sin(e), 440 * Math.sin(a) * Math.cos(e)], i * 3); } const G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.BufferAttribute(p, 3)); stars.add(new THREE.Points(G, new THREE.PointsMaterial({ color: "#fff", size: 2.4, sizeAttenuation: false, fog: false }))); } scene.add(stars);
  const clouds = new THREE.Group(); for (let i = 0; i < 12; i++) { const c = new THREE.Group(); for (let j = 0; j < 4; j++) { const b = new THREE.Mesh(new THREE.SphereGeometry(6 + 4 * hash(i * 7 + j), 12, 8), mat("#ffffff", { basic: true })); b.position.set(j * 7 - 10, 3 * hash(i + j * 3), 0); b.scale.y = 0.55; c.add(b); } const a = (i / 12) * 6.283 + hash(i); c.position.set(Math.cos(a) * 210, 48 + 60 * hash(i + 40), Math.sin(a) * 210); c.lookAt(0, c.position.y, 0); clouds.add(c); } scene.add(clouds);

  // ---- hilltop ----
  const hill = new THREE.Group(); scene.add(hill);
  const HR = 44, ht = (r: number) => (r < HR ? 0 : -0.02 * (r - HR) ** 1.75);
  { const G = new THREE.CircleGeometry(150, 72); const R = new THREE.RingGeometry(0.01, 150, 72, 50); void G; R.rotateX(-Math.PI / 2); const P = R.attributes.position; for (let i = 0; i < P.count; i++) P.setY(i, Math.max(-60, ht(Math.hypot(P.getX(i), P.getZ(i))))); R.computeVertexNormals(); const m = new THREE.Mesh(R, mat("#7dbb52")); m.receiveShadow = true; hill.add(m); }
  for (let i = 0; i < 70; i++) { const a = hash(i) * 6.283, r = 17 + 45 * hash(i + 50), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 5 && Math.abs(x) < 10) continue; tree(hill, x, ht(r) - 0.1, z, 1.3 + 1.3 * hash(i + 9), i); }
  for (let i = 0; i < 90; i++) { const x = (hash(i + 300) - 0.5) * 26, z = 6 + 32 * hash(i + 400); if (i % 3) { const t = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.32, 4), mat("#5f9e40")); t.position.set(x, 0.14, z); hill.add(t); } else ball(hill, 0.1 + 0.12 * hash(i), "#b9b4b0", x, 0.03, z, 0.015, 0.6); }
  for (let i = 0; i < 16; i++) { const a = (i / 16) * 6.283, r = 230 + 60 * hash(i + 77), h = new THREE.Mesh(new THREE.SphereGeometry(70 + 30 * hash(i), 20, 14), mat(i % 2 ? "#6f9f8a" : "#5f8f94")); h.position.set(Math.cos(a) * r, -62, Math.sin(a) * r); h.scale.y = 0.75 + 0.4 * hash(i + 2); hill.add(h); }

  let mood: Mood = "day";
  const setMood = (m: Mood, focus: THREE.Vector3, span = 26) => {
    mood = m; const M = MOOD[m]; skyM.uniforms.a.value.copy(tone(M.top)); skyM.uniforms.b.value.copy(tone(M.bot)); (scene.fog as THREE.Fog).color.copy(tone(M.bot));
    sun.color.copy(tone(M.sun)); sun.intensity = M.sp; hemi.color.copy(tone(M.hs)); hemi.groundColor.copy(tone(M.hg)); hemi.intensity = M.hp;
    sun.target.position.copy(focus); sun.position.copy(focus).add(v3(...M.dir).normalize().multiplyScalar(70)); const c = sun.shadow.camera; c.left = c.bottom = -span; c.right = c.top = span; c.near = 1; c.far = 160; c.updateProjectionMatrix();
    moon.visible = stars.visible = m === "night"; clouds.visible = m !== "night"; return tone(M.tint);
  };
  return { scene, hill, sky, moon, sun, clouds, setMood, get mood() { return mood; } };
}
export const signText = text;
