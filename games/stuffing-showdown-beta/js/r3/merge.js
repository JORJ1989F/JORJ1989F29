// Joins many small shapes into one so the picture card draws them in one go. Produced by Jack Orville Rose Jr.
import { THREE } from './kit.js';
export function mergeGeometries(l) {
  let n = 0; for (const g of l) n += g.attributes.position.count; if (!n) return null; const P = new Float32Array(n * 3), N = new Float32Array(n * 3), U = new Float32Array(n * 2); let i = 0;
  for (const g of l) { const a = g.attributes; P.set(a.position.array, i * 3); N.set(a.normal.array, i * 3); if (a.uv) U.set(a.uv.array, i * 2); i += a.position.count; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.computeBoundingSphere(); return g;
}
