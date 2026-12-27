/* Loose Threads Beta: everything on a street that moves: onlookers, things in the air, big turning things.
   Produced by Jack Orville Rose Jr. */
import { THREE, B, mat, glow, col, rng, TAU } from '../gfx/kit.js';
import { SEG, HALF } from './fight.js';
const PI = Math.PI;
const T = (o) => mat('plain', Object.assign({ snow: 0, wet: 0, wear: .15, bump: 'linen', ns: .8, uv: .4 }, o));

export function buildLife(stage, density = 1) {
  const m = { felt: T({ rough: .9 }), metal: T({ rough: .35, metal: .85, bump: 'plaster', ns: .2 }), lit: glow(1.6) };
  const R = rng(4000 + stage.i * 17), rr = (a, c) => R(a, c), pick = a => a[Math.floor(R() * a.length)], some = k => Math.round(k * density);
  const id = stage.place.id, L = stage.segs.length * SEG, W = HALF + .55, z1 = -L - 1;
  const group = new THREE.Group(), list = [], protos = [];
  /* bake once, place many: a thing is a few meshes that share their shapes */
  const bake = f => { const b = new B(); f(b); const p = b.proto().parts; protos.push(p); return p; };
  const inst = p => { const g = new THREE.Group(); for (const q of p) { const s = new THREE.Mesh(q.geo, q.mat); s.castShadow = false; g.add(s); } return g; };
  const add = (p, x, y, z, fn, always) => { const o = inst(p); o.position.set(x, y, z); group.add(o); list.push({ o, x, y, z, fn, always, ph: rr(0, TAU) }); return o; };

  /* onlookers: little plush folk who bounce when the fight comes by */
  const FUR = ['#d9702c', '#e9ded0', '#8a5a36', '#a9a4ad', '#5d9a46', '#b08a55', '#c87a9a'], TOPS = ['#2f6fb0', '#c2458a', '#3f7a4a', '#b8442f', '#e3b62c', '#2d8a86', '#6a4a9a'];
  const folk = [0, 1, 2, 3, 4, 5, 6].map(i => bake(b => { const f = FUR[i], t = TOPS[(i + 3) % 7];
    b.sph(m.felt, .27, 0, .34, 0, { c: t, sy: 1.15, seg: 12 }); b.sph(m.felt, .26, 0, .82, 0, { c: f, seg: 14 }); b.sph(m.felt, .12, 0, .77, .2, { c: '#f4e6d0', seg: 9 }); b.sph(m.felt, .04, 0, .81, .32, { c: '#2a1c18', seg: 6 });
    for (const s of [-1, 1]) { b.sph(m.felt, .036, s * .1, .9, .23, { c: '#1a1210', seg: 6 }); if (i % 3 === 0) b.sph(m.felt, .09, s * .1, 1.15, 0, { c: f, sy: 2.2, seg: 9 }); else if (i % 3 === 1) b.cyl(m.felt, 0, .11, .24, s * .16, .98, 0, { c: f, seg: 8, rz: -s * .3 }); else b.sph(m.felt, .11, s * .2, 1.02, 0, { c: f, seg: 9 }); b.sph(m.felt, .09, s * .15, .06, .05, { c: f, seg: 8 }); b.sph(m.felt, .08, s * .29, .48, .04, { c: f, sy: 1.6, seg: 8 }); } }));
  const perch = { tower: [W - .12, 2.0], under: [W - .1, 2.2], works: [W - .05, 2.1], market: [W - .15, 0], park: [W + .45, 0], docks: [W + .2, .75], rig: [W + .35, 0], bakery: [W - .1, 2.1], roofs: [W + .2, .9], frost: [W + .3, .2], fair: [W + .3, 0], library: [W - .08, 2.3], garden: [W + .2, .55], palace: [W - .08, 2.2] }[id];
  const ledge = perch[1] > 1 && bake(b => { b.box(m.felt, .6, .12, 2.6, 0, -.12, 0, { c: '#6a4a34' }); for (const k of [-1.2, 1.2]) b.box(m.felt, .5, .4, .1, 0, -.5, k, { c: '#4a3020' }); });
  for (let z = -3; z > z1 + 3; z -= 7.5) { const s = R() < .5 ? -1 : 1, n = Math.max(1, some(3));
    for (const side of [s, -s]) { if (side !== s && R() < .45) continue; const zz = z + (side === s ? 0 : -3.5); if (ledge) add(ledge, side * (perch[0] + .05), perch[1], zz);
      for (let i = 0; i < n; i++) add(pick(folk), side * perch[0], perch[1], zz + (i - (n - 1) / 2) * .7, (o, t, d) => { const near = Math.abs(d.z - d.cz) < 9; d.o.position.y = d.y + Math.abs(Math.sin(t * (near ? 7 : 2.2) + d.ph)) * (near ? .28 : .05); o.rotation.y = -side * PI / 2 + Math.sin(t * 1.3 + d.ph) * .35; o.rotation.z = near ? Math.sin(t * 7 + d.ph) * .08 : 0; }); } }

  const cog = (r, c) => bake(b => { b.tor(m.metal, r, r * .13, 0, 0, 0, { c, seg: 40 }); b.cyl(m.metal, r * .22, r * .22, .24, 0, 0, 0, { c, rx: PI / 2, mid: 1 }); for (let i = 0; i < 6; i++) b.box(m.metal, r * 2, r * .11, .1, 0, 0, 0, { c, rz: i * PI / 6, mid: 1 }); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; b.box(m.metal, r * .2, r * .24, .14, Math.cos(a) * r * 1.16, Math.sin(a) * r * 1.16, 0, { c, rz: a - PI / 2, mid: 1 }); } });
  const spin = (speed, axis = 'x') => (o, t, d) => { o.rotation[axis] = t * speed + d.ph; };
  const sails = bake(b => { b.sph(m.felt, .25, 0, 0, 0, { c: '#d8382c' }); for (let k = 0; k < 4; k++) { const a = k * PI / 2; b.box(m.felt, .45, 1.9, .05, -Math.sin(a) * 1.05, Math.cos(a) * 1.05, 0, { c: k % 2 ? '#f4ecd8' : '#e8b820', rz: a, mid: 1 }); } });
  const bird = (body, beak) => bake(b => { b.sph(m.felt, .17, 0, 0, 0, { c: body, sz: 1.5, seg: 10 }); b.sph(m.felt, .11, 0, .13, .2, { c: body, seg: 9 }); b.cyl(m.felt, 0, .04, .12, 0, .12, .34, { c: beak, rx: PI / 2, mid: 1 }); });
  const wing = body => bake(b => b.box(m.felt, .46, .03, .2, .23, 0, 0, { c: body, mid: 1 }));
  const flyer = (body, beak, x, y, z, fn) => { const o = add(bird(body, beak), x, y, z, null); const w = wing(body), l = inst(w), r = inst(w); l.position.set(-.12, .04, 0); r.position.set(.12, .04, 0); l.scale.x = -1; o.add(l, r); const d = list[list.length - 1]; d.fn = (o2, t, q) => { const flap = fn(o2, t, q); r.rotation.z = flap; l.rotation.z = -flap; }; return o; };
  /* birds on the ground that take off when someone comes close */
  const flock = (body, beak) => { for (let z = -7; z > z1 + 2; z -= 9) { const cx = rr(-4, 4); for (let i = 0; i < Math.max(1, some(4)); i++) flyer(body, beak, cx + rr(-1.2, 1.2), .18, z + rr(-1, 1), (o, t, d) => { if (d.up === undefined && d.cz - d.z < 5.5) d.up = t + rr(0, .25); const a = d.up === undefined ? 0 : Math.max(0, t - d.up); o.position.set(d.x + Math.sign(d.x || 1) * a * 2.4, d.y + a * a * 1.6 + a * 1.4 + (a ? 0 : Math.abs(Math.sin(t * 3 + d.ph)) * .04), d.z - a * 2); o.rotation.y = a ? Math.sign(d.x || 1) * 2.3 : d.ph; o.visible = o.visible && a < 3; return a ? Math.sin(t * 30) * .9 : -1.3; }); } };
  const circling = (body, beak, n, radius, y) => { for (let i = 0; i < n; i++) flyer(body, beak, 0, y + rr(-1, 1.5), -rr(4, L), (o, t, d) => { const a = t * .5 + d.ph; o.position.set(Math.cos(a) * radius, d.y + Math.sin(t * 1.3 + d.ph) * .4, d.z + Math.sin(a) * radius * .6); o.rotation.y = -a; return Math.sin(t * 9 + d.ph) * .6; }); };

  /* drifting specks: lint, petals, fireflies, spray, rain */
  const speck = { tower: ['#ffe8c0', .022, -.25, 110], market: ['#ff9ab8', .032, -.7, 130], park: ['#e0ff70', .05, .25, 170], under: ['#d8e8d8', .03, -.2, 110], docks: ['#ffe0c0', .028, -.5, 110], rig: ['#cfe4ff', .02, -13, 320], works: ['#e890ff', .055, .9, 170], bakery: ['#fff0d8', .024, -.3, 140], roofs: ['#ffc070', .03, .6, 120], frost: ['#ffffff', .045, -1.2, 300], fair: ['#ff70b0', .05, -.9, 160], library: ['#f4e8c8', .022, -.2, 120], garden: ['#ffd0e0', .04, -.5, 130], palace: ['#ffd060', .035, .7, 150] }[id];
  const n = Math.max(1, some(speck[3])), pts = [], sm = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(speck[1], 0), new THREE.MeshBasicMaterial({ color: speck[0], toneMapped: false }), n); sm.frustumCulled = false; group.add(sm);
  for (let i = 0; i < n; i++) pts.push([rr(-10, 10), rr(0, 7), rr(-16, 6), rr(0, TAU)]);
  const M4 = new THREE.Matrix4(), rain = id === 'rig';
  const drift = (t, cz) => { for (let i = 0; i < n; i++) { const p = pts[i]; let y = (p[1] + speck[2] * t) % 7; if (y < 0) y += 7; const z = cz + ((p[2] - cz) % 22 + 22) % 22 - 16; M4.makeScale(1, rain ? 9 : 1, 1).setPosition(p[0] + (rain ? y * .12 : Math.sin(t * .8 + p[3]) * .5), y, z); sm.setMatrixAt(i, M4); } sm.instanceMatrix.needsUpdate = true; };

  if (id === 'tower') {
    const big = cog(1.15, '#d0a84a'), small = cog(.65, '#b8783a');
    for (let z = -6; z > z1; z -= 9) for (const s of [-1, 1]) { const o = add(big, s * (W - .02), 3.6, z, spin(.5 * s)); o.rotation.order = 'YXZ'; list[list.length - 1].fn = (g, t, d) => g.rotation.set(0, PI / 2, t * .5 * s + d.ph); add(small, s * (W - .1), 2.4, z - 1.6, (g, t, d) => g.rotation.set(0, PI / 2, -t * .9 * s + d.ph)); }
    const chand = bake(b => { b.cyl(m.metal, .02, .02, 2.2, 0, -2.2, 0, { c: '#8a6a30', seg: 6 }); b.tor(m.metal, .7, .06, 0, -2.2, 0, { rx: PI / 2, c: '#d0a84a' }); for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; b.sph(m.lit, .09, Math.cos(a) * .7, -2.08, Math.sin(a) * .7, { c: '#ffe0a0', seg: 8 }); } });
    for (let z = -9; z > z1; z -= 13) add(chand, 0, 7.6, z, (o, t, d) => { o.rotation.z = Math.sin(t * 1.4 + d.ph) * .09; });
    const plane = bake(b => b.poly(m.felt, [[0, .4], [.3, -.3], [0, -.18], [-.3, -.3]], .02, { rx: PI / 2, c: '#f4f0e4' }));
    for (let i = 0; i < some(5); i++) add(plane, 0, rr(3, 4.6), -rr(4, L), (o, t, d) => { const a = t * .8 + d.ph; o.position.set(Math.sin(a) * 4.5, d.y + Math.sin(t * 2 + d.ph) * .3, d.z + Math.cos(a) * 2); o.rotation.y = a + PI / 2; o.rotation.z = -.3; });
  } else if (id === 'market') {
    flock('#9a9aa8', '#e8a020');
    const bunch = [0, 1, 2].map(k => bake(b => { for (let i = 0; i < 5; i++) { const x = Math.cos(i * 1.9 + k) * .3, y = 2.6 + (i % 3) * .26, z = Math.sin(i * 1.9 + k) * .3; b.sph(m.felt, .24, x, y, z, { c: ['#e0483c', '#f2c23e', '#3f9a8a', '#f08aa4', '#4f7ad0'][(i + k) % 5], sy: 1.2, seg: 12 }); b.tube(m.felt, [[0, 1.1, 0], [x * .7, 1.9, z * .7], [x, y - .28, z]], .008, { c: '#f4ecd8' }); } b.cyl(m.felt, .09, .12, 1.1, 0, 0, 0, { c: '#7a5030', seg: 8 }); }));
    for (let z = -5; z > z1; z -= 10) add(pick(bunch), (R() < .5 ? -1 : 1) * (W - .12), 0, z, (o, t, d) => { o.rotation.z = Math.sin(t * 1.5 + d.ph) * .07; });
    const air = bake(b => { b.sph(m.felt, 2.2, 0, 0, 0, { c: '#e8a02a', sy: 1.15 }); for (let i = 0; i < 6; i++) b.tor(m.felt, 2.2, .09, 0, 0, 0, { ry: i * PI / 6, c: '#c0453a', sy: 1.15, seg: 36 }); b.box(m.felt, .9, .7, .9, 0, -3.6, 0, { c: '#7a5030' }); });
    for (let i = 0; i < 2; i++) add(air, i ? 9 : -10, 10 + i * 2, z1 - 8 - i * 6, (o, t, d) => { o.position.y = d.y + Math.sin(t * .5 + d.ph) * .8; o.position.x = d.x + Math.sin(t * .12 + d.ph) * 3; }, true);
    for (let z = -8; z > z1; z -= 11) add(sails, (R() < .5 ? -1 : 1) * (W + .9), 6.6, z, spin(1.6, 'z'));
  } else if (id === 'park') {
    flock('#f2c23e', '#e8821a');
    const wheel = bake(b => { b.tor(m.metal, 7, .18, 0, 0, 0, { c: '#c0c8e8', seg: 56 }); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; b.box(m.metal, 7, .09, .09, Math.cos(a) * 3.5, Math.sin(a) * 3.5, 0, { c: '#8a90b8', rz: a, mid: 1 }); b.sph(m.lit, .45, Math.cos(a) * 7, Math.sin(a) * 7, 0, { c: ['#ff7a50', '#ffd860', '#66e0ff', '#ff8ad0'][i % 4], seg: 10 }); } });
    add(wheel, 8, 6, z1 - 17, spin(.18, 'z'), true); add(bake(b => { for (const s of [-1, 1]) b.box(m.metal, .4, 8, .4, s * 1.8, 0, 0, { c: '#6a70a0', rz: s * .22 }); }), 8, -1.5, z1 - 17.3, null, true);
    const star = bake(b => b.sph(m.lit, .14, 0, 0, 0, { c: '#ffd860', seg: 6 })), star2 = bake(b => b.sph(m.lit, .14, 0, 0, 0, { c: '#ff7ab0', seg: 6 })), star3 = bake(b => b.sph(m.lit, .14, 0, 0, 0, { c: '#70e8ff', seg: 6 }));
    for (let f = 0; f < 3; f++) { const cx = [-9, 3, 11][f], cy = [10, 12.5, 9][f]; for (let i = 0; i < some(22); i++) { const a = rr(0, TAU), e = rr(-1, 1), v = Math.sqrt(1 - e * e); add([star, star2, star3][f], cx, cy, z1 - 20, (o, t, d) => { const k = ((t + f * 1.1) % 3.3) / 1.6, r = Math.min(1, k) * 4; o.visible = k < 1.25; o.position.set(d.x + Math.cos(a) * v * r, d.y + e * r - k * k * .9, d.z + Math.sin(a) * v * r); o.scale.setScalar(Math.max(.1, 1.3 - k)); }, true); } }
  } else if (id === 'under') {
    const car = bake(b => { b.box(m.felt, 2.0, 2.2, 6.4, 0, 0, 0, { c: '#c8c0ac', r: .15 }); b.box(m.felt, 2.04, .34, 6.42, 0, .5, 0, { c: '#2f8a6a' }); for (let k = -2.4; k <= 2.4; k += 1.2) b.box(m.lit, 2.06, .7, .8, 0, 1.15, k, { c: '#ffe8b0', r: 0 }); });
    for (let i = 0; i < 4; i++) add(car, -(W + 5.2), .1, 0, (o, t, d) => { const k = (t % 9) * 24; o.position.z = d.cz + 40 - k + i * 6.7; o.visible = k < 130; }, true);
    const puff = bake(b => b.sph(m.felt, .28, 0, 0, 0, { c: '#e8ece8', seg: 8 }));
    for (let z = -6; z > z1; z -= 10) { const s = R() < .5 ? -1 : 1; for (let i = 0; i < 4; i++) add(puff, s * (W - .1), .1, z, (o, t, d) => { const k = (t * .9 + i / 4 + d.ph) % 1; o.position.set(d.x - s * k * .9, d.y + k * 2.2, d.z); o.scale.setScalar(Math.max(.05, Math.sin(k * PI))); }); }
  } else if (id === 'docks') {
    circling('#f4f2ee', '#f0a020', some(7), 7, 6);
    const load = bake(b => { b.cyl(m.felt, .03, .03, 4, 0, -4, 0, { c: '#2a2628', seg: 6 }); b.box(m.felt, 1.5, 1.2, 1.5, 0, -5.2, 0, { c: '#c99a60', r: .04 }); for (const y of [-5.18, -4.14]) b.box(m.felt, 1.56, .14, 1.56, 0, y, 0, { c: '#8a5a30' }); });
    for (let z = -12; z > z1; z -= 15) { const s = R() < .5 ? -1 : 1; add(load, s * (W + 1.6), 9, z, (o, t, d) => { o.rotation.z = Math.sin(t * 1.1 + d.ph) * .2; o.rotation.x = Math.sin(t * .7 + d.ph) * .06; }); }
    const ship = bake(b => { b.box(m.felt, 3, 1.4, 9, 0, 0, 0, { c: '#2a3a6a', r: .3 }); b.box(m.felt, 2.2, 1.6, 3, 0, 1.4, -1.5, { c: '#f4ecd8', r: .1 }); for (const k of [0, 1.8]) { b.cyl(m.felt, .4, .45, 1.6, 0, 3, -2.4 + k, { c: '#e8483c' }); } for (let k = -3.5; k <= 3.5; k += 1) b.box(m.lit, 3.05, .22, .3, 0, .7, k, { c: '#ffe0a0', r: 0 }); });
    add(ship, -18, -1.6, -L / 2, (o, t, d) => { o.position.z = d.z + ((t * 2.2 + 30) % 80) - 40; o.position.y = d.y + Math.sin(t * 1.1) * .15; o.rotation.z = Math.sin(t * .9) * .03; }, true);
    add(ship, 21, -1.6, z1 - 6, (o, t, d) => { o.position.y = d.y + Math.sin(t * 1.3 + 2) * .15; o.rotation.y = .9; }, true);
  } else if (id === 'rig') {
    for (let z = -8; z > z1 - 8; z -= 10) for (const s of [-1, 1]) add(sails, s * (W + rr(3.5, 6)), rr(3.5, 5.5), z + rr(-3, 3), spin(2.6 * s, 'z'));
    const heli = bake(b => { b.sph(m.felt, .9, 0, 0, 0, { c: '#e8b820', sz: 1.5 }); b.sph(m.metal, .55, 0, .1, .95, { c: '#8ac8e8' }); b.box(m.felt, .24, .24, 2.6, 0, .1, -2, { c: '#e8b820', mid: 1 }); b.box(m.felt, .08, .9, .4, 0, .4, -3.2, { c: '#c0453a', mid: 1 }); for (const s of [-1, 1]) b.box(m.metal, .1, .08, 2, s * .6, -1.05, 0, { c: '#3a3f48' }); });
    const blade = bake(b => { b.cyl(m.metal, .08, .08, .3, 0, 0, 0, { c: '#3a3f48' }); b.box(m.metal, 4.6, .04, .2, 0, .15, 0, { c: '#55585f', mid: 1 }); b.box(m.metal, .2, .04, 4.6, 0, .15, 0, { c: '#55585f', mid: 1 }); });
    const h = add(heli, 0, 8, z1 - 6, (o, t, d) => { const a = t * .35; o.position.set(Math.sin(a) * 10, d.y + Math.sin(t * 1.7) * .3, d.cz - 18 + Math.cos(a) * 5); o.rotation.y = a + PI / 2; o.rotation.z = .08; }, true); const r = inst(blade); r.position.y = .9; h.add(r); list.push({ o: r, x: 0, y: .9, z: 0, ph: 0, always: true, fn: (o, t) => { o.rotation.y = t * 22; } });
    circling('#f4f2ee', '#f0a020', some(4), 9, 7);
  } else if (id === 'bakery') {
    const big = cog(1.0, '#c89060');
    for (let z = -6; z > z1; z -= 8) for (const s of [-1, 1]) add(big, s * (W - .05), 4.2, z, (g, t, d) => g.rotation.set(0, PI / 2, t * .8 * s + d.ph));
    const loaf = bake(b => b.sph(m.felt, .24, 0, 0, 0, { c: '#d89848', sy: .7, sz: 1.4, seg: 10 })), rack = bake(b => b.box(m.metal, .5, .06, .6, 0, -.2, 0, { c: '#8a9098' }));
    for (let z = z1; z < 6; z += 3) for (const s of [-1, 1]) for (const p of [loaf, rack]) add(p, s * (W - .15), 3.2, z, (o, t, d) => { o.position.z = d.z + (t * .9 * s + 300) % 3; });
    const puff = bake(b => b.sph(m.felt, .25, 0, 0, 0, { c: '#f8f0e8', seg: 8 }));
    for (let z = -8; z > z1; z -= 9) for (let i = 0; i < 4; i++) add(puff, (R() < .5 ? -1 : 1) * (W - .2), 1.4, z, (o, t, d) => { const k = (t * .6 + i / 4 + d.ph) % 1; o.position.y = d.y + k * 2.6; o.scale.setScalar(Math.max(.05, Math.sin(k * PI))); });
  } else if (id === 'roofs') {
    flock('#6a6a78', '#e8a020'); circling('#3a3a48', '#e8a020', some(5), 8, 6.5);
    const air = bake(b => { b.sph(m.felt, 2.4, 0, 0, 0, { c: '#d8486a', sy: .7, sz: 1.8, seg: 20 }); for (const s of [-1, 1]) b.box(m.felt, 2, .1, 1.2, s * 2, 0, -3.4, { c: '#f2c23e', mid: 1 }); b.box(m.felt, 1, .6, 2, 0, -2.1, 0, { c: '#7a5030' }); b.box(m.lit, 1.05, .2, 1.4, 0, -1.9, 0, { c: '#ffe0a0', r: 0 }); });
    add(air, -11, 9, z1 - 12, (o, t, d) => { o.position.x = ((t * 1.4 + 30) % 50) - 25; o.position.y = d.y + Math.sin(t * .6) * .5; o.rotation.y = PI / 2; }, true);
    for (let z = -8; z > z1; z -= 11) add(sails, (R() < .5 ? -1 : 1) * (W + 1.4), 3.4, z, spin(2.2, 'z'));
  } else if (id === 'frost') {
    flock('#c0392b', '#f0c020');
    const car = bake(b => { b.box(m.felt, 2.0, 2.0, 5.6, 0, 0, 0, { c: '#2a5a48', r: .2 }); b.box(m.felt, 2.1, .3, 5.7, 0, 2.0, 0, { c: '#f4f8ff', r: .1 }); for (let k = -2; k <= 2; k += 1) b.box(m.lit, 2.05, .6, .6, 0, 1.0, k, { c: '#ffd880', r: 0 }); for (const k of [-1.8, 1.8]) for (const s of [-1, 1]) b.cyl(m.metal, .42, .42, .2, s * .9, 0, k, { c: '#22242c', rz: PI / 2, mid: 1 }); });
    for (let i = 0; i < 4; i++) add(car, -(W + 4.6), .4, 0, (o, t, d) => { const k = (t % 14) * 14; o.position.z = d.cz + 40 - k + i * 6; o.visible = k < 120; }, true);
    const flake = bake(b => { for (let k = 0; k < 3; k++) b.box(m.lit, .5, .05, .02, 0, 0, 0, { c: '#d8ecff', rz: k * PI / 3, mid: 1, r: 0 }); });
    for (let i = 0; i < some(18); i++) add(flake, rr(-7, 7), rr(1, 6), -rr(3, L), (o, t, d) => { o.position.y = ((d.y - t * .6) % 6 + 6) % 6 + .5; o.rotation.z = t + d.ph; });
  } else if (id === 'fair') {
    const wheel = bake(b => { b.tor(m.metal, 7.5, .2, 0, 0, 0, { c: '#f0c0e0', seg: 56 }); for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; b.box(m.metal, 7.5, .1, .1, Math.cos(a) * 3.75, Math.sin(a) * 3.75, 0, { c: '#c090d0', rz: a, mid: 1 }); b.sph(m.lit, .55, Math.cos(a) * 7.5, Math.sin(a) * 7.5, 0, { c: ['#ff5a80', '#ffd040', '#50d0ff', '#80e070'][i % 4], seg: 10 }); } });
    add(wheel, -11, 6.5, z1 - 18, spin(.25, 'z'), true); add(wheel, 12, 5, z1 - 24, spin(-.35, 'z'), true);
    const carousel = bake(b => { b.cyl(m.felt, .1, 1.7, .9, 0, 2.5, 0, { c: '#d8383c', seg: 12 }); b.cyl(m.metal, .1, .1, 2.4, 0, 0, 0, { c: '#e0b040' }); b.cyl(m.felt, 1.7, 1.7, .15, 0, .1, 0, { c: '#f2c23e', seg: 16 }); for (let i = 0; i < 6; i++) { const a = i / 6 * TAU, x = Math.cos(a) * 1.25, z = Math.sin(a) * 1.25; b.cyl(m.metal, .03, .03, 2.0, x, .2, z, { c: '#e0b040', seg: 6 }); b.sph(m.felt, .24, x, .9, z, { c: ['#f4f0e4', '#5a8ad0', '#c2458a'][i % 3], sz: 1.5, seg: 9 }); b.sph(m.felt, .15, x, 1.2, z + .26, { c: '#f4f0e4', seg: 8 }); } });
    for (let z = -9; z > z1; z -= 14) add(carousel, (Math.round(z / 14) % 2 ? 1 : -1) * (W + 5.2), 0, z, spin(1.1, 'y'));
    const star = ['#ffd860', '#ff7ab0', '#70e8ff'].map(c => bake(b => b.sph(m.lit, .14, 0, 0, 0, { c, seg: 6 })));
    for (let f = 0; f < 3; f++) { const cx = [-8, 2, 9][f], cy = [11, 13, 10][f]; for (let i = 0; i < some(22); i++) { const a = rr(0, TAU), e = rr(-1, 1), v = Math.sqrt(1 - e * e); add(star[f], cx, cy, z1 - 20, (o, t, d) => { const k = ((t + f * 1.1) % 3.3) / 1.6, r = Math.min(1, k) * 4.5; o.visible = k < 1.25; o.position.set(d.x + Math.cos(a) * v * r, d.y + e * r - k * k * .9, d.z + Math.sin(a) * v * r); o.scale.setScalar(Math.max(.1, 1.3 - k)); }, true); } }
  } else if (id === 'library') {
    const page = bake(b => b.box(m.felt, .34, .02, .44, .17, 0, 0, { c: '#f4ecd8', mid: 1 })), cover = ['#a8303a', '#2f5a8a', '#3a7a4a'].map(c => bake(b => b.box(m.felt, .4, .05, .5, .2, 0, 0, { c, mid: 1 })));
    for (let i = 0; i < some(16); i++) { const o = add(pick(cover), rr(-6, 6), rr(3.2, 5.8), -rr(3, L), null); const a = inst(page), c = inst(page); c.scale.x = -1; a.position.y = c.position.y = .04; o.add(a, c); list[list.length - 1].fn = (g, t, d) => { g.position.set(d.x + Math.sin(t * .5 + d.ph) * 1.6, d.y + Math.sin(t * 1.7 + d.ph) * .3, d.z + Math.cos(t * .4 + d.ph) * 1.6); g.rotation.y = d.ph + t * .3; const f = .35 + Math.sin(t * 9 + d.ph) * .55; a.rotation.z = f; c.rotation.z = -f; }; }
    const globe = bake(b => { b.sph(m.felt, .9, 0, 0, 0, { c: '#3a80c0', seg: 18 }); for (let i = 0; i < 9; i++) b.sph(m.felt, .3, Math.cos(i * 2.4) * .68, Math.sin(i * 1.3) * .55, Math.sin(i * 2.4) * .68, { c: '#5aa04a', seg: 8 }); b.tor(m.metal, 1.1, .05, 0, 0, 0, { c: '#e0b040' }); });
    for (let z = -10; z > z1; z -= 15) add(globe, 0, 6.6, z, spin(.6, 'y'));
  } else if (id === 'garden') {
    flock('#d8b060', '#e87a20');
    const wingP = ['#ff8a40', '#70b0ff', '#ffd840'].map(c => bake(b => { b.sph(m.felt, .14, .13, 0, .03, { c, sy: .1, seg: 9 }); b.sph(m.felt, .1, .1, 0, -.1, { c, sy: .1, seg: 8 }); })), body = bake(b => b.sph(m.felt, .035, 0, 0, 0, { c: '#2a2028', sz: 3.5, seg: 7 }));
    for (let i = 0; i < some(16); i++) { const k = i % 3, o = add(body, rr(-6, 6), rr(1.6, 4), -rr(3, L), null); const a = inst(wingP[k]), c = inst(wingP[k]); c.scale.x = -1; o.add(a, c); list[list.length - 1].fn = (g, t, d) => { g.position.set(d.x + Math.sin(t * .8 + d.ph) * 2, d.y + Math.sin(t * 2 + d.ph) * .5, d.z + Math.sin(t * .6 + d.ph) * 2); g.rotation.y = Math.atan2(Math.cos(t * .8 + d.ph), Math.cos(t * .6 + d.ph)); const f = Math.sin(t * 14 + d.ph) * 1.1; a.rotation.z = f; c.rotation.z = -f; }; }
    const drop = bake(b => b.sph(m.lit, .07, 0, 0, 0, { c: '#a8e8ff', seg: 6 }));
    for (let i = 0; i < some(40); i++) { const a = rr(0, TAU); add(drop, 0, 4, z1 - 4, (o, t, d) => { const k = (t * .8 + d.ph) % 1; o.position.set(d.x + Math.cos(a) * k * 2.6, d.y + k * 2.4 - k * k * 5, d.z + Math.sin(a) * k * 2.6); }, true); }
  } else if (id === 'palace') {
    const big = ['#f2c23e', '#ff80c0', '#70d0ff'].map(c => bake(b => { b.tor(m.lit, .5, .09, 0, 0, 0, { c }); b.cyl(m.metal, .48, .48, .1, 0, 0, 0, { c, rx: PI / 2, mid: 1 }); for (const [x, y] of [[-.13, .13], [.13, .13], [-.13, -.13], [.13, -.13]]) b.cyl(m.metal, .07, .07, .14, x, y, 0, { c: '#3a1c30', rx: PI / 2, mid: 1 }); }));
    for (let i = 0; i < some(18); i++) add(pick(big), rr(-6, 6), rr(3.6, 7), -rr(3, L), (o, t, d) => { o.position.y = d.y + Math.sin(t * 1.2 + d.ph) * .4; o.rotation.y = t * 1.3 + d.ph; });
    const banner = bake(b => { b.box(m.felt, 1.4, 2.6, .06, 0, -2.6, 0, { c: '#a81a5a' }); b.sph(m.lit, .26, 0, -1.2, .06, { c: '#ffd040', sz: .3 }); });
    for (let z = -8; z > z1; z -= 10) for (const s of [-1, 1]) add(banner, s * 3.4, 8.2, z, (o, t, d) => { o.rotation.x = Math.sin(t * 1.3 + d.ph) * .12; });
  } else {
    const big = cog(2.0, '#8a5ab0'), small = cog(1.1, '#c0903a');
    for (let z = -7; z > z1; z -= 10) { const s = Math.round(-z / 10) % 2 ? 1 : -1; add(big, s * (W + .05), 4, z, (g, t, d) => g.rotation.set(0, PI / 2, t * .7 + d.ph)); add(small, s * (W - .1), 2.0, z - 2.9, (g, t, d) => g.rotation.set(0, PI / 2, -t * 1.27 + d.ph)); }
    const moth = bake(b => { b.sph(m.felt, .12, 0, 0, 0, { c: '#d8c8e8', sz: 1.8, seg: 9 }); for (const s of [-1, 1]) b.sph(m.felt, .02, s * .05, .06, .2, { c: '#2a1c30', seg: 6 }); });
    const mw = wing('#c8a8e8');
    for (let i = 0; i < some(12); i++) { const o = add(moth, rr(-6, 6), rr(3, 5.5), -rr(3, L), null); const a = inst(mw), c = inst(mw); c.scale.x = -1; a.scale.z = c.scale.z = 2; o.add(a, c); list[list.length - 1].fn = (g, t, d) => { g.position.set(d.x + Math.sin(t * .7 + d.ph) * 2, d.y + Math.sin(t * 2.3 + d.ph) * .4, d.z + Math.cos(t * .5 + d.ph) * 2); g.rotation.y = d.ph + Math.sin(t * .7 + d.ph); const f = Math.sin(t * 16 + d.ph) * .9; a.rotation.z = f; c.rotation.z = -f; }; }
    const bolt = bake(b => b.tube(m.lit, [[-W, 5.2, 0], [-3, 6, .3], [-1, 4.8, -.2], [1.5, 6.2, .2], [3.5, 5, 0], [W, 5.8, 0]], .05, { c: '#c8f8ff', n: 14 }));
    for (let z = -11; z > z1; z -= 14) add(bolt, 0, 0, z, (o, t, d) => { const k = (t * .8 + d.ph) % 2.6; o.visible = k < .35 && (t * 24 | 0) % 2 === 0; });
  }

  return {
    group,
    update(t, cz) { for (const d of list) { d.cz = cz; const on = d.always || (d.z - cz < 9 && d.z - cz > -34); d.o.visible = on; if (on && d.fn) d.fn(d.o, t, d); } drift(t, cz); },
    free() { for (const p of protos) for (const q of p) q.geo.dispose(); sm.geometry.dispose(); sm.material.dispose(); sm.dispose(); }
  };
}
