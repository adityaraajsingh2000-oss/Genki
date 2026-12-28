// Measures the camera itself (not the picture): direction reversals and speed jumps inside every shot. Run: tools/camera_path.sh
import * as THREE from "three";
import { direct, makeStage, shotAt, DURATION } from "../src/boy/direction";
const s = makeStage(), cam = new THREE.PerspectiveCamera(50, 9 / 16), P: THREE.Vector3[] = [], D: THREE.Vector3[] = [];
for (let f = 0; f < DURATION; f++) { direct(f, s, cam); P.push(cam.position.clone()); D.push(cam.getWorldDirection(new THREE.Vector3())); }
let shakes = 0, jumps = 0; for (let f = 2; f < DURATION; f++) { if (shotAt(f) !== shotAt(f - 2)) continue; for (const A of [P, D]) { const a = A[f - 1].clone().sub(A[f - 2]), b = A[f].clone().sub(A[f - 1]); if (a.length() > 1e-3 && b.length() > 1e-3 && a.dot(b) < 0) { shakes++; console.log("reversal", f, shotAt(f)); } if (b.distanceTo(a) > 0.03) { jumps++; console.log("speed jump", f, shotAt(f), b.distanceTo(a).toFixed(3)); } } }
console.log(`camera path: ${shakes} reversals, ${jumps} speed jumps in ${DURATION} frames`);
