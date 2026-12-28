// DIRECTION: camera + acting of every shot as a pure function of the frame. Beats hang on words (BOY.at).
// Only one set is visible at a time, so every set is built around the origin.
import * as THREE from "three";
import { clamp, hash, hit, idle, lerp, minJerk, span, wobble } from "../anim";
import { Actor, type ActorOpts, type Pose, type V2 } from "../actor";
import { BOY } from "../cues";
import { makeWorld3D } from "../world";
import { makeBurst } from "../props";
import { v3 } from "../kit";
import * as K from "./props";
const { at, DURATION } = BOY, TH = K.TH; export { DURATION };

const HAIR = "#2f2220", B = "#241726";
const CAST: Record<string, ActorOpts> = {
  boy: { h: 1.42, kid: true, seed: 3, skin: "#a56c48", jacket: "#f2c230", strap: "#2f6fb5", pants: "#3b5b9a", boots: B, hat: "hair", hair: HAIR },
  dad: { h: 1.8, seed: 8, skin: "#94603f", jacket: "#4f7f6a", pants: "#4a3a3a", boots: B, hat: "hair", hair: HAIR, moustache: HAIR, buttons: "#f2dfb0" },
  a: { h: 1.72, seed: 21, skin: "#8a583a", jacket: "#d9573c", pants: "#4a4a5a", boots: B, hat: "cap", cap: "#e8e0cc", buttons: "#f2dfb0" },
  b: { h: 1.62, seed: 33, skin: "#a56c48", jacket: "#3f8fb5", pants: "#4a4a5a", boots: B, hat: "bonnet", buttons: "#fff6dc" },
  c: { h: 1.66, seed: 41, skin: "#7f5036", jacket: "#e8e0cc", strap: "#8a5f3c", pants: "#4a4a5a", boots: B, hat: "hair", hair: HAIR, build: "stout" },
  d: { h: 1.68, seed: 52, skin: "#94603f", jacket: "#8f5ac0", pants: "#3b3f52", boots: B, hat: "bonnet", buttons: "#f2c93c" },
  e: { h: 1.6, seed: 14, skin: "#8a583a", jacket: "#7d8a55", pants: "#4a4a5a", boots: B, hat: null, moustache: "#e9e6e0", beard: "#f2efe9", buttons: "#f2dfb0" },
  g: { h: 1.25, kid: true, seed: 63, skin: "#a56c48", jacket: "#e87a9a", pants: "#4a4a5a", boots: B, hat: "hair", hair: HAIR },
};
const VILLAGE = ["a", "b", "c", "d", "e", "g", "dad"] as const;

// ---- shot list: every cut sits on a word; the five beats are marked ----
const C = {
  /* 1 HOOK */ hook: 0, crowd: at("and his whole") - 2,
  /* 2 SETUP */ rain: at("It's Malawi.") - 4, corn: at("the corn") - 2, school: at("and school") - 2, out: at("So he's") - 2, library: at("But the library") - 3, read: at("He can't") - 3, page: at("And one of") - 3,
  /* 3 MOCKERY */ tell: at("He tells") - 4, junk: at("So he goes") - 3, mad: at("The boy has") - 4,
  /* 4 ESCALATION */ fan: at("He digs") - 4, parts: at("A shock") - 3, bike: at("And an old") - 3, trees: at("He cuts") - 4, tower: at("and stacks") - 2, watch: at("Now everyone") - 4, climb: at("He climbs") - 3, bulb: at("with one tiny") - 2, wind: at("The wind") - 3, blades: at("The blades turn.") - 3, faster: at("Faster.") - 2, shake: at("The whole tower") - 3, flick: at("The bulb") - 3, glow: at("it glows") - 3,
  /* 5 ANALOGY + PAYOFF */ ride: at("You see,") - 1, legs: at("your legs") - 2, light: at("and the wheel") - 2, swap: at("He just") - 3, home: at("Soon his") - 3, radios: at("and two radios.") - 2, village: at("And the village") - 4, line: at("They lined") - 3, charge: at("to charge") - 3,
};
export type ShotId = keyof typeof C; const ORDER = Object.keys(C) as ShotId[];
export const CUTS = C; export const shotAt = (f: number): ShotId => { let r: ShotId = "hook"; for (const k of ORDER) if (f >= C[k]) r = k; return r; };
const endOf = (id: ShotId) => C[ORDER[ORDER.indexOf(id) + 1]] ?? DURATION;

export function makeStage() {
  const W = makeWorld3D(); W.hill.visible = false; const S = <T extends THREE.Object3D>(o: T) => { W.scene.add(o); return o; };
  const A: Record<string, Actor> = {}; for (const k in CAST) { A[k] = new Actor({ ...CAST[k], elbowsOut: true }); S(A[k].group); }
  const land = K.makeLand(), tower = K.makeTower(), mach = K.makeMachine(), corn = Array.from({ length: 54 }, (_, i) => K.makeCorn(i)), cloud = K.makeCloud(), drop = K.makeBulb(0.5), school = K.makeSchool(), lib = K.makeLibrary(), book = K.makeBook(), page = K.makePage(), junk = K.makeJunk(), bucket = K.makeBucket(), axe = K.makeAxe(), fan = K.makeRotor(0.62), absorber = K.makeAbsorber(), pipes = K.makePipes(), bike = K.makeBike(), bulb = K.makeBulb(), home = K.makeHome(), rad = [K.makeRadio(), K.makeRadio("#3f7fc0")], notes = Array.from({ length: 6 }, () => K.makeNote()), wind = K.makeWind(), dust = makeBurst(16, "#ecd3ae"), dust2 = makeBurst(14, "#ecd3ae"), spark = makeBurst(14, "#ffe27a", true), gums = [0, 1, 2].map((i) => K.gum(6.5, i)), phones = Array.from({ length: 16 }, (_, i) => K.makePhone(["#3f7fc0", "#c9423a", "#4a4652", "#5d8f52"][i % 4])), sign = K.makeSign("CHARGING"), rot2 = K.makeRotor(0.85);
  const field = new THREE.Group(); corn.forEach((c, i) => { c.g.position.set(-3.6 + (i % 9) * 0.9 + 0.2 * hash(i), 0, -Math.floor(i / 9) * 1.15); field.add(c.g); });
  tower.top.add(mach.g); mach.g.position.set(-0.62, 1.55, -0.62);
  const P = { land: land.g, tower: tower.g, field, cloud, drop: drop.g, school: school.g, lib, book, page: page.g, junk, bucket, axe, fan, absorber, pipes, bike: bike.g, bulb: bulb.g, home: home.g, r0: rad[0], r1: rad[1], wind: wind.g, dust: dust.g, dust2: dust2.g, spark: spark.g, sign, rot2, g0: gums[0], g1: gums[1], g2: gums[2] };
  for (const k in P) S(P[k as keyof typeof P]); [...notes, ...phones].forEach(S);
  return { W, A, P, land, tower, mach, corn, drop, school, page, bike, bulb, home, notes, phones, wind, dust, dust2, spark };
}
export type Stage = ReturnType<typeof makeStage>;
const reset = (s: Stage) => {
  for (const k in s.A) { s.A[k].group.visible = false; s.A[k].group.scale.setScalar(1); }
  for (const k in s.P) { const o = s.P[k as keyof typeof s.P]; o.visible = false; o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  [...s.notes, ...s.phones].forEach((o) => { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); });
  s.land.green(false); s.tower.LV.forEach((l) => { l.visible = true; l.scale.setScalar(1); }); s.tower.top.visible = true; s.tower.top.position.y = TH; s.mach.g.visible = true; s.bulb.lit(0); s.bike.lit(0); s.bike.w1.visible = true;
};
type V3 = [number, number, number]; type Key = [f: number, pos: V3, look: V3, fov?: number];
/** each leg is one smooth bell, and a slow push in never lets the picture rest */
const camera = (cam: THREE.PerspectiveCamera, f: number, keys: Key[], o: { roll?: number; focus?: V3; blur?: number; push?: number } = {}) => {
  let i = 0; while (i < keys.length - 2 && f >= keys[i + 1][0]) i++; const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)], t = b === a ? 1 : span(f, a[0], b[0]);
  const p = v3(...a[1]).lerp(v3(...b[1]), t), l = v3(...a[2]).lerp(v3(...b[2]), t); p.sub(l).multiplyScalar(1 - (o.push ?? 0.0012) * (f - keys[0][0])).add(l);
  cam.position.copy(p); cam.up.set(Math.sin(o.roll ?? 0), Math.cos(o.roll ?? 0), 0); cam.lookAt(l); cam.fov = lerp(a[3] ?? 46, b[3] ?? a[3] ?? 46, t); cam.near = 0.1; cam.far = 1200; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  const d = v3(0, 0, 0); cam.getWorldDirection(d); cam.userData.focus = Math.max(0.4, v3(...(o.focus ?? [l.x, l.y, l.z])).sub(p).dot(d)); cam.userData.blur = o.blur ?? 1;
};

export function direct(f: number, s: Stage, cam: THREE.PerspectiveCamera) {
  const id = shotAt(f), t0 = C[id], t1 = endOf(id), u = f - t0, { W, A, P } = s; reset(s);
  let tint = new THREE.Color(1, 1, 1); const show: [Actor, Pose, THREE.Color?][] = [], held: [THREE.Object3D, string, "L" | "R" | "LR", V3][] = [];
  const act = (k: string, x: number, y: number, z: number, p: Pose, c?: THREE.Color) => { A[k].at(x, y, z).group.visible = true; show.push([A[k], p, c]); };
  const on = (...o: THREE.Object3D[]) => o.forEach((q) => { q.visible = true; }), put = (o: THREE.Object3D, x: number, y: number, z: number) => { o.visible = true; o.position.set(x, y, z); return o; };
  const w = (ph: string, k = 0) => at(ph, k), sin = Math.sin, abs = Math.abs;
  const beat = (sp: number, q = 0) => abs(sin(f * sp + q));
  /** belly laugh: rocks back and forth, one arm points at him */
  const laugh = (q: number, dir = 0, point = true): Pose => ({ face: "laugh", facing: Math.sign(dir) as -1 | 0 | 1, lean: 0.16 * sin(f * 0.34 + q), headTilt: 0.14 * sin(f * 0.34 + q + 0.6), lift: 0.07 * beat(0.34, q), sy: 1 + 0.035 * sin(f * 0.68 + q), L: point && dir < 0 ? [-0.55, 0.3 + 0.07 * sin(f * 0.68)] : [-0.16, -0.12], R: point && dir > 0 ? [0.55, 0.3 + 0.07 * sin(f * 0.68)] : [0.18, -0.14] });
  const cheer = (q: number): Pose => ({ face: "grin", L: [-0.42, 0.78 + 0.1 * sin(f * 0.55 + q)], R: [0.42, 0.78 + 0.1 * Math.cos(f * 0.55 + q)], lift: 0.4 * beat(0.27, q), headTilt: 0.1 * sin(f * 0.27 + q) });
  const gawk = (q: number, face: Pose["face"] = "shock"): Pose => ({ face, headTilt: 0.06 * sin(f * 0.17 + q), headDrop: -0.1, lean: 0.05 * sin(f * 0.13 + q), L: [-0.3, -0.2], R: [0.3, -0.2] });
  /** the crowd ring in front of the tower, looking up at it */
  const SPOT: Record<string, V2> = { a: [-1.05, 3.6], b: [1.0, 3.5], c: [1.8, 2.5], d: [-1.85, 2.5], e: [-0.35, 2.75], g: [0.15, 4.5], dad: [0.75, 2.2] };
  const crowd = (fn: (k: string, i: number) => Pose, c?: THREE.Color) => VILLAGE.forEach((k, i) => act(k, SPOT[k][0], 0, SPOT[k][1], fn(k, i), c));
  const dusk = (sp = 14, y = 4) => { const c = W.setMood("dusk", v3(0, y, 1), sp); W.sun.intensity *= 1.35; return c; }, day = (sp = 12, y = 1) => W.setMood("day", v3(0, y, 0), sp), night = (sp = 12, y = 1) => W.setMood("night", v3(0, y, 0), sp);
  const machine = (a: number, sway = 0) => { on(P.land, P.tower); s.mach.spin(a); P.tower.rotation.z = sway; };

  if (id === "hook") {
    // Tight on the boy and one dead bulb; the camera falls back and he is five metres up, next to THAT.
    tint = dusk(); machine(0.2 + 0.16 * sin(f * 0.16), 0.012 * sin(f * 0.16)); const g = w("windmill out");
    act("boy", 0.42, TH, 0.42, { face: f < 22 ? "grin" : f < g + 10 ? "smile" : "nervous", look: f > 26 ? -0.5 : 0, R: [0.27, lerp(0.42, 0.56, span(f, 0, 16)) + 0.03 * sin(f * 0.3)], L: f < g ? [-0.34, -0.05 + 0.05 * sin(f * 0.3)] : [-0.44, 0.3 + 0.05 * sin(f * 0.6)], headTilt: 0.1 * sin(f * 0.15), lean: 0.06 * sin(f * 0.16) }); on(P.bulb); held.push([P.bulb, "boy", "R", [0, 0.03, 0.05]]);
    crowd((k, i) => laugh(i, -SPOT[k][0]));
    camera(cam, f, [[-14, [0.75, TH + 1.1, 2.6], [0.46, TH + 1.0, 0.3], 44], [44, [1.5, TH + 0.9, 7.6], [0.1, TH + 0.75, 0], 48], [t1 + 10, [3.4, 3.4, 13.2], [0.1, 3.75, 0], 48]], { push: 0.0004, focus: [0.4, TH + 0.9, 0.4] });
  } else if (id === "crowd") {
    // High angle over his shoulder: everybody he knows, laughing.
    tint = dusk(); machine(0.2 + 0.1 * sin(f * 0.16)); s.mach.g.visible = false; const m = w("lost his");
    crowd((k, i) => ({ ...laugh(i * 1.3, SPOT[k][0] > 0 ? -1 : 1), ...(f > m && i % 3 === 0 ? { R: [0.24 + 0.06 * Math.cos(f * 0.5), 0.62 + 0.06 * sin(f * 0.5)] as V2, face: "smile_closed" as const } : {}) }));
    camera(cam, f, [[t0 - 10, [1.6, 4.3, 9.6], [0.1, 0.75, 3.1], 48], [t1 + 8, [-1.0, 1.7, 9.4], [0.0, 1.0, 3.2], 44]], { focus: [0, 1, 3.6], push: 0.0006 });
  } else if (id === "rain") {
    // One cloud walks in, thinks about it, gives a single drop, and leaves.
    tint = day(); on(P.land); const st = w("stopped,"), x = lerp(-2.6, 0.15, span(f, t0 - 6, st - 8)) + 4.6 * span(f, st + 2, st + 26); put(P.cloud, x, 3.2 + 0.06 * sin(f * 0.2), 0.2); P.cloud.scale.setScalar(0.72); const q = (f - st + 10) / 9; if (q > 0 && q < 1) { put(P.drop, 0.15, 2.8 - 2.55 * q * q, 0.5); P.drop.rotation.z = Math.PI; P.drop.scale.setScalar(0.8); s.drop.lit(0); }
    s.dust.g.position.set(0.15, 0.05, 0.6); s.dust.set((f - st + 1) / 30, 0.35); const lk = f < st ? -0.5 : 0.5;
    act("dad", -0.72, 0, 0, { face: f > st ? "pained" : f > st - 10 ? "shock" : "smile", facing: 1, look: lk, L: [-0.34, -0.3], R: f < st + 6 ? [0.4, 0.45 + 0.05 * sin(f * 0.5)] : [0.32, -0.2], headTilt: 0.1 * sin(f * 0.2), headDrop: f > st + 4 ? 0.3 * span(f, st + 4, st + 12) : 0 });
    act("boy", 0.78, 0, 0.35, { face: f > st ? "nervous" : "smile", facing: f > st + 6 ? 1 : -1, L: [-0.36, f < st ? 0.42 + 0.05 * sin(f * 0.55) : -0.1], R: [0.3, -0.2], headTilt: f > st ? -0.12 : 0.1 });
    camera(cam, f, [[t0 - 8, [-0.7, 0.55, 5.2], [-0.2, 1.9, 0], 50], [t1 + 8, [0.6, 0.45, 6.0], [0.1, 1.75, 0], 50]]);
  } else if (id === "corn") {
    // Tracking along the rows while each stalk gives up.
    tint = day(14); on(P.land); put(P.field, 0, 0, 0.8); const d = w("corn died,", 1); s.corn.forEach((c, i) => c.set(clamp(minJerk((f - (t0 + 1 + (i % 9) * 1.7 + Math.floor(i / 9) * 1.5)) / 12) + 0.07 * wobble(f, t0 + 13 + (i % 9) * 1.7, 0.3, 7), 0, 1.1)));
    act("boy", 0.35, 0, 1.75, { face: f > d ? "pained" : "shock", L: [-0.38, 0.18 + 0.1 * sin(f * 0.4)], R: [0.38, 0.18 - 0.1 * sin(f * 0.4)], headDrop: 0.35 * span(f, d, d + 12), headTilt: 0.12 * sin(f * 0.25) });
    camera(cam, f, [[t0 - 8, [-1.2, 0.6, 5.8], [-0.1, 0.95, 0.6], 46], [t1 + 8, [1.3, 1.2, 4.7], [0.35, 0.9, 0.8], 46]], { focus: [0.35, 0.9, 1.7] });
  } else if (id === "school" || id === "out") {
    // The fee sign grows on "eighty"; his pockets are empty; the door does the rest.
    tint = day(); on(P.land); put(P.school, 0, 0, -0.6); const e = w("eighty dollars"), po = w("doesn't have."), sl = w("he's out.", 1), Z = 1.05, k = Math.max(0.01, hit(f, e - 3, { antic: 0, act: 4, settle: 9, over: 0.3 })); s.school.fee.visible = f >= e - 3; s.school.fee.position.set(0.66, 0, 0.95); s.school.fee.scale.setScalar(k); s.school.fee.rotation.z = -0.05 + 0.08 * wobble(f, e + 2, 0.4, 8);
    const shut = clamp((f - sl + 3) / 4); s.school.door.rotation.y = lerp(-1.75, 0, shut) - 0.12 * abs(wobble(f, sl + 1, 0.4, 5)); const kick = clamp((f - sl) / 11);
    const inv = f > po - 6; s.dust.g.position.set(0.0, 0.1, Z + 1.3); s.dust.set((f - sl - 9) / 30, 0.7);
    if (id === "school") act("boy", lerp(-1.6, -0.55, span(f, t0 - 12, e - 4)), 0, Z, { ...(f < e - 6 ? A.boy.walk(f * 0.07) : {}), face: f < e ? "smile" : inv ? "nervous" : "shock", facing: f < e ? 1 : inv ? 0 : 1, L: inv ? [-0.42, -0.24 + 0.05 * wobble(f, po, 0.4, 7)] : [-0.3, 0.02], R: inv ? [0.42, -0.24 + 0.05 * wobble(f, po, 0.4, 7)] : f > e ? [0.36, 0.3] : [0.26, 0.02], headTilt: inv ? 0.16 * sin(f * 0.2) : 0.06 * sin(f * 0.3), sy: 1 + 0.05 * wobble(f, e, 0.35, 7) });
    else act("boy", -0.1, kick < 1 ? 0.75 * sin(Math.PI * kick) : 0, lerp(-0.35, Z + 1.1, kick), { face: f < sl + 12 ? "shock" : "dazed", crouch: kick < 1 ? 0.1 : 0.85, roll: kick < 1 ? 0.35 * sin(kick * 3.1) : 0, L: kick < 1 ? [-0.5, 0.5] : [-0.4, -0.42], R: kick < 1 ? [0.5, 0.5] : [0.4, -0.42], fL: kick < 1 ? [-0.3, 0.1] : [-0.34, 0], fR: kick < 1 ? [0.3, 0.12] : [0.34, 0], sy: 1 - 0.12 * wobble(f, sl + 11, 0.35, 6) });
    if (id === "school") camera(cam, f, [[t0 - 8, [-1.4, 1.5, 7.4], [-0.3, 1.6, 0], 46], [e, [0.1, 1.25, 6.3], [0.08, 1.35, 0.4], 46], [t1 + 8, [0.3, 1.0, 6.3], [0.08, 1.2, 0.9], 46]], { focus: [0, 1, Z] });
    else camera(cam, f, [[t0 - 6, [0.8, 0.7, 6.3], [0, 1.2, 0.6], 48], [t1 + 6, [0.4, 0.45, 5.9], [0.05, 0.9, 1.5], 46]], { focus: [0, 0.6, 1.9] });
  } else if (id === "library" || id === "read") {
    tint = day(8); W.sun.intensity *= 0.75; on(P.lib); const fr = w("free. He"), pi = w("the pictures.", 1), R = id === "read";
    if (!R) { // He slides in behind the table; the book lands bigger than he is.
      const kd = clamp((f - fr + 9) / 7); act("boy", lerp(-1.9, -0.05, span(f, t0 - 8, fr - 6)), 0.18, -0.35, { ...(f < fr - 8 ? A.boy.walk(f * 0.09) : {}), face: f > fr ? "grin" : "shock", facing: f > fr ? 0 : 1, look: 0.5, L: f > fr - 6 ? [-0.24, 0.12] : [-0.3, 0.3], R: f > fr - 6 ? [0.24, 0.12] : [0.36, 0.42], lift: 0.12 * abs(wobble(f, fr, 0.25, 7)) });
      put(P.book, -0.05, lerp(2.4, 0.95, kd * kd), 0.45); P.book.visible = kd > 0; P.book.scale.setScalar(1.05); P.book.rotation.set(-0.5, 0, 0.09 * wobble(f, fr - 2, 0.4, 7)); s.dust.g.position.set(-0.05, 0.66, 0.6); s.dust.set((f - fr + 2) / 30, 0.2);
      camera(cam, f, [[t0 - 8, [1.7, 2.6, 5.2], [0.1, 1.5, -0.6], 50], [t1 + 8, [0.35, 1.45, 3.7], [0, 1.25, 0], 46]], { focus: [0, 1.2, 0] });
    } else { // Only his eyes over the cover: left to right, squint; then he turns the book sideways and gets it.
      const got = f > pi - 6, rd = Math.floor(u / 7) % 3; put(P.book, 0.02 * sin(f * 0.2), 1.0 + 0.02 * sin(f * 0.3) - (got ? 0.14 * span(f, pi - 6, pi + 4) : 0), 0.32); P.book.scale.setScalar(0.92); P.book.rotation.z = -1.57 * span(f, w("so he reads"), pi - 4) + 0.05 * sin(f * 0.25);
      act("boy", 0, 0.34, -0.2, { face: got ? "grin" : f > w("much English,") ? "nervous" : "stern", look: got ? 0 : ([-0.5, 0, 0.5] as const)[rd], headTilt: got ? 0.1 * sin(f * 0.3) : 0.2 * span(f, w("read much"), w("English, so")) - 0.35 * span(f, w("so he reads"), pi - 4), L: [-0.36, 0.14], R: [0.36, 0.14], lift: got ? 0.06 * beat(0.3) : 0 });
      camera(cam, f, [[t0 - 6, [-0.8, 1.7, 3.3], [0, 1.12, 0], 42], [t1 + 6, [0.3, 1.45, 2.75], [0, 1.12, 0], 42]], { focus: [0, 1.4, 0] });
    }
  } else if (id === "page") {
    // Grey words on the left, and on the right a picture that starts to turn.
    tint = day(8, 0); on(P.page); const wm = w("a windmill. He", 1); s.page.r.rotation.z = -Math.max(0, f - wm + 6) * 0.13 - 0.3; s.page.r.scale.setScalar(1 + 0.18 * wobble(f, wm, 0.35, 8));
    camera(cam, f, [[t0 - 6, [-2.2, -1.2, 6.2], [-0.9, -0.3, 0], 46], [wm + 6, [1.1, 0.2, 3.9], [1.55, 0.35, 0], 46], [t1 + 10, [1.5, 0.45, 3.4], [1.58, 0.4, 0], 46]], { roll: -0.07 + 0.07 * span(f, t0, wm), blur: 0.7 });
  } else if (id === "tell") {
    // He holds up the picture. Half a second of silence. Then the wall of laughter.
    tint = day(); on(P.land, P.book); const g = w("They laugh.") + 2, L = f > g, bl = w("build one."); P.book.scale.setScalar(0.8);
    act("boy", 0, 0.0, 1.0, { face: L ? "nervous" : "grin", facing: 0, L: [-0.14, 0.6 + 0.03 * sin(f * 0.4)], R: [0.14, 0.6 + 0.03 * sin(f * 0.4)], lift: L ? 0 : 0.09 * beat(0.28), headDrop: 0.3 * span(f, g + 4, g + 14), headTilt: 0.08 * sin(f * 0.3) }); held.push([P.book, "boy", "LR", [0, 0.24, 0.05]]);
    (["a", "b", "c", "d", "e"] as const).forEach((k, i) => { const x = [-0.95, 0.95, 1.75, -1.8, 0.3][i], z = [-0.5, -0.5, -1.5, -1.5, -2.0][i]; act(k, x, 0, z, f > g + i * 1.5 ? laugh(i, -x) : { ...gawk(i, f > bl ? "shock" : "neutral"), lid: (f + i * 11) % 41 < 4 ? 1 : 0, facing: x > 0 ? -1 : 1 }); });
    camera(cam, f, [[t0 - 8, [1.5, 1.5, 5.0], [0.1, 1.25, 0.6], 46], [g - 2, [0.1, 1.15, 4.6], [0, 1.3, 0.6], 46], [t1 + 8, [-0.7, 0.75, 6.0], [0, 1.45, 0], 48]], { focus: [0, 1.2, 0.6], blur: 0.8 });
  } else if (id === "junk") {
    // Low through the scrap: he wades in; along the fence they have brought friends.
    tint = day(); on(P.land, P.junk); const h = w("laugh harder.", 1), jx = lerp(-1.6, 0.35, span(f, t0 - 10, h - 6));
    act("boy", jx, 0, 1.55, { ...(f < h - 8 ? A.boy.walk(f * 0.075) : {}), face: f > h ? "nervous" : "grin", facing: 1, L: [-0.3, 0.25 + 0.05 * sin(f * 0.5)], R: [0.4, 0.3 + 0.05 * sin(f * 0.5)], headTilt: 0.08 * sin(f * 0.25) });
    (["a", "d", "c", "b", "e"] as const).forEach((k, i) => act(k, -1.3 + i * 0.85, 0.45, -4.6, { ...laugh(i * 1.7, i % 2 ? -1 : 1), ...(f > h ? { sy: 1 + 0.07 * sin(f * 0.75 + i), lift: 0.2 * beat(0.36, i) } : f < h - 12 ? { face: "smile_closed" as const } : {}) }));
    camera(cam, f, [[t0 - 8, [-2.4, 0.5, 5.6], [-0.7, 1.0, 0], 46], [t1 + 10, [1.5, 1.15, 5.0], [0.3, 1.2, -0.8], 46]], { focus: [0.2, 1, 0.2], blur: 0.7 });
  } else if (id === "mad") {
    // "Gone mad": the heap shakes, and he pops out wearing a bucket, delighted.
    tint = day(); on(P.land, P.junk); const p = w("boy has") + 1, m = w("mad.") - 1, k = clamp(hit(f, p - 4, { antic: 0, act: 4, settle: 9, over: 0.25 }), 0, 1.4), y = lerp(-0.4, 0.95, k); s.dust.g.position.set(0.7, 1.2, 0.35); s.dust.set((f - p + 1) / 30, 0.8);
    act("boy", 0.7, y, 0.42, { face: f > m ? "grin" : "dazed", L: [-0.42, 0.55 + 0.08 * sin(f * 0.6)], R: [0.42, 0.55 - 0.08 * sin(f * 0.6)], headTilt: 0.16 * sin(f * 0.32) }); on(P.bucket); P.bucket.position.set(0.7 + 0.2 * sin(f * 0.32) * 0.35, y + A.boy.ll + A.boy.tl + 0.62 * A.boy.HH, 0.46); P.bucket.rotation.z = -0.16 * sin(f * 0.32) - 0.3 * wobble(f, p + 2, 0.35, 8);
    camera(cam, f, [[t0 - 6, [1.6, 1.0, 5.2], [0.7, 1.6, 0], 46], [t1 + 6, [0.6, 1.9, 3.4], [0.7, 1.75, 0], 44]], { focus: [0.7, 1.7, 0.45] });
  } else if (id === "fan" || id === "parts" || id === "bike") {
    // Scrap to treasure: one snap zoom per item, his pile grows.
    tint = day(); on(P.land, P.junk); const fa = w("tractor fan."), ab = w("shock absorber."), pp = w("Plastic pipe"), bk = w("broken bicycle.");
    if (id === "fan") { const h = hit(f, fa - 5, { antic: 5, act: 3, settle: 9, over: 0.18 }), up = clamp(h, 0, 1.2); act("boy", 0.1, 0.12, 1.5, { face: f > fa ? "grin" : "pained", L: [-0.2, lerp(-0.2, 0.62, up)], R: [0.2, lerp(-0.2, 0.62, up)], crouch: lerp(0.45, 0.02, clamp(h)), lean: 0.1 * (1 - clamp(h)) * sin(f * 0.8), lift: 0.15 * abs(wobble(f, fa + 2, 0.3, 7)) }); on(P.fan); held.push([P.fan, "boy", "LR", [0, 0.5, 0.1]]); P.fan.rotation.z = -f * 0.05 - 1.2 * span(f, fa, fa + 24); s.dust.g.position.set(0.1, 0.2, 1.7); s.dust.set((f - fa + 1) / 30, 0.7);
      camera(cam, f, [[t0 - 6, [-1.2, 2.7, 4.8], [0.1, 0.8, 1.2], 46], [t1 + 6, [0.3, 0.75, 5.3], [0.1, 1.45, 1.2], 46]], { focus: [0.1, 1.3, 1.6] }); }
    else if (id === "parts") { const two = f >= pp - 2, h = two ? hit(f, pp - 4, { antic: 2, act: 3, settle: 8, over: 0.2 }) : hit(f, ab - 9, { antic: 2, act: 3, settle: 8, over: 0.2 }), k = clamp(h, -0.1, 1.2); const spr = 1 + 0.22 * wobble(f, ab + 2, 0.22, 14);
      act("boy", 0, 0.12, 1.5, { face: two ? (f > w("the blades.") ? "smile" : "grin") : f > ab + 4 ? "dazed" : "smile", look: two ? -0.5 : 0.5, L: two ? [-0.3, lerp(-0.1, 0.3, k)] : [-0.3, -0.15], R: two ? [0.12, 0.2] : [lerp(0.2, 0.34, k), lerp(-0.1, 0.4, k)], headTilt: two ? 0.12 : 0.22 * wobble(f, ab + 2, 0.22, 14), lift: two ? 0 : 0.1 * abs(wobble(f, ab, 0.22, 12)) });
      if (!two) { on(P.absorber); P.absorber.scale.set(0.85, 0.85 * spr, 0.85); held.push([P.absorber, "boy", "R", [0.06, 0.08, 0.12]]); } else { on(P.pipes); P.pipes.scale.setScalar(0.72); P.pipes.rotation.z = lerp(1.3, 0.12, clamp(k)) + 0.05 * sin(f * 0.3); held.push([P.pipes, "boy", "L", [-0.05, 0.25, 0.1]]); }
      camera(cam, f, two ? [[pp - 6, [1.0, 1.0, 3.9], [-0.05, 1.3, 1.5], 44], [t1 + 6, [-0.7, 1.5, 3.7], [-0.05, 1.25, 1.5], 44]] : [[t0 - 6, [-0.7, 1.75, 4.4], [0.05, 1.15, 1.5], 44], [pp, [0.45, 1.2, 3.5], [0.15, 1.2, 1.5], 44]], { focus: [0, 1.2, 1.55] }); }
    else { const h = hit(f, bk - 6, { antic: 5, act: 3, settle: 9, over: 0.12 }), k = clamp(h); act("boy", -0.75, 0.05, 1.3, { face: f > bk + 6 ? "smile_closed" : f > bk - 6 ? "grin" : "pained", facing: 1, L: [0.2, -0.18], R: [0.45, -0.05 + 0.22 * k], lean: lerp(0.2, -0.12, k), bendL: 1, headTilt: 0.05 * sin(f * 0.3) }); put(P.bike, 0.35, 0.05, 1.42); P.bike.rotation.z = lerp(-0.85, 0.32, k) + 0.05 * wobble(f, bk + 3, 0.35, 8); P.bike.scale.setScalar(1.05); s.bike.spin(f * 0.12);
      const off = Math.max(0, f - bk - 5); s.bike.w2.position.set(0.52 + off * 0.045, 0.36 - Math.min(0.32, off * 0.025) + 0.1 * abs(sin(off * 0.3)) * Math.exp(-off / 10), 0); s.dust.g.position.set(0.4, 0.1, 1.5); s.dust.set((f - bk + 2) / 30, 0.6);
      camera(cam, f, [[t0 - 6, [-0.9, 0.6, 5.9], [0.0, 0.95, 1.3], 46], [t1 + 6, [1.1, 1.2, 5.6], [0.1, 0.9, 1.3], 46]], { focus: [0, 0.9, 1.4] }); }
    if (id !== "bike") s.bike.w2.position.set(0.52, 0.36, 0);
  } else if (id === "trees") {
    // Two chops, and the tree goes over the lens.
    tint = day(16, 2); on(P.land); const c1 = w("down trees,") - 2, c2 = w("trees, and") - 3, sw = f < c1 ? hit(f, c1 - 5, { antic: 4, act: 2, settle: 6, over: 0.05 }) : hit(f, c2 - 5, { antic: 4, act: 2, settle: 6, over: 0.05 }), q = Math.max(0, f - c2 - 1); [P.g0, P.g1, P.g2].forEach((g, i) => put(g, [0.62, 2.5, -2.3][i], 0, [0.4, -2, -2.4][i])); P.g0.rotation.z = -0.0052 * q * q + 0.03 * wobble(f, c1, 0.5, 5); 
    act("boy", -0.35, 0, 0.5, { face: q > 2 ? "shock" : sw > 0.6 ? "stern" : "pained", facing: 1, R: [lerp(0.05, 0.5, sw), lerp(0.7, 0.06, sw)], L: [lerp(-0.05, 0.38, sw), lerp(0.6, 0.0, sw)], lean: 0.25 * sw, bendL: 1 }); on(P.axe); held.push([P.axe, "boy", "R", [0.02, 0, 0.05]]); P.axe.rotation.z = lerp(0.6, -1.45, sw); s.spark.g.position.set(0.5, 0.75, 0.8); s.spark.set((f - (f >= c2 ? c2 : c1)) / 30, 0.45);
    camera(cam, f, [[t0 - 6, [-1.5, 0.6, 5.0], [0.05, 1.2, 0.3], 48], [t1 + 6, [-0.2, 0.7, 5.8], [0.5, 2.0, 0], 50]], { focus: [0, 1, 0.5] });
  } else if (id === "tower") {
    // The logs stack themselves; the camera climbs with them; the junk lands on top.
    tint = day(18, 4); on(P.land, P.tower); const b0 = w("stacks them"), b1 = w("sixteen feet") + 4, bt = w("tall."), n = 5; s.tower.LV.forEach((g, i) => { const q = b0 + (i * (b1 - b0)) / n; g.visible = f >= q; const k = Math.max(0.01, hit(f, q, { antic: 0, act: 3, settle: 7, over: 0.3 })); g.scale.set(1 + 0.15 * (1 - k), k, 1 + 0.15 * (1 - k)); }); const kt = clamp((f - bt + 10) / 7); s.tower.top.visible = kt > 0; s.tower.top.position.y = TH + 5 * (1 - kt) ** 2 + 0.25 * abs(wobble(f, bt - 3, 0.35, 5)); s.mach.spin(f * 0.05 + 1.5 * span(f, bt - 3, bt + 14));
    const ham = sin(f * 0.8), dn = f > bt; act("boy", -0.95, 0, 2.7, { face: dn ? "grin" : ham > 0.2 ? "stern" : "grin", facing: dn ? 0 : 1, R: dn ? [0.42, 0.72] : [0.44, 0.1 + 0.4 * ham], L: dn ? [-0.42, 0.72] : [-0.3, -0.2], lift: dn ? 0.18 * beat(0.3) : 0 }); s.dust.g.position.set(0, 0.1, 1.6); s.dust.set(((f - b0) % ((b1 - b0) / n)) / 30, f < b1 ? 0.5 : 0);
    camera(cam, f, [[t0 - 6, [-1.4, 0.7, 6.6], [-0.4, 1.0, 0.4], 50], [bt - 2, [2.2, 1.2, 10.4], [0, 3.6, 0], 52], [t1 + 8, [2.6, 1.0, 11.2], [0, 3.8, 0], 52]], { focus: [0, 2, 1], blur: 0.6 });
  } else if (id === "watch") {
    // They pour in from both sides, with folded arms and grins.
    tint = dusk(); machine(0.2 + 0.1 * sin(f * 0.14)); const fa = w("it fail.", 1); VILLAGE.forEach((k, i) => { const [x, z] = SPOT[k], a = span(f, t0 - 8 + i * 2, t0 + 24 + i * 2), sx = Math.sign(x), X = x + sx * 5 * (1 - a); act(k, X, 0, z, a < 0.96 ? { ...A[k].walk(X * 1.0, -sx), face: "smile_closed", facing: -sx as -1 | 1 } : f > fa - 4 + i ? laugh(i, -sx, i % 2 === 0) : { face: "smile_closed", facing: -sx as -1 | 1, L: [0.1, -0.14], R: [-0.1, -0.1], bendL: -1, bendR: 1, headTilt: 0.1 * sin(f * 0.25 + i) }); });
    act("boy", 0.1, 0, 1.85, { face: "nervous", L: [-0.3, -0.15], R: [0.2, 0.2 + 0.05 * sin(f * 0.6)], headTilt: 0.12 * sin(f * 0.22), look: f % 30 < 15 ? -0.5 : 0.5 });
    camera(cam, f, [[t0 - 8, [-3.4, 0.75, 9.6], [-0.3, 2.3, 1], 50], [t1 + 8, [1.0, 0.55, 9.3], [0.1, 2.1, 1], 50]], { focus: [0, 1, 3.2], blur: 0.7 });
  } else if (id === "climb") {
    // From above, looking down the ladder: the ground gets smaller.
    tint = dusk(); machine(0.2); s.mach.g.visible = false; const y = lerp(1.2, 3.1, span(f, t0 - 10, t1 + 8)) + 0.05 * sin(f * 0.7), c = sin(f * 0.55), hz = 1.62 - 0.62 * (y / TH); P.tower.rotation.z = 0.006 * sin(f * 0.5);
    act("boy", 0, y, hz + 0.15, { face: c > 0.4 ? "pained" : "stern", look: 0, L: [-0.27, 0.42 + 0.16 * c], R: [0.27, 0.42 - 0.16 * c], fL: [-0.17, 0.1 - 0.1 * c], fR: [0.17, 0.1 + 0.1 * c], lean: 0.05 * c }); crowd((k, i) => ({ ...gawk(i, "smile_closed"), facing: SPOT[k][0] > 0 ? -1 : 1 }));
    camera(cam, f, [[t0 - 6, [1.9, 4.2, 5.6], [0.05, 2.3, 1.4], 48], [t1 + 6, [1.2, 5.6, 5.2], [0.05, 3.0, 1.3], 48]], { focus: [0, 3.2, 1.3] });
  } else if (["bulb", "wind", "blades", "faster", "shake", "flick", "glow"].includes(id)) {
    // One continuous minute at the top: dead bulb, wind, blades, speed, shake, flicker, light.
    const wi = w("wind comes."), go = w("blades turn."), fs = w("Faster."), sk = w("shake."), fl = w("flickers."), gl = w("glows.") + 2, sp = (q: number) => (q < go - 14 ? 0 : q < fs ? 0.06 * minJerk((q - go + 14) / 40) + 0.02 : lerp(0.08, 0.34, span(q, fs, fs + 40)));
    let a = 0.3; for (let q = go - 14; q < f; q++) a += sp(q); const lit = f < fl - 2 ? 0 : f < gl ? (hash(Math.floor(f / 2) + 7) > 0.5 ? 0.45 : 0.05) : clamp(0.75 + 0.45 * hit(f, gl, { antic: 0, act: 3, settle: 10, over: 0.4 }), 0, 1.15), sway = 0.016 * sin(f * 0.42) * span(f, fs, sk) * (f > gl ? 0.4 : 1);
    tint = dusk(); if (["flick", "glow"].includes(id)) { W.sun.intensity *= 0.45; tint.multiplyScalar(0.8); } machine(a, sway); s.wind.g.position.set(0, id === "wind" ? 3 : TH + 1, id === "wind" ? 2 : 0.5); on(P.wind); s.wind.set(f, id === "bulb" ? 0 : id === "wind" ? clamp((f - wi + 8) / 10) : id === "glow" ? 0.3 : 0.75, 9, 7, 3);
    s.bulb.lit(lit); const gust = clamp((f - wi + 4) / 10), warm = tint.clone().lerp(new THREE.Color("#fff0c8"), clamp(lit)), bx = 0.42, X = bx * Math.cos(sway) - TH * sin(sway), hold = (id === "shake" ? 1 : 0);
    const boyP: Pose = { face: id === "bulb" ? (u < 20 ? "smile" : "nervous") : id === "wind" ? "shock" : id === "shake" ? "pained" : id === "flick" ? "shock" : f > gl ? (f > gl + 14 ? "laugh" : "shock") : "nervous", look: ["blades", "faster"].includes(id) ? -0.5 : 0, R: [0.24, lerp(0.44, f > gl ? 0.74 : 0.56, id === "bulb" ? 0 : 1) + 0.025 * sin(f * 0.4)], L: hold ? [-0.45, 0.4 + 0.06 * sin(f * 0.9)] : f > gl + 10 ? [-0.4, 0.7 + 0.08 * sin(f * 0.6)] : [-0.34, 0.02 + 0.06 * sin(f * 0.4)], lean: -0.14 * gust * (0.7 + 0.3 * sin(f * 0.5)) * (id === "glow" ? 0.3 : 1) + sway * 4, headTilt: 0.08 * sin(f * 0.3), lift: f > gl + 10 ? 0.1 * beat(0.32) : 0 };
    act("boy", X, TH, 0.42, boyP, warm); on(P.bulb); held.push([P.bulb, "boy", "R", [0, 0.03, 0.05]]);
    if (["wind", "shake", "glow"].includes(id)) crowd((k, i) => (id === "glow" ? (f > gl + 5 + i * 2 ? { ...gawk(i), L: [-0.32, 0.4], R: [0.32, 0.4], sy: 1 + 0.03 * sin(f * 0.4 + i) } : gawk(i, "nervous")) : { ...gawk(i, id === "wind" ? "nervous" : "shock"), lean: -0.13 * gust * (0.8 + 0.3 * sin(f * 0.5 + i)), R: [0.3, id === "wind" ? 0.5 : -0.1], facing: SPOT[k][0] > 0 ? -1 : 1 }), id === "glow" ? tint.clone().lerp(new THREE.Color("#ffe9b8"), 0.6 * clamp(lit)) : undefined);
    const hub: V3 = [-0.62, TH + 1.55, -0.5], wx = -0.62 + s.mach.WX, F: V3 = [bx, TH + 1, 0.42];
    if (id === "bulb") camera(cam, f, [[t0 - 6, [1.3, TH + 0.35, 3.6], [0.35, TH + 0.95, 0.3], 44], [t1 + 6, [0.8, TH + 1.12, 2.35], [0.5, TH + 1.0, 0.4], 42]], { focus: [0.6, TH + 1, 0.45] });
    else if (id === "wind") camera(cam, f, [[t0 - 6, [-3.6, 1.2, 11.5], [0, 3.6, 0.5], 50], [t1 + 6, [-1.4, 1.7, 10.6], [0, 3.9, 0.5], 50]], { focus: [0, 3, 1.5], blur: 0.7 });
    else if (id === "blades") camera(cam, f, [[t0 - 6, [-2.6, TH + 0.6, 3.3], [-0.5, TH + 1.4, -0.4], 50], [t1 + 6, [-1.3, TH + 1.9, 3.6], [-0.3, TH + 1.5, -0.4], 50]], { focus: hub });
    else if (id === "faster") { A.boy.group.visible = false; P.bulb.visible = false; show.pop(); held.pop(); camera(cam, f, [[t0 - 6, [-0.1, TH + 1.3, 2.6], [-0.1, TH + 1.55, -0.6], 46], [t1 + 6, [wx + 0.35, TH + 1.95, 1.35], [wx, TH + 1.72, -0.7], 44]], { focus: [wx, TH + 1.6, -0.75] }); }
    else if (id === "shake") camera(cam, f, [[t0 - 6, [2.6, 0.5, 7.2], [0, 3.9, 0.2], 58], [t1 + 6, [1.2, 0.7, 7.9], [0, 4.2, 0.2], 58]], { focus: [0, 4, 0.8], roll: 0.03, blur: 0.5 });
    else if (id === "flick") camera(cam, f, [[t0 - 6, [0.35, TH + 0.95, 2.5], [0.52, TH + 1.12, 0.4], 42], [t1 + 6, [0.62, TH + 1.15, 1.55], [0.58, TH + 1.17, 0.45], 42]], { focus: F });
    else camera(cam, f, [[t0 - 6, [0.7, TH + 1.15, 2.1], [0.5, TH + 1.2, 0.4], 44], [t1 + 4, [2.0, 3.6, 12.2], [0, 3.8, 0.6], 48]], { focus: [0.4, TH, 0.6], push: 0.0003, blur: 0.8 });
  } else if (id === "ride" || id === "legs" || id === "light" || id === "swap") {
    // The everyday version: his own bike at night. Then the legs come off and the wind gets the job.
    tint = night(9); W.moon.position.set(-26, 38, -120); W.moon.scale.setScalar(0.4); on(P.land); const sw = w("swapped his") + 4, wd = w("the wind. Soon", 1), Sw = id === "swap" ? clamp((f - sw) / 10) : 0, k = 1.15, bx = 0, by = 0; put(P.bike, bx, by + 0.02 * sin(f * 0.5), 0); P.bike.scale.setScalar(k); s.bike.w2.position.set(0.52, 0.36, 0); const gone = clamp((f - sw) / 8) * (1 - clamp((f - wd + 4) / 8)); const a = f * 0.2; s.bike.spin(a); s.bike.lit(id === "light" ? clamp((f - w("the light. He", 1) + 10) / 5) : id === "legs" ? 0.35 : id === "swap" ? 1 - gone : 0.8);
    P.land.position.x = 6 - (f - C.ride) * 0.05; const cr = -a * 0.5, ped = (q: number): V2 => [(-0.05 + 0.17 * sin(q)) * k, (0.36 + 0.17 * Math.cos(q)) * k], Y = 0.61, fall = clamp((f - sw) / 14), X = -0.19 * k + 0.03, pL = ped(cr), pR = ped(cr + Math.PI);
    if (Sw === 0) act("boy", X, Y, 0.3, { face: id === "ride" ? "smile" : id === "legs" ? "pained" : id === "light" ? "grin" : "smile", facing: 1, lean: 0.24, L: [0.46, -0.07], R: [0.58, -0.04], bendL: 1, bendR: -1, legs: 1.95, fL: [pL[0] - X, pL[1] - Y], fR: [pR[0] - X, pR[1] - Y], headTilt: 0.06 * sin(a), lift: 0.02 * sin(a) }, tint.clone().lerp(new THREE.Color("#fff"), 0.35));
    else { act("boy", lerp(X, -0.72, fall), Y * (1 - fall) + 0.9 * sin(Math.PI * fall) * 0.6, lerp(0.3, 1.15, fall), { face: fall < 1 ? "shock" : f > wd ? "grin" : "smile_closed", facing: 1, L: fall < 1 ? [-0.4, 0.6] : [0.06, 0.02], R: fall < 1 ? [0.4, 0.6] : f > wd ? [0.38, 0.45 + 0.05 * sin(f * 0.5)] : [-0.06, 0.04], roll: 0.5 * sin(Math.PI * fall), fL: [-0.16, 0], fR: [0.16, 0] }, tint.clone().lerp(new THREE.Color("#fff"), 0.35)); const r = Math.max(0.01, hit(f, sw + 5, { antic: 0, act: 4, settle: 9, over: 0.25 })); put(P.rot2, -0.05 * k, 1.35, 0.2); P.rot2.scale.setScalar(r); P.rot2.visible = f > sw + 5; P.rot2.rotation.z = -(f * 0.1 + 6 * span(f, wd - 6, wd + 24)); on(P.wind); s.wind.g.position.set(0, 1.4, 0.4); s.wind.set(f, 0.8 * clamp((f - wd + 8) / 8), 7, 3, 1.5); }
    if (id === "ride") camera(cam, f, [[t0 - 6, [2.8, 0.7, 5.6], [0.45, 1.05, 0], 46], [t1 + 6, [1.0, 1.1, 5.0], [0.2, 1.05, 0], 46]], { focus: [0, 1, 0.1] });
    else if (id === "legs") camera(cam, f, [[t0 - 6, [0.9, 0.35, 3.6], [0.0, 0.75, 0], 44], [t1 + 6, [-0.8, 0.55, 3.2], [-0.3, 0.7, 0], 44]], { focus: [-0.2, 0.5, 0.1] });
    else if (id === "light") camera(cam, f, [[t0 - 6, [-0.6, 1.0, 2.5], [-0.5, 0.95, 0], 44], [t1 + 6, [1.1, 1.25, 4.9], [0.7, 1.05, 0], 46]], { focus: [0.2, 1, 0.1] });
    else camera(cam, f, [[t0 - 6, [1.3, 1.2, 5.6], [0.1, 1.15, 0], 46], [t1 + 6, [-0.3, 0.8, 6.0], [0, 1.15, 0.2], 46]], { focus: [0, 1, 0.2] });
  } else if (id === "home" || id === "radios") {
    tint = night(12); W.moon.position.set(-26, 38, -120); W.moon.scale.setScalar(0.4); on(P.land); const fo = w("four lights"), tr = w("two radios."), n = Math.max(0, Math.min(4, Math.floor((f - fo + 6) / 5) + 1)), H = id === "home"; put(P.home, 0, 0, -1.2); P.home.scale.y = 1 + 0.03 * wobble(f, fo + 9, 0.3, 7); s.home.lit(H ? n : 4); const lt = tint.clone().lerp(new THREE.Color("#fff2cf"), H ? 0.18 * n : 0.7);
    if (H) { act("boy", -0.05, 0, 1.0, { face: n > 2 ? "grin" : "smile", R: [0.42, 0.45 + 0.08 * sin(f * 0.5)], L: [-0.42, n > 1 ? 0.45 : -0.1], lift: 0.1 * beat(0.28), headTilt: 0.1 * sin(f * 0.2) }, lt); act("dad", 1.2, 0, 0.6, { face: n > 1 ? "shock" : "neutral", facing: -1, L: [-0.34, n > 1 ? 0.5 : -0.2], R: [0.34, n > 1 ? 0.5 : -0.2], headTilt: 0.08 * sin(f * 0.22) }, lt); act("g", -1.15, 0, 0.7, n > 2 ? cheer(1) : gawk(1, "smile"), lt);
      camera(cam, f, [[t0 - 6, [2.4, 2.7, 8.4], [0, 1.6, -0.6], 48], [t1 + 6, [0.4, 1.3, 7.6], [0, 1.45, -0.4], 48]], { focus: [0, 1.2, 0.8], blur: 0.7 }); }
    else { [P.r0, P.r1].forEach((r, i) => { const q = tr - 4 + i * 5, k = Math.max(0.01, hit(f, q, { antic: 0, act: 3, settle: 8, over: 0.3 })); put(r, i ? 0.62 : -0.62, 0.13 * beat(0.35, i * 1.5), 1.75); r.visible = f >= q; r.scale.set(k * (1 + 0.06 * sin(f * 0.7 + i)), k * (1 - 0.06 * sin(f * 0.7 + i)), k); r.rotation.z = 0.1 * sin(f * 0.35 + i); });
      act("dad", 0, 0, 0.9, { face: "laugh", L: [-0.4, 0.3 + 0.3 * sin(f * 0.35)], R: [0.4, 0.3 - 0.3 * sin(f * 0.35)], lean: 0.16 * sin(f * 0.35), headTilt: -0.16 * sin(f * 0.35), fL: [-0.25, 0.12 * Math.max(0, sin(f * 0.35))], fR: [0.25, 0.12 * Math.max(0, -sin(f * 0.35))] }, lt); act("g", 1.35, 0, 0.6, cheer(2), lt); act("boy", -1.3, 0, 0.7, cheer(0.5), lt);
      s.notes.forEach((m, i) => { const q = (f * 0.03 + i / 6) % 1; m.visible = f > tr; m.position.set((i % 2 ? 0.85 : -0.85) + 0.25 * sin(f * 0.15 + i * 2), 0.9 + 1.5 * q, 1.7); m.scale.setScalar(0.8 * sin(Math.PI * q) + 0.01); m.rotation.z = 0.25 * sin(f * 0.2 + i); });
      camera(cam, f, [[t0 - 5, [-0.9, 0.5, 5.6], [0, 1.0, 1], 46], [t1 + 6, [0.8, 0.75, 4.8], [0, 1.1, 1], 46]], { focus: [0, 0.9, 1.4] }); }
  } else if (id === "village") {
    // The same faces as in the hook, same framing. Nobody is laughing.
    tint = dusk(10, 1); on(P.land); const q = w("laughed?") + 2; (["a", "b", "e", "c", "d"] as const).forEach((k, i) => { const x = [-0.75, 0.75, 0.0, 1.9, -1.9][i], z = [1.4, 1.3, 0.2, 0.1, 0.0][i], lk = f > q ? 1 : 0; act(k, x, 0, z, { face: f < q - 8 ? "neutral" : f < q + 6 ? "nervous" : "smile_closed", facing: lk && i % 2 ? -1 : lk ? 1 : 0, look: ([-0.5, 0.5, 0, -0.5, 0.5] as const)[i], lid: (f + i * 9) % 37 < 4 ? 1 : 0, L: [-0.2, -0.32], R: f > q ? [0.24, 0.32 + 0.12 * hit(f, q + i * 2, { antic: 3, act: 3, settle: 8 })] : [0.2, -0.32], headTilt: 0.09 * sin(f * 0.16 + i * 2), lean: 0.04 * sin(f * 0.13 + i) }); if (f > q + i * 2) { on(s.phones[i]); held.push([s.phones[i], k, "R", [0, 0.0, 0.05]]); } });
    camera(cam, f, [[t0 - 6, [-1.2, 1.5, 7.2], [-0.05, 1.25, 0.6], 44], [t1 + 6, [0.5, 1.3, 6.2], [0, 1.2, 0.8], 44]], { focus: [0, 1.4, 1.2] });
  } else {
    // The queue runs to his table. He is fourteen and he is the power company.
    tint = dusk(12, 1); on(P.land); put(P.home, -3.3, 0, -3.4); P.home.rotation.y = 0.3; s.home.lit(4); put(P.sign, -0.62, 0.0, 0.5); P.sign.scale.set(1, 1.62, 1); const ch = id === "charge", Q = ["a", "d", "c", "b", "e", "dad", "g"] as const;
    P.tower.visible = true; P.tower.position.set(4.6, 0, -9); s.mach.spin(f * 0.22); Q.forEach((k, i) => { const x = 0.62 + i * 0.3, z = 0.6 - i * 1.0; act(k, x, 0.03 * beat(0.3, i), z, { face: i % 3 === 0 ? "smile_closed" : i % 3 === 1 ? "nervous" : "smile", facing: -1, L: [-0.42, 0.22 + 0.06 * sin(f * 0.4 + i * 1.4)], R: [0.26, -0.24], headTilt: 0.09 * sin(f * 0.24 + i), lean: -0.08 + 0.06 * sin(f * 0.21 + i * 1.9) }); on(s.phones[i]); held.push([s.phones[i], k, "L", [0, 0.0, 0.05]]); });
    const ph = w("phones."), give = hit(f, ph - 5, { antic: 4, act: 3, settle: 9, over: 0.12 }); act("boy", -0.72, 0, 1.55, { face: ch ? (f > ph ? "grin" : "smile_closed") : "smile", facing: ch && f > ph - 2 ? 0 : 1, L: ch ? [-0.32, lerp(-0.1, 0.5, clamp(give))] : [-0.3, -0.12], R: [0.36, 0.2 + 0.04 * sin(f * 0.5)], headTilt: 0.1 * sin(f * 0.23), lift: 0.05 * beat(0.25), sy: 1 + 0.04 * wobble(f, ph, 0.35, 8) }, tint.clone().lerp(new THREE.Color("#fff"), 0.4));
    s.phones.slice(8, 15).forEach((p, i) => { p.visible = true; const j = 0.014 * sin(f * 1.6 + i * 2) * (f % 40 < 16 ? 1 : 0); held.push([p, "boy", "R", [-0.15 + (i % 3) * 0.14, 0.02 + Math.floor(i / 3) * 0.25 + j, 0.06 - 0.02 * (i % 2)]]); }); on(P.bulb); s.bulb.lit(ch ? 0.32 * clamp(give) : 0.05); held.push([P.bulb, "boy", "L", [0, 0.03, 0.05]]);
    if (!ch) camera(cam, f, [[t0 - 6, [3.9, 2.9, 3.6], [1.1, 0.8, -1.6], 50], [t1 + 6, [1.7, 1.7, 6.6], [0.25, 1.2, 0], 48]], { focus: [0.6, 1, 0.2], blur: 0.6 });
    else camera(cam, f, [[t0 - 6, [0.9, 1.4, 6.4], [-0.02, 1.3, 0.9], 46], [DURATION + 4, [-0.95, 1.12, 4.35], [-0.72, 1.12, 1.5], 44]], { focus: [-0.7, 1.1, 1.6] });
  }
  W.scene.updateMatrixWorld(true);
  for (const [a, p, c] of show) { a.tint(c ?? tint); a.pose(cam, p); }
  W.scene.updateMatrixWorld(true); const h = new THREE.Vector3(), h2 = new THREE.Vector3();
  for (const [o, k, side, d] of held) { const a = A[k]; a.handR.getWorldPosition(h); a.handL.getWorldPosition(h2); if (side === "L") h.copy(h2); else if (side === "LR") h.add(h2).multiplyScalar(0.5); o.position.copy(h).add(v3(...d)); }
  s.bulb.face(cam); void idle;
}
