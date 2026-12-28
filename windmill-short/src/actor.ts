// 2D card actor in the 3D world. The card faces the camera; hands and feet are IK targets, so held things are really held.
// Units: metres in the card plane, origin between the feet. HH = head height.
import * as THREE from "three";
import { makeCanvas } from "./anim";
import { look, mat, INKC, tone } from "./kit";
import { Pen, blobPts, headBlob, faceFront, hatOn, hatBehind, thickAngle, mul, SH_CLOTH, SH_SKIN, type Outfit, type Expr, type Blob } from "./toon";
export type V2 = [number, number];
export type Pose = {
  face?: Expr; look?: number; facing?: -1 | 0 | 1; lid?: number; headTilt?: number; headDrop?: number; lean?: number; roll?: number; lift?: number; crouch?: number; sx?: number; sy?: number; /** leg length multiplier (cartoon stretch, e.g. to reach pedals) */ legs?: number;
  /** hand targets relative to the chest (metres, + = screen right / up) */ L?: V2; R?: V2; bendL?: number; bendR?: number;
  /** foot targets relative to the origin */ fL?: V2; fR?: V2;
};
const LIGHT = (-120 * Math.PI) / 180;
const greyCanvas = (g: CanvasRenderingContext2D, w: number, h: number) => { if (!look.gray || typeof document === "undefined") return; const d = g.getImageData(0, 0, w, h), p = d.data; for (let i = 0; i < p.length; i += 4) { const l = 0.3 * p[i] + 0.59 * p[i + 1] + 0.11 * p[i + 2]; p[i] = p[i + 1] = p[i + 2] = l; } g.putImageData(d, 0, 0); };
const tex = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
export type ActorOpts = Outfit & { h: number; seed: number; beard?: string; badge?: string; strap?: string; /** kid proportions: 3 heads tall */ kid?: boolean; /** elbows swing outwards when a hand goes up, so arms never cross the face */ elbowsOut?: boolean };
const S = 512, HA = 118; // head texture: 512 px, head half width 118 px

export class Actor {
  group = new THREE.Group(); card = new THREE.Group(); upper = new THREE.Group(); headG = new THREE.Group();
  handL = new THREE.Group(); handR = new THREE.Group();
  private head: THREE.Mesh; private torso: THREE.Mesh; private faces = new Map<string, THREE.Texture>();
  private limbs: Record<string, [THREE.Mesh, THREE.Mesh, THREE.Mesh]> = {}; private feet: THREE.Mesh[] = [];
  private mats: THREE.MeshBasicMaterial[] = []; private shadow: THREE.Mesh;
  HH: number; tl: number; ll: number; al: number; beardLen = 0;
  constructor(public o: ActorOpts) {
    const HH = this.HH = o.h / (o.kid ? 2.95 : 3.5); this.tl = (o.kid ? 1.02 : 1.1) * HH; this.ll = (o.kid ? 0.93 : 1.4) * HH; this.al = 0.62 * HH;
    const B = headBlob(o.seed, HA), pxm = HH / (2 * B.b);
    this.head = new THREE.Mesh(new THREE.PlaneGeometry(S * pxm, S * pxm), this.bm(this.faceTex("neutral", 0, 0, 0)));
    this.head.position.set(0, HH / 2 + (300 - 256) * pxm, 0.05); // head centre is at y = 300 px
    this.head.castShadow = true;
    // torso card
    const [c, g] = makeCanvas(256, 384), p = new Pen(g), stout = o.build === "stout";
    const T: Blob = { a: stout ? 104 : 88, b: 172, nTop: 2.2, nBot: 2.6, egg: stout ? 0.17 : 0.12, asym: 0, rot: 0, noise: 0.006, seed: o.seed + 7 }, tp = blobPts(128, 192, T);
    p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), LIGHT);
    p.clip(tp, () => {
      if (o.strap) for (const s of [-1, 1]) p.band([[128 + s * 44, 0], [128 + s * 44, 210]], o.strap, 20, 4);
      if (o.strap) { g.fillStyle = o.strap; g.fillRect(0, 200, 256, 184); p.stroke([[0, 200], [256, 200]], 5); p.poly([[96, 225], [160, 225], [160, 275], [96, 275]], o.strap, 4); }
      else for (let i = 0; i < 4; i++) p.dot(128, 90 + i * 62, 7, o.buttons ?? INKC);
      if (o.belt) p.band([[0, 285], [256, 285]], o.belt, 20, 4);
      p.ell(80, 90, 12, 44, "rgba(255,255,255,0.22)", 0, 0, 360, 12);
    });
    p.inkRing(tp, 11, thickAngle(LIGHT)); greyCanvas(g, 256, 384);
    const th = 1.36 * HH * (384 / 344); this.torso = new THREE.Mesh(new THREE.PlaneGeometry((th * 256) / 384, th), this.bm(tex(c as HTMLCanvasElement)));
    this.torso.position.set(0, th / 2 - 0.14 * HH, 0); this.torso.castShadow = true;
    // limbs
    const lm = (col: string) => { const m = new THREE.MeshBasicMaterial({ color: tone(col) }); this.mats.push(m); m.userData.base = m.color.clone(); return m; };
    const ink = lm(INKC), r = 0.032 * HH;
    const limb = (n: string, par: THREE.Object3D, z: number) => {
      const G = new THREE.CylinderGeometry(r, r, 1, 8), a = new THREE.Mesh(G, ink), b = new THREE.Mesh(G, ink), j = new THREE.Mesh(new THREE.SphereGeometry(r, 8, 6), ink);
      for (const m of [a, b, j]) { m.castShadow = true; m.position.z = z; par.add(m); } this.limbs[n] = [a, b, j];
    };
    limb("fL", this.card, -0.02); limb("fR", this.card, -0.02); limb("L", this.upper, 0.09); limb("R", this.upper, 0.09);
    for (const s of [-1, 1]) { const f = new THREE.Mesh(new THREE.CapsuleGeometry(r * 1.45, 0.17 * HH, 4, 8), ink); f.rotation.z = Math.PI / 2; f.userData.s = s; f.castShadow = true; this.card.add(f); this.feet.push(f); }
    for (const h of [this.handL, this.handR]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.085 * HH, 12, 10), ink); m.castShadow = true; h.add(m); this.upper.add(h); }
    this.headG.add(this.head); this.upper.add(this.torso, this.headG); this.card.add(this.upper); this.group.add(this.card);
    this.shadow = new THREE.Mesh(new THREE.CircleGeometry(0.5 * HH, 24), mat("#1a1024", { basic: true, opacity: 0.35 })); this.shadow.rotation.x = -Math.PI / 2; this.shadow.position.y = 0.015; this.shadow.scale.y = 0.45; this.group.add(this.shadow);
  }
  private bm(t: THREE.Texture) { const m = new THREE.MeshBasicMaterial({ map: t, alphaTest: 0.4, side: THREE.DoubleSide }); m.userData.base = new THREE.Color(1, 1, 1); this.mats.push(m); return m; }
  private faceTex(e: Expr, lk: number, facing: number, lid: number) {
    const k = `${e}|${lk}|${facing}|${lid}|${this.beardLen}`; let t = this.faces.get(k); if (t) return t;
    const o = this.o, [c, g] = makeCanvas(S, S), p = new Pen(g), H = headBlob(o.seed, HA, facing), W = 2 * HA, th = thickAngle(LIGHT), ow = 0.05 * W, skin = o.skin ?? "#fdf8f2";
    hatBehind(p, o, H, 256, 300, LIGHT, th, ow, false);
    const hp = blobPts(256, 300, H); p.shadedFill(hp, skin, mul(skin, SH_SKIN), LIGHT, HA); p.inkRing(hp, ow, th);
    g.fillStyle = o.skin ? "rgba(255,235,210,0.45)" : "rgba(255,255,255,0.9)"; g.beginPath(); g.ellipse(186, 236, 20, 9, -0.7, 0, 7); g.fill();
    if (o.beard || this.beardLen) { const col = o.beard ?? "#6b4a30", L = 24 + 110 * this.beardLen, bp: V2[] = [[150, 326], [170, 372 + L * 0.35], [214, 400 + L * 0.8], [256, 404 + L], [298, 400 + L * 0.8], [342, 372 + L * 0.35], [362, 326], [336, 352], [300, 368], [256, 364], [212, 368], [176, 352]]; p.poly(bp, col, 8); }
    hatOn(p, o, hp, H, 256, 300, LIGHT, o.seed, facing, false, null);
    faceFront(p, 256, 300, W, e, facing, lk, lid, !!o.hat && !["hair", "cap", "bonnet"].includes(o.hat), skin, o.moustache, o.build === "stout");
    greyCanvas(g, S, S); t = tex(c as HTMLCanvasElement); this.faces.set(k, t); return t;
  }
  tint(c: THREE.Color) { for (const m of this.mats) m.color.copy(m.userData.base).multiply(c); }
  at(x: number, y: number, z: number) { this.group.position.set(x, y, z); return this; }
  private seg(m: THREE.Mesh, a: V2, b: V2) { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1e-4; m.position.x = (a[0] + b[0]) / 2; m.position.y = (a[1] + b[1]) / 2; m.scale.y = l; m.rotation.z = Math.atan2(dy, dx) - Math.PI / 2; }
  private ik(n: string, a: V2, t: V2, l: number, bend: number): V2 {
    let dx = t[0] - a[0], dy = t[1] - a[1], d = Math.hypot(dx, dy) || 1e-4; const mx = 2 * l * 0.999; if (d > mx) { dx *= mx / d; dy *= mx / d; d = mx; }
    const e: V2 = [a[0] + dx, a[1] + dy], h = Math.sqrt(Math.max(0, l * l - (d * d) / 4)) * bend, k: V2 = [a[0] + dx / 2 - (dy / d) * h, a[1] + dy / 2 + (dx / d) * h];
    const [A, B, J] = this.limbs[n]; this.seg(A, a, k); this.seg(B, k, e); J.position.x = k[0]; J.position.y = k[1]; return e;
  }
  /** reachable hand distance from the shoulder */ get reach() { return 2 * this.al; }
  pose(cam: THREE.Camera, p: Pose = {}) {
    const HH = this.HH, w = this.group.getWorldPosition(new THREE.Vector3()), c = cam.getWorldPosition(new THREE.Vector3());
    this.group.rotation.y = Math.atan2(c.x - w.x, c.z - w.z);
    const hip = this.ll - (p.crouch ?? 0) * this.ll * 0.8;
    this.card.position.y = p.lift ?? 0; this.card.rotation.z = p.roll ?? 0; this.card.scale.set(p.sx ?? 1, p.sy ?? 1, 1); this.shadow.scale.set(1 / (1 + (p.lift ?? 0)), 0.45 / (1 + (p.lift ?? 0)), 1);
    this.upper.position.y = hip; this.upper.rotation.z = -(p.lean ?? 0);
    this.headG.position.y = this.tl - 0.1 * HH - (p.headDrop ?? 0) * 0.35 * HH; this.headG.rotation.z = -(p.headTilt ?? 0);
    const m = this.head.material as THREE.MeshBasicMaterial, t = this.faceTex(p.face ?? "neutral", Math.round((p.look ?? 0) * 2) / 2, p.facing ?? 0, p.lid ?? 0); if (m.map !== t) m.map = t;
    const sh = 0.27 * HH, sy = this.tl - 0.28 * HH, D: V2 = [0.42 * HH, -0.95 * HH];
    const hl = p.L ?? [-D[0], sy + D[1] - 0.6 * HH], hr = p.R ?? [D[0], sy + D[1] - 0.6 * HH]; void 0;
    const cy = 0.6 * HH; // chest reference height above the hips
    const L: V2 = p.L ? [p.L[0], p.L[1] + cy] : [-D[0], sy + D[1]], R: V2 = p.R ? [p.R[0], p.R[1] + cy] : [D[0], sy + D[1]]; void hl; void hr;
    const out = (t: V2) => { if (!this.o.elbowsOut) return 1; const dy = (t[1] - sy) / (Math.hypot(t[0], t[1] - sy) || 1), q = Math.max(0, Math.min(1, (dy + 0.95) / 0.45)); return 1 - 2 * q * q * (3 - 2 * q); };
    const eL = this.ik("L", [-sh, sy], L, this.al, p.bendL ?? -out(L)), eR = this.ik("R", [sh, sy], R, this.al, p.bendR ?? out(R));
    this.handL.position.set(eL[0], eL[1], 0.11); this.handR.position.set(eR[0], eR[1], 0.11);
    const fl = p.fL ?? [-0.2 * HH, 0], fr = p.fR ?? [0.2 * HH, 0], ft = 0.045 * HH;
    const a = this.ik("fL", [-0.14 * HH, hip], [fl[0], fl[1] + ft], (this.ll / 2) * (p.legs ?? 1), p.legs ? 1 : -1), b = this.ik("fR", [0.14 * HH, hip], [fr[0], fr[1] + ft], (this.ll / 2) * (p.legs ?? 1), 1);
    [a, b].forEach((e, i) => { const f = this.feet[i]; f.position.set(e[0] + f.userData.s * 0.06 * HH, e[1], 0); });
  }
  /** walk cycle feet: phase from distance travelled, stride in metres */
  walk(dist: number, dir = 1): Partial<Pose> {
    const st = 0.95 * this.HH, ph = ((dist / (2 * st)) % 1 + 1) % 1, ft = (q: number): V2 => { const u = (q % 1 + 1) % 1; return u < 0.5 ? [dir * st * (0.5 - 2 * u), 0] : [dir * st * (2 * u - 1.5), 0.3 * this.HH * Math.sin((u - 0.5) * 2 * Math.PI)]; };
    return { fL: ft(ph), fR: ft(ph + 0.5), crouch: 0.1 + 0.04 * Math.cos(4 * Math.PI * ph), lift: 0, lean: 0.06 * dir + 0.03 * Math.sin(2 * Math.PI * ph) };
  }
}
