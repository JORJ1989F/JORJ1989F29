// Shared pieces: the three.js handle, clocks, noise, small helpers.
import * as THREE from '../../vendor/three.module.min.js';
export { THREE };
export const TAU = Math.PI * 2, clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
export const BASE = new URL('../../', import.meta.url).href;
export const T = { value: 0 }; // seconds, shared by every shader that moves
export const angDiff = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
export const rng = seed => { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
export const hashS = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
export const col = h => new THREE.Color(h);
// world: 100 game pixels are one metre, the middle of the floor is the origin
export const WX = x => (x - 640) * .01, WZ = y => (y - 372) * .01;
export const NET = { want: 0, got: 0 }; // files asked for and files that have arrived, for the progress bar
export async function gz(url) { NET.want++; try { return await gz1(url); } finally { NET.got++; } }
async function gz1(url) {
  const r = await fetch(BASE + url); if (!r.ok) throw new Error(url + ' ' + r.status); const b = await r.arrayBuffer(), u = new Uint8Array(b);
  if (u[0] !== 31 || u[1] !== 139) return b; // some servers unpack it on the way
  return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
// A tiling 3D noise block. r: distance to the nearest of many scattered points (fur strands, pores), g: a number that differs per point, b: soft cloud noise, a: finer cloud noise.
let N3 = null;
export function noise3() {
  if (N3) return N3; const S = 48, C = 10, R = rng(11), P = []; for (let i = 0; i < C * C * C; i++) P.push([R(), R(), R(), R()]);
  const grid = (n, r) => { const g = new Float32Array(n * n * n); for (let i = 0; i < g.length; i++) g[i] = r(); return (x, y, z) => { x *= n; y *= n; z *= n; const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), f = t => t * t * (3 - 2 * t), u = f(x - i), v = f(y - j), w = f(z - k), a = (p, q, s) => g[((p % n) + n) % n + n * (((q % n) + n) % n + n * (((s % n) + n) % n))]; return lerp(lerp(lerp(a(i, j, k), a(i + 1, j, k), u), lerp(a(i, j + 1, k), a(i + 1, j + 1, k), u), v), lerp(lerp(a(i, j, k + 1), a(i + 1, j, k + 1), u), lerp(a(i, j + 1, k + 1), a(i + 1, j + 1, k + 1), u), v), w); }; };
  const n4 = grid(4, R), n8 = grid(8, R), n16 = grid(16, R), d = new Uint8Array(S * S * S * 4);
  for (let z = 0; z < S; z++) for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const px = (x + .5) / S * C, py = (y + .5) / S * C, pz = (z + .5) / S * C, cx = Math.floor(px), cy = Math.floor(py), cz = Math.floor(pz); let m = 81, id = 0;
    for (let k = -1; k < 2; k++) for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const f = P[(cx + i + C) % C + C * ((cy + j + C) % C + C * ((cz + k + C) % C))], a = cx + i + f[0] - px, b = cy + j + f[1] - py, h = cz + k + f[2] - pz, e = a * a + b * b + h * h; if (e < m) { m = e; id = f[3]; } } m = Math.sqrt(m);
    const o = 4 * (x + S * (y + S * z)), u = (x + .5) / S, v = (y + .5) / S, w = (z + .5) / S; d[o] = clamp(m, 0, 1) * 255; d[o + 1] = id * 255; d[o + 2] = (n4(u, v, w) * .6 + n8(u, v, w) * .4) * 255; d[o + 3] = (n8(u, v, w) * .5 + n16(u, v, w) * .5) * 255;
  }
  N3 = new THREE.Data3DTexture(d, S, S, S); N3.format = THREE.RGBAFormat; N3.minFilter = THREE.LinearMipmapLinearFilter; N3.magFilter = THREE.LinearFilter; N3.wrapS = N3.wrapT = N3.wrapR = THREE.RepeatWrapping; N3.generateMipmaps = true; N3.unpackAlignment = 1; N3.needsUpdate = true; return N3;
}

/* ---------- what shapes the light: a painted card held in front of the sun, the moon or the lamps ---------- */
export const GB={cdT:{value:null},cdA:{value:new THREE.Vector4(1,0,0,0)},cdB:{value:new THREE.Vector4(0,0,1,0)},cdK:{value:new THREE.Vector4(0,0,0,0)},cdP:{value:new THREE.Vector4()},gW:{value:0}};
export const glob=s=>{Object.assign(s.uniforms,GB,{cdTm:T});return s;};
{const w=new Uint8Array([255,255,255,255]),t=new THREE.DataTexture(w,1,1);t.needsUpdate=true;GB.cdT.value=t;
THREE.Material.prototype.onBeforeCompile=function(s){if(/Standard|Physical/.test(this.type||''))glob(s);};
const C=THREE.ShaderChunk;C.lights_pars_begin+=`
uniform sampler2D cdT;uniform vec4 cdA,cdB,cdK,cdP;uniform float cdTm;
vec3 cardLight(vec3 vp){if(cdK.x<.001)return vec3(1.);vec3 w=(vp-viewMatrix[3].xyz)*mat3(viewMatrix);vec2 u=vec2(dot(w,cdA.xyz)+cdA.w,dot(w,cdB.xyz)+cdB.w),d=vec2(sin(cdTm*.9+w.x*.35+w.z*.2),cos(cdTm*.7+w.z*.4))*cdP.x+cdP.zw*cdTm;
if(cdP.y!=0.){float a=cdP.y*cdTm,c=cos(a),s=sin(a);u=mat2(c,s,-s,c)*(u-.5)+.5;}
vec3 q=textureLod(cdT,u+d,cdK.y).rgb;if(cdK.z>.5)q*=textureLod(cdT,u*.73+.31-d*1.7,cdK.y+.6).rgb*1.35;if(cdK.z>1.5)q=min(textureLod(cdT,u+vec2(cdTm*.021,cdTm*.013),cdK.y).rgb,textureLod(cdT,u*.86+.4-vec2(cdTm*.017,-cdTm*.019),cdK.y).rgb)*2.6;
#ifdef TOY
return mix(vec3(1.),q,cdK.x*.42);
#else
return mix(vec3(1.),q,cdK.x);
#endif
}
`;}
