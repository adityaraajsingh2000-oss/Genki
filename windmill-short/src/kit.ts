// Materials + building blocks. GRAY = clay preview: every colour becomes a grey of the same lightness, no textures.
import * as THREE from "three";
import { makeCanvas } from "./anim";
export const look = { gray: true };
export const INKC = "#241726";
const lum = (c: string) => { const k = new THREE.Color(c); return 0.2126 * k.r + 0.7152 * k.g + 0.0722 * k.b; };
export const tone = (c: string) => { if (!look.gray) return new THREE.Color(c); const l = lum(c); return new THREE.Color(l, l, l); };
const cache = new Map<string, THREE.Material>();
export const mat = (c: string, o: { basic?: boolean; opacity?: number; flat?: boolean } = {}) => {
  const k = c + JSON.stringify(o); let m = cache.get(k); if (m) return m;
  const p = { color: tone(c), transparent: o.opacity !== undefined, opacity: o.opacity ?? 1, depthWrite: o.opacity === undefined };
  m = o.basic ? new THREE.MeshBasicMaterial(p) : new THREE.MeshLambertMaterial({ ...p, flatShading: o.flat });
  cache.set(k, m); return m;
};
export const inkMat = new THREE.MeshBasicMaterial({ color: INKC, side: THREE.BackSide });
export const INK_W = { v: 0.022 };
type Par = THREE.Object3D;
const fin = (m: THREE.Mesh, par: Par | null, x: number, y: number, z: number) => { m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; par?.add(m); return m; };
const hull = (m: THREE.Mesh, g: THREE.BufferGeometry) => { const h = new THREE.Mesh(g, inkMat); h.userData.ink = true; m.add(h); };
export const box = (par: Par | null, w: number, h: number, d: number, c: string, x = 0, y = 0, z = 0, ink = INK_W.v) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c)); if (ink) hull(m, new THREE.BoxGeometry(w + 2 * ink, h + 2 * ink, d + 2 * ink)); return fin(m, par, x, y, z);
};
export const cyl = (par: Par | null, r0: number, r1: number, h: number, c: string, x = 0, y = 0, z = 0, ink = INK_W.v, seg = 20) => {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat(c)); if (ink) hull(m, new THREE.CylinderGeometry(r0 + ink, r1 + ink, h + 2 * ink, seg)); return fin(m, par, x, y, z);
};
export const ball = (par: Par | null, r: number, c: string, x = 0, y = 0, z = 0, ink = INK_W.v, sy = 1) => {
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 18, 14), mat(c)); if (ink) hull(m, new THREE.SphereGeometry(r + ink, 18, 14)); m.scale.y = sy; return fin(m, par, x, y, z);
};
/** a bar between two points */
export const bar = (par: Par, a: THREE.Vector3Like, b: THREE.Vector3Like, r: number, c: string, ink = INK_W.v) => {
  const A = new THREE.Vector3(a.x, a.y, a.z), B = new THREE.Vector3(b.x, b.y, b.z), m = cyl(par, r, r, A.distanceTo(B), c, 0, 0, 0, ink, 8);
  m.position.copy(A).add(B).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.sub(A).normalize()); return m;
};
export const v3 = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
/** drawn plane (signs, dials): draw(g, w, h) on a canvas; greyed in clay mode */
export const panel = (par: Par | null, w: number, h: number, draw: (g: CanvasRenderingContext2D, W: number, H: number) => void, x = 0, y = 0, z = 0, res = 256, basic = true) => {
  const [c, g] = makeCanvas(Math.round(w * res), Math.round(h * res)); draw(g, c.width, c.height);
  if (look.gray && typeof document !== "undefined") { const d = g.getImageData(0, 0, c.width, c.height), p = d.data; for (let i = 0; i < p.length; i += 4) { const l = 0.3 * p[i] + 0.59 * p[i + 1] + 0.11 * p[i + 2]; p[i] = p[i + 1] = p[i + 2] = l; } g.putImageData(d, 0, 0); }
  const t = new THREE.CanvasTexture(c as HTMLCanvasElement); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), basic ? new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.05, side: THREE.DoubleSide }) : new THREE.MeshLambertMaterial({ map: t, side: THREE.DoubleSide }));
  m.position.set(x, y, z); par?.add(m); return m;
};
export const text = (g: CanvasRenderingContext2D, s: string, x: number, y: number, px: number, col = INKC, font = "Arial Black, DejaVu Sans, Liberation Sans, sans-serif") => { g.fillStyle = col; g.font = `900 ${px}px ${font}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(s, x, y); };
