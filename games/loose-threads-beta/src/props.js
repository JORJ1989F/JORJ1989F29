/* Loose Threads Beta: everything that can be broken, lifted or thrown, and what tears across the street.
   Produced by Jack Orville Rose Jr. */
import { THREE, B, mat, glow, TAU } from '../gfx/kit.js';
const PI = Math.PI, T = (n, o = {}) => mat(n, Object.assign({ snow: 0, wet: 0, wear: .18 }, o));
let M = null;
const mats = () => M || (M = { wood: T('planks', { uv: 2 }), felt: T('plain', { rough: .9, bump: 'linen', ns: .8, uv: .4 }), paint: T('plain', { rough: .42, bump: 'plaster', ns: .2, uv: .8 }), metal: T('plain', { rough: .34, metal: .9, bump: 'plaster', ns: .2, uv: .8 }), lit: glow(1.6) });
const cache = new Map();
function make(key, f) {
  let p = cache.get(key);
  if (!p) { const b = new B(); f(b, mats()); p = b.proto().parts; cache.set(key, p); }
  const g = new THREE.Group(); for (const q of p) { const m = new THREE.Mesh(q.geo, q.mat); m.castShadow = !q.mat.isMeshBasicMaterial; m.receiveShadow = true; g.add(m); } return g;
}
const AWN = ['#c0453a', '#2f8a6a', '#d89a2a', '#6a4a9a', '#2f66a8', '#c84a7a', '#3a8ad0'];
const F = {
  crate(b, m) { b.box(m.wood, .82, .82, .82, 0, 0, 0, { c: '#d8a05a' }); for (const y of [.02, .72]) b.box(m.wood, .87, .1, .87, 0, y, 0, { c: '#8a5a30' }); for (const s of [-1, 1]) { b.box(m.wood, .09, 1.0, .04, 0, -.09, s * .43, { c: '#8a5a30', rz: .75 * s }); b.box(m.wood, .04, .82, .09, s * .42, 0, .36, { c: '#8a5a30' }); } },
  barrel(b, m) { b.lathe(m.paint, [[0, 0], [.33, 0], [.43, .3], [.43, .6], [.33, .92], [0, .92]], 0, 0, 0, { c: '#c0453a', seg: 20 }); for (const [y, r] of [[.14, .385], [.46, .44], [.76, .385]]) b.tor(m.metal, r, .025, 0, y, 0, { rx: PI / 2, c: '#55585f' }); },
  pot(b, m, p) { b.cyl(m.paint, .3, .2, .46, 0, 0, 0, { c: '#c87048', seg: 16 }); b.tor(m.paint, .3, .04, 0, .46, 0, { rx: PI / 2, c: '#a85a38' }); for (let i = 0; i < 7; i++) b.sph(m.felt, .15, Math.cos(i * 2.4) * .16, .58 + (i % 3) * .08, Math.sin(i * 2.4) * .16, { c: '#4a8a4a', seg: 9 }); for (let i = 0; i < 4; i++) b.sph(m.felt, .07, Math.cos(i * 1.7) * .2, .76 + (i % 2) * .08, Math.sin(i * 1.7) * .2, { c: ['#ff8ab0', '#ffd24a', '#b08aff'][p % 3], seg: 8 }); },
  bin(b, m) { b.cyl(m.metal, .36, .31, .8, 0, 0, 0, { c: '#7a9a8a', seg: 20 }); b.cyl(m.metal, .41, .41, .09, 0, .8, 0, { c: '#5a7a6a', seg: 20 }); b.tor(m.metal, .1, .03, 0, .92, 0, { c: '#3a4a44', arc: PI }); for (let i = 0; i < 10; i++) b.box(m.metal, .03, .68, .03, Math.cos(i / 10 * TAU) * .345, .06, Math.sin(i / 10 * TAU) * .345, { c: '#5a7a6a' }); },
  chair(b, m, p) { const c = AWN[(p + 2) % 7]; for (const x of [-.24, .24]) for (const z of [-.22, .22]) b.cyl(m.wood, .035, .03, .45, x, 0, z, { c: '#8a5a30', seg: 8 }); b.box(m.felt, .6, .1, .56, 0, .44, 0, { c, r: .04 }); for (const x of [-.24, .24]) b.cyl(m.wood, .035, .035, .55, x, .5, -.24, { c: '#8a5a30', seg: 8 }); b.box(m.felt, .56, .24, .08, 0, .78, -.24, { c, r: .04 }); },
  sign(b, m, p) { b.cyl(m.wood, .05, .06, .7, 0, 0, 0, { c: '#7a5030', seg: 8 }); b.cyl(m.metal, .26, .3, .06, 0, 0, 0, { c: '#3a3f48' }); b.box(m.wood, .7, .5, .08, 0, .66, 0, { c: '#e8c070', r: .03 }); for (const s of [-1, 1]) { b.cyl(m.paint, .15, .15, .02, 0, .91, s * .05, { c: AWN[p % 7], rx: PI / 2, mid: 1 }); for (const [x, y] of [[-.045, .045], [.045, .045], [-.045, -.045], [.045, -.045]]) b.cyl(m.paint, .022, .022, .02, x, .91 + y, s * .062, { c: '#f4ecd8', rx: PI / 2, mid: 1 }); } },
  bench(b, m) { for (const x of [-.5, .5]) { b.box(m.metal, .08, .44, .48, x, 0, 0, { c: '#2a2c34' }); b.box(m.metal, .08, .5, .07, x, .44, -.22, { c: '#2a2c34' }); } for (const z of [-.14, .04, .2]) b.box(m.wood, 1.25, .06, .15, 0, .44, z, { c: '#a8703a' }); for (const y of [.62, .82]) b.box(m.wood, 1.25, .14, .05, 0, y, -.2, { c: '#a8703a' }); },
  keg(b, m) { b.cyl(m.paint, .34, .34, .8, 0, 0, 0, { c: '#e8483c', seg: 18 }); for (const y of [.08, .72]) b.cyl(m.metal, .37, .37, .08, 0, y, 0, { c: '#c8ccd2', seg: 18 }); b.cyl(m.paint, .345, .345, .22, 0, .3, 0, { c: '#f4ecd8', seg: 18 }); for (let k = 0; k < 4; k++) b.poly(m.paint, [[0, .1], [.03, .02], [.1, 0], [.03, -.03], [0, -.1], [-.03, -.03], [-.1, 0], [-.03, .02]], .01, { x: Math.sin(k * PI / 2) * .348, y: .41, z: Math.cos(k * PI / 2) * .348, ry: k * PI / 2, c: '#e8a020' }); b.cyl(m.metal, .07, .07, .1, 0, .84, 0, { c: '#8a9098' }); b.sph(m.lit, .06, 0, .97, 0, { c: '#ffd040', seg: 8 }); },
  lamp(b, m) { b.cyl(m.metal, .22, .27, .12, 0, 0, 0, { c: '#3a3f48' }); b.cyl(m.metal, .045, .06, 1.6, 0, 0, 0, { c: '#3a3f48', seg: 8 }); b.cyl(m.metal, .08, .27, .18, 0, 1.78, 0, { c: '#3a3f48' }); b.sph(m.lit, .17, 0, 1.68, 0, { c: '#ffd890' }); },
  stall(b, m, p) { const c = AWN[(p + 1) % 7]; b.box(m.wood, 1.2, .7, .8, 0, 0, 0, { c: '#a8703a', r: .03 }); b.box(m.wood, 1.32, .08, .92, 0, .7, 0, { c: '#d8a860' }); for (const x of [-.58, .58]) b.cyl(m.wood, .035, .035, 1.0, x, .76, -.34, { c: '#7a5030', seg: 8 }); for (let k = -3; k <= 3; k++) b.box(m.felt, .2, .05, .9, k * .2, 1.74, -.1, { c: k % 2 ? '#f4ead6' : c, rx: .22 }); for (let i = 0; i < 12; i++) b.sph(m.felt, .11, -.48 + (i % 6) * .19, .84 + (i > 5 ? .12 : 0), .12 - (i > 5 ? .12 : 0), { c: ['#d8382c', '#f2a02a', '#7aa83a', '#8a3a8a', '#f2c23e'][(i * 3 + p) % 5], seg: 9 }); },
  vendor(b, m, p) { const c = ['#3a70c0', '#c0453a', '#2f8a6a', '#8a4ab0'][p % 4]; b.box(m.paint, 1.0, 1.85, .72, 0, 0, 0, { c, r: .07 }); b.box(m.lit, .66, 1.0, .03, -.1, .65, .365, { c: '#bfe8ff', r: 0 }); for (let y = .72; y < 1.55; y += .3) for (let k = -.32; k < .2; k += .22) b.sph(m.felt, .075, k, y + .08, .4, { c: ['#e0483c', '#f2c23e', '#3f9a8a', '#f08aa4'][Math.round((y * 10 + k * 20)) & 3], seg: 8 }); b.box(m.metal, .14, .5, .04, .34, .9, .37, { c: '#c8ccd2' }); b.box(m.metal, .6, .2, .05, -.1, .25, .37, { c: '#1a1c22' }); b.box(m.lit, .9, .14, .04, 0, 1.66, .37, { c: '#ffe070', r: 0 }); }
};
export function propMesh(kind, place = 0) { return make(kind + (place % 7), (b, m) => F[kind](b, m, place)); }

/* what tears across the street, one per place; it rolls about its own middle */
const H = {
  tower(b, m) { for (const x of [-.55, .55]) b.cyl(m.wood, .62, .62, .14, x, 0, 0, { c: '#d6a86a', rz: PI / 2, mid: 1, seg: 24 }); b.cyl(m.felt, .46, .46, 1.0, 0, 0, 0, { c: '#c2458a', rz: PI / 2, mid: 1, seg: 20 }); for (let x = -.4; x <= .4; x += .16) b.tor(m.felt, .47, .03, x, 0, 0, { ry: PI / 2, c: '#e870b0' }); },
  market(b, m) { b.box(m.wood, 1.3, .5, .9, 0, -.2, 0, { c: '#a8703a' }); for (let i = 0; i < 9; i++) b.sph(m.felt, .2, -.45 + (i % 3) * .45, .38 + (i % 2) * .1, -.25 + (i / 3 | 0) * .25, { c: ['#d8382c', '#f2a02a', '#7aa83a'][i % 3], seg: 9 }); for (const x of [-.45, .45]) for (const z of [-.5, .5]) b.tor(m.metal, .24, .06, x, -.22, z, { c: '#22242c' }); },
  park(b, m) { b.sph(m.felt, .66, 0, 0, 0, { c: '#d8486a', seg: 22 }); for (let i = 0; i < 11; i++) b.tor(m.felt, .655, .045, 0, 0, 0, { rx: i * .62, ry: i * 1.31, c: i % 2 ? '#f07890' : '#c03a5a', seg: 32 }); },
  under(b, m) { b.box(m.metal, 1.4, .1, .9, 0, -.3, 0, { c: '#d0a84a' }); for (const x of [-.65, .65]) b.cyl(m.metal, .04, .04, 1.1, x, -.25, -.35, { c: '#d0a84a', seg: 8 }); for (let i = 0; i < 4; i++) b.box(m.felt, .55, .34 + (i % 2) * .1, .6, -.34 + (i % 2) * .68, -.2 + (i > 1 ? .38 : 0), 0, { c: ['#8a4a2a', '#2f5a6a', '#6a3a6a', '#b8902a'][i], r: .08 }); for (const x of [-.5, .5]) for (const z of [-.4, .4]) b.tor(m.metal, .14, .05, x, -.44, z, { c: '#22242c' }); },
  docks(b, m) { b.cyl(m.paint, .6, .6, 1.3, 0, 0, 0, { c: '#2f7a8a', rz: PI / 2, mid: 1, seg: 22 }); for (const x of [-.45, 0, .45]) b.tor(m.metal, .61, .05, x, 0, 0, { ry: PI / 2, c: '#c0903a' }); },
  rig(b, m) { b.sph(m.paint, .64, 0, 0, 0, { c: '#e8482c', seg: 22 }); b.tor(m.paint, .645, .1, 0, 0, 0, { ry: PI / 2, c: '#f4ecd8', seg: 32 }); for (const x of [-.66, .66]) b.sph(m.metal, .14, x, 0, 0, { c: '#55585f' }); },
  works(b, m) { b.cyl(m.metal, .68, .68, .08, 0, 0, 0, { c: '#c8ccd8', rx: PI / 2, mid: 1, seg: 28 }); for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; b.poly(m.metal, [[-.1, 0], [.1, 0], [.07, .22]], .06, { x: Math.cos(a) * .66, y: Math.sin(a) * .66, z: -.03, rz: a - PI / 2, c: '#e0e4ee' }); } b.cyl(m.lit, .16, .16, .12, 0, 0, 0, { c: '#66f0d8', rx: PI / 2, mid: 1 }); }
};
export const hazardMesh = id => make('haz-' + id, (b, m) => H[id](b, m));
export function warnMesh(width) {
  const g = new THREE.Group(), a = new THREE.MeshBasicMaterial({ color: 0xff4a2a, transparent: true, opacity: .3, depthWrite: false }), y = new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: .85, depthWrite: false });
  const strip = new THREE.Mesh(new THREE.PlaneGeometry(width, 1.3).rotateX(-PI / 2), a); strip.position.y = .03; g.add(strip);
  const sh = new THREE.Shape([[-.35, .5], [.15, 0], [-.35, -.5], [-.05, -.5], [.45, 0], [-.05, .5]].map(p => new THREE.Vector2(p[0], p[1]))), arrow = new THREE.ShapeGeometry(sh).rotateX(-PI / 2);
  for (let x = -width / 2 + 1; x < width / 2; x += 1.8) { const m = new THREE.Mesh(arrow, y); m.position.set(x, .045, 0); g.add(m); }
  return g;
}
