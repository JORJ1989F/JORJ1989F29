/* Loose Threads Beta: the seven places. Each has its own ground, walls, landmark, horizon and light.
   Produced by Jack Orville Rose Jr. */
import { THREE, B, mat, glow, col, rng, U, TAU } from '../gfx/kit.js';
import { SEG, HALF } from './fight.js';
const PI = Math.PI, T = (n, o = {}) => mat(n, Object.assign({ snow: 0, wet: 0, wear: .18 }, o));
const P = () => ({
  brick: T('brick', { uv: 2.2 }), planks: T('planks', { uv: 2 }), stone: T('stone', { uv: 2.6 }), plaster: T('plaster', { uv: 2.6 }), cobble: T('g_cobble', { uv: 2.4, fade: 0 }), grass: T('g_grass', { uv: 2.6, fade: 0 }),
  dirt: T('g_dirt', { uv: 2.6, fade: 0 }), pebble: T('g_pebble', { uv: 2.2, fade: 0 }), slate: T('slate', { uv: 2 }), wood: T('oakfloor', { uv: 2.2, fade: 0, rough: .5 }), deck: T('deck', { uv: 2, fade: 0 }), rug: T('rug', { uv: 1.6, fade: 0 }),
  rock: T('rock', { uv: 2 }), linen: T('linen', { uv: .8, rough: .95 }), felt: mat('plain', { rough: .9, wear: .2, bump: 'linen', ns: .8, uv: .4, snow: 0, wet: 0 }), paint: mat('plain', { rough: .42, wear: .2, bump: 'plaster', ns: .2, uv: .8, snow: 0, wet: 0 }),
  metal: mat('plain', { rough: .34, metal: .9, wear: .35, bump: 'plaster', ns: .2, uv: .8, snow: 0, wet: 0 }), glass: mat('plain', { rough: .06, metal: .6, wear: 0, env: 1.8, snow: 0, wet: 0 }), lit: glow(1.7), soft: glow(1.0)
});
/* light for each place; the second and third stage move the sun so no two look alike */
export const LOOK = {
  tower:  { sky: ['#20314f', '#d98a5a'], sun: ['#ffd3a0', 2.4, [-6, 9, 5]], hemi: ['#bcd0ff', '#6a5040', .75], fog: ['#3a2c3a', 22, 62], exp: 1.05, lamp: '#ffcf8a' },
  market: { sky: ['#4f93d8', '#cfe8f4'], sun: ['#fff1d8', 3.3, [7, 12, 3]], hemi: ['#cfe4ff', '#8a7a66', .95], fog: ['#bcd6e6', 30, 90], exp: .98, lamp: '#fff0c8' },
  park:   { sky: ['#0d1438', '#3b4c8a'], sun: ['#b4c8ff', 2.8, [-8, 11, -2]], hemi: ['#96aaf0', '#3a4866', 1.7], fog: ['#2a3a6a', 22, 66], exp: 1.6, lamp: '#ffb85a' },
  under:  { sky: ['#0c1210', '#1d2a26'], sun: ['#e4f4ea', 2.1, [2, 10, 4]], hemi: ['#cce4da', '#5a5a4a', 1.3], fog: ['#14201c', 20, 55], exp: 1.34, lamp: '#d8ffe8' },
  docks:  { sky: ['#47395f', '#f29a58'], sun: ['#ffd0a0', 2.7, [-10, 6, -3]], hemi: ['#a8c0f0', '#56505a', 1.3], fog: ['#a2697a', 26, 80], exp: 1.0, lamp: '#ffd27a' },
  rig:    { sky: ['#5b6f86', '#c6d2da'], sun: ['#e8f0ff', 2.0, [5, 7, -6]], hemi: ['#d0e0f0', '#4a5560', 1.15], fog: ['#a9bac6', 24, 68], exp: .96, lamp: '#ff9a4a' },
  works:  { sky: ['#170a24', '#6a2f6a'], sun: ['#f0d8ff', 3.0, [-3, 10, -3]], hemi: ['#c4acf0', '#4a3858', 1.9], fog: ['#3a2258', 22, 64], exp: 1.6, lamp: '#66f0d8' }
};

export function buildStage(stage, density = 1) {
  const m = P(), b = new B(), lamps = [], movers = [], R = rng(1000 + stage.i * 31), n = stage.segs.length, id = stage.place.id, L = n * SEG, si = stage.si;
  const rr = (a, c) => R(a, c), pick = a => a[Math.floor(R() * a.length)], some = k => Math.round(k * density);
  const W = HALF + .55, z0 = 9, z1 = -L - 1;
  const box = (mm, w, h, d, x, y, z, o) => b.box(mm, w, h, d, x, y, z, o), cyl = (mm, rt, rb, h, x, y, z, o) => b.cyl(mm, rt, rb, h, x, y, z, o), sph = (mm, r, x, y, z, o) => b.sph(mm, r, x, y, z, o);
  /* ground in tiles, so it has seams, patches and wear */
  const floor = (main, patch, c1, c2, step = 2.4) => { for (let z = z0; z > z1; z -= step) for (let x = -W; x < W - .01; x += step) { const w = Math.min(step, W - x), alt = R() < .09; box(main, w - .015, .4, step - .015, x + w / 2, -.4, z - step / 2, { c: alt ? col(c1, .86).lerp(col(c2), .25) : col(c1, rr(.95, 1.05)), r: .012 }); } };
  const litter = (colors, k = 90) => { for (let i = 0; i < some(k); i++) box(m.felt, rr(.04, .14), .006, rr(.04, .1), rr(-HALF, HALF), .003, rr(z1, 1), { c: pick(colors), ry: rr(0, TAU), r: 0 }); };
  const button = (x, y, z, r, c, o = {}) => { cyl(m.paint, r, r, r * .25, x, y, z, Object.assign({ c, seg: 22 }, o)); };
  const thread = (pts, c, r = .03) => b.tube(m.felt, pts, r, { c, n: pts.length * 7 });
  const lamp = (x, z, h = 3, c = '#ffcf8a', post = '#2b2a30') => { cyl(m.metal, .06, .1, h, x, 0, z, { c: post }); cyl(m.metal, .2, .24, .14, x, 0, z, { c: post }); sph(m.lit, .2, x, h + .12, z, { c }); cyl(m.metal, .08, .28, .16, x, h + .26, z, { c: post }); lamps.push([x * .92, h, z, c, 14, 9]); };
  const crate = (x, z, s, y = 0, ry = 0) => { box(m.planks, s, s, s, x, y, z, { c: '#c99a60', ry }); for (const k of [-1, 1]) box(m.planks, s + .03, .08, s + .03, x, y + s / 2 + k * s * .36 - .04, z, { c: '#8a6236', ry }); };
  const barrel = (x, z, c) => { cyl(m.paint, .4, .4, 1.0, x, 0, z, { c, seg: 18 }); for (const y of [.2, .75]) b.tor(m.metal, .41, .025, x, y, z, { rx: PI / 2, c: '#55585f' }); };
  const bush = (x, z, s, c) => { for (let i = 0; i < 6; i++) sph(m.felt, s * rr(.4, .7), x + rr(-s, s) * .6, s * rr(.2, .6), z + rr(-s, s) * .6, { c: col(c, rr(.8, 1.15)), seg: 10 }); };
  const tree = (x, z, h, c) => { cyl(m.felt, .12, .24, h, x, 0, z, { c: '#6a4a30', seg: 9 }); for (let i = 0; i < 9; i++) sph(m.felt, rr(.6, 1.15), x + rr(-1, 1), h + rr(-.4, 1.2), z + rr(-1, 1), { c: col(c, rr(.75, 1.2)), seg: 11 }); };
  const house = (x, z, w, h, d, wall, roof, side) => { box(pick([m.brick, m.plaster]), w, h, d, x, 0, z, { c: wall }); box(m.slate, w + .25, .22, d + .25, x, h, z, { c: roof }); box(m.plaster, w + .08, .18, d + .08, x, 1.9, z, { c: '#efe6d2' });
    const fx = x - side * (w / 2 + .02); for (let y = 2.5; y < h - .7; y += 1.4) for (let k = -d / 2 + .8; k < d / 2 - .5; k += 1.3) { box(m.paint, .08, .92, .72, fx, y, z + k, { c: '#f4ecd8' }); box(R() < (id === 'market' ? .06 : .5) ? m.lit : m.glass, .1, .76, .56, fx, y + .08, z + k, { c: id === 'market' ? '#6a8aa8' : pick(['#ffd28a', '#3a4a68', '#2a3450']) }); box(m.paint, .12, .03, .6, fx, y + .45, z + k, { c: '#f4ecd8' }); box(m.stone, .24, .08, .86, fx, y - .08, z + k, { c: '#b8ac98' }); } };
  const shopfront = (z, side, name) => { const x = side * (W + .2), c = pick(['#c0453a', '#2f7a6a', '#d89a2a', '#6a4a9a', '#2f66a8']); box(m.planks, .5, 1.75, 2.9, x, 0, z, { c: col(c, .8) }); box(m.glass, .1, 1.05, 2.3, x - side * .28, .5, z, { c: '#3a5668' }); for (let k = -1.15; k <= 1.16; k += .575) box(m.paint, .14, 1.08, .06, x - side * .29, .5, z + k, { c: '#f4ecd8' }); for (const y of [.48, 1.0, 1.55]) box(m.paint, .14, .06, 2.36, x - side * .29, y, z, { c: '#f4ecd8' });
    for (let k = -3; k <= 3; k++) box(m.felt, .9, .06, .41, x - side * .55, 2.05 - .02 * Math.abs(k % 2), z + k * .42, { c: k % 2 ? '#f4ead6' : c, rz: side * .32 }); box(m.planks, .18, .5, 2.4, x - side * .26, 2.3, z, { c: '#4a3020' });
    for (let i = 0; i < 6; i++) sph(m.felt, .13, x - side * rr(.45, .7), .62, z + rr(-1, 1), { c: pick(['#d8382c', '#f2a02a', '#7aa83a', '#8a3a8a']), seg: 10 }); box(m.planks, .55, .5, 2.2, x - side * .55, 0, z, { c: '#9a6a38' }); };
  const rail = (x, z, len, c) => { for (let k = 0; k <= len; k += 1.3) cyl(m.metal, .04, .05, .95, x, 0, z - k, { c }); for (const y of [.55, .95]) box(m.metal, .08, .07, len, x, y, z - len / 2, { c }); };
  const pipes = (x, y, c) => { b.tube(m.metal, [[x, y, z0], [x, y, z1]], .11, { c, n: 4, seg: 10 }); for (let z = z0; z > z1; z -= 2.6) b.tor(m.metal, .12, .03, x, y, z, { c: '#3a3d44' }); };
  const spool = (x, y, z, s, c) => { cyl(m.planks, .5 * s, .5 * s, .1 * s, x, y, z, { c: '#d6a86a' }); cyl(m.felt, .36 * s, .36 * s, .7 * s, x, y + .1 * s, z, { c }); for (let i = 0; i < 6; i++) b.tor(m.felt, .365 * s, .022 * s, x, y + (.16 + i * .11) * s, z, { rx: PI / 2, c: col(c, 1.18) }); cyl(m.planks, .5 * s, .5 * s, .1 * s, x, y + .8 * s, z, { c: '#d6a86a' }); };
  const bunting = (z, y) => { const pts = []; for (let i = 0; i <= 8; i++) { const x = -W + i * (W / 4); pts.push([x, y - Math.sin(i / 8 * PI) * .5, z]); } thread(pts, '#efe6d2', .02); for (let i = 1; i < 16; i++) { const k = i / 16, x = -W + k * 2 * W; b.poly(m.felt, [[-.16, 0], [.16, 0], [0, -.32]], .012, { x, y: y - Math.sin(k * PI) * .5, z, c: pick(['#e0483c', '#f2c23e', '#3f9a8a', '#f08aa4', '#4f7ad0']) }); } };
  const skyline = (c1, c2, lit, far = z1 - 14) => { for (let x = -34; x < 34; x += rr(2.6, 4.4)) { const h = rr(3, 13), zz = far - rr(0, 12), w = rr(2, 3.6); box(m.paint, w, h, 2, x, -1, zz, { c: R() < .5 ? c1 : c2 }); if (lit) for (let y = 1; y < h - 1; y += .9) for (let k = -w / 2 + .4; k < w / 2 - .2; k += .6) if (R() < .28) box(m.lit, .22, .3, .02, x + k, y - 1, zz + 1.02, { c: '#ffd890', r: 0 }); } };
  /* the edge of each stretch: an arch or gate to walk under, so progress reads */
  const gate = (z, c, mm) => { for (const s of [-1, 1]) { box(mm, .7, 3.6, .7, s * (W - .1), 0, z, { c }); box(m.stone, .9, .3, .9, s * (W - .1), 3.6, z, { c: '#d8ccb4' }); } };

  if (id === 'tower') {
    const roomC = [['#8a6a58', '#e8dcc0'], ['#4a5668', '#b8c4cc'], ['#7a2c30', '#d8b870']][si];
    floor(si === 2 ? m.wood : m.stone, si === 1 ? m.metal : m.stone, ['#e6d8bc', '#8a929a', '#c89058'][si], ['#c0a878', '#6a727a', '#a87040'][si], si === 1 ? 2.2 : 1.9);
    if (si !== 1) box(m.rug, 3.4, .02, L + 6, 0, .002, -L / 2 + 2, { c: '#c03a3a', r: 0 });
    for (let z = z0 - 2; z > z1; z -= 3.25) for (const s of [-1, 1]) { const x = s * (W + .35);
      box(m.plaster, .6, 4.4, 3.2, x + s * .2, 0, z, { c: roomC[1] }); box(m.planks, .68, 1.0, 3.22, x + s * .2, 0, z, { c: roomC[0] }); box(m.planks, .8, .14, 3.24, x + s * .2, 1.0, z, { c: '#4a3020' });
      cyl(m.stone, .24, .28, 4.4, x - s * .15, 0, z + 1.62, { c: '#efe4cc' }); box(m.metal, .62, .16, .62, x - s * .15, 3.9, z + 1.62, { c: '#d0a84a' });
      if (si === 1) { box(m.metal, .15, 2.7, 1.8, x - s * .12, 0, z, { c: '#aab2ba' }); box(m.metal, .17, 2.7, .05, x - s * .14, 0, z, { c: '#3a3f48' }); box(m.lit, .06, .16, .4, x - s * .14, 2.9, z, { c: '#ffb040' }); }
      else if (R() < .5) { box(m.metal, .08, 1.3, 1.1, x - s * .12, 1.6, z, { c: '#c8a050' }); box(m.felt, .1, 1.08, .9, x - s * .13, 1.71, z, { c: pick(['#3a6a8a', '#7a4a6a', '#4a7a4a']) }); sph(m.felt, .2, x - s * .2, 2.1, z, { c: '#e8d8b8', sx: .25 }); for (const k of [-1, 1]) sph(m.felt, .07, x - s * .2, 2.3, z + k * .15, { c: '#e8d8b8', sx: .25 }); }
      else { box(m.paint, .1, 2.2, 1.6, x - s * .12, 1.1, z, { c: '#f0e6d0' }); box(m.lit, .12, 2.0, 1.4, x - s * .13, 1.2, z, { c: si === 2 ? '#e89a60' : '#f0c890' }); for (const k of [-.35, .35]) box(m.paint, .14, 2.0, .06, x - s * .14, 1.2, z + k, { c: '#f0e6d0' }); } }
    for (let z = -2; z > z1; z -= 6.5) { for (const s of [-1, 1]) { cyl(m.planks, .3, .22, .5, s * (W - .4), 0, z, { c: '#a85a3a' }); bush(s * (W - .4), z, .5, '#3f7a4a'); } sph(m.lit, .2, 0, 6.6, z - 1.5, { c: '#ffe0a8' }); b.tor(m.metal, .42, .05, 0, 6.6, z - 1.5, { rx: PI / 2, c: '#d0a84a' }); lamps.push([0, 3.6, z - 1.5, '#ffcf8a', 16, 10]); }
    for (let i = 1; i < n; i++) gate(-i * SEG, '#b89a6a', m.stone);
    /* the far wall: a great round window with the town in it, or the lift doors */
    box(m.plaster, 2 * W + 2, 6, .5, 0, 0, z1 - .2, { c: roomC[1] }); if (si === 1) { box(m.metal, 3.4, 3.2, .2, 0, 0, z1 + .1, { c: '#9aa4ae' }); box(m.metal, .08, 3.2, .24, 0, 0, z1 + .1, { c: '#2a2e36' }); button(0, 4.2, z1 + .2, .55, '#d0a84a', { rx: PI / 2 }); }
    else { button(0, 2.6, z1 + .15, 2.1, '#3a2a20', { rx: PI / 2, mid: 1 }); b.cyl(m.soft, 1.85, 1.85, .05, 0, 2.6, z1 + .42, { c: si === 2 ? '#e8926a' : '#7a90c0', rx: PI / 2, mid: 1, seg: 40 }); for (let x = -1.5; x < 1.5; x += .42) { const h = rr(.6, 2.0); box(m.paint, .36, h, .05, x, .95, z1 + .46, { c: '#2a2a44', r: 0 }); } for (let k = 0; k < 4; k++) box(m.planks, .08, 3.8, .08, 0, .7, z1 + .5, { c: '#3a2a20', rz: k * PI / 4, mid: 0, y: 2.6 }); }
    spool(-4.2, 0, z1 + 1.4, 2.2, '#c2458a'); spool(4.3, 0, z1 + 1.2, 1.7, '#2f9a86');
  } else if (id === 'market') {
    floor(m.cobble, m.pebble, ['#e2d4bc', '#d2c2aa', '#c8bca4'][si], '#d0ccc4'); litter(['#e8d8a8', '#c0603a', '#6a9a3a', '#f0f0e8'], 110);
    for (const s of [-1, 1]) box(m.stone, .9, .14, z0 - z1, s * (W - .25), 0, (z0 + z1) / 2, { c: '#cfc6b4' });
    for (let z = z0 - 2; z > z1; z -= 3.6) for (const s of [-1, 1]) { house(s * (W + 2.6), z, 3.4, rr(3.8, 6.2), 3.5, pick(['#d98a62', '#e8c070', '#9ab8a8', '#c87a7a', '#e8e0cc', '#8aa0c8']), pick(['#8a3a30', '#3a4a5a', '#5a6a4a']), s); if (R() < .85) shopfront(z, s, ''); }
    for (let z = -6; z > z1; z -= 9) { bunting(z, 5.2); lamp(-W + .55, z - 3, 3.1, '#fff0c8', '#2a4a44'); }
    if (si === 1) for (let z = -4; z > z1; z -= 4) for (const s of [-1, 1]) { cyl(m.metal, .06, .06, 4.6, s * (W - .15), 0, z, { c: '#2a4a44' }); for (let k = -3; k <= 3; k++) box(m.felt, 1.5, .05, .55, s * (W - .8), 4.3 - .25, z + k * .55, { c: k % 2 ? '#f4ead6' : '#c0453a', rz: s * .25 }); }
    if (si === 2) for (let z = -5; z > z1; z -= 7.5) { const s = R() < .5 ? -1 : 1; crate(s * (W - .4), z, .8, 0, rr(0, 1)); crate(s * (W - .4), z - .9, .75); crate(s * (W - .45), z - .4, .62, .8, .5); }
    /* a great button clock at the end of the street */
    box(m.brick, 3.2, 9, 3, 0, 0, z1 - 3, { c: '#c8705a' }); button(0, 6.6, z1 - 1.4, 1.35, '#f4ecd8', { rx: PI / 2, mid: 1 }); for (const [x, y] of [[-.35, .35], [.35, .35], [-.35, -.35], [.35, -.35]]) button(x, 6.6 + y, z1 - 1.2, .16, '#7a2c30', { rx: PI / 2, mid: 1 }); b.cyl(m.slate, 0, 2.5, 2.4, 0, 10.2, z1 - 3, { c: '#3a4a5a', seg: 4, ry: PI / 4 });
    skyline('#8aa0b8', '#a8b4c0', false, z1 - 16);
    if (si === 2) { box(m.paint, 2.6, 2.2, 5, -W + 1.4, .55, -L + 6, { c: '#c8502a' }); box(m.paint, 2.4, 1.6, 1.6, -W + 1.4, .55, -L + 9.4, { c: '#e8b02a' }); box(m.glass, 2.0, .7, .1, -W + 1.4, 1.3, -L + 10.22, { c: '#6a90a8' }); for (const zz of [4.5, 7.5, 9.6]) for (const sx of [-1.3, 1.3]) b.cyl(m.felt, .55, .55, .34, -W + 1.4 + sx, .55, -L + zz, { c: '#222026', rz: PI / 2, mid: 1, seg: 20 }); }
  } else if (id === 'park') {
    floor(m.grass, m.dirt, ['#6fa050', '#5f9050', '#689858'][si], '#8a7a58'); box(m.pebble, 3.6, .03, z0 - z1, si === 1 ? .6 : 0, .001, (z0 + z1) / 2, { c: '#cbbfa4', r: 0 });
    for (let i = 0; i < some(420); i++) { const x = rr(-W - 3, W + 3), z = rr(z1 - 2, z0); if (Math.abs(x) < 2.4) continue; for (let k = 0; k < 3; k++) b.cyl(m.felt, 0, .035, rr(.14, .32), x + rr(-.15, .15), 0, z + rr(-.15, .15), { c: col('#77ad4a', rr(.8, 1.25)), seg: 4, rz: rr(-.3, .3) }); if (R() < .12) sph(m.felt, .055, x, .26, z, { c: pick(['#f0e8f0', '#f2c23e', '#e8789a', '#9a8ae8']), seg: 8 }); }
    for (const s of [-1, 1]) rail(s * W, z0, z0 - z1, '#1c2030');
    for (let z = z0 - 1; z > z1 - 8; z -= 2.6) for (const s of [-1, 1]) { tree(s * (W + rr(1.4, 3)), z + rr(-1, 1), rr(1.8, 3.2), '#3f6a48'); if (R() < .5) bush(s * (W + .6), z, rr(.4, .8), '#356040'); if (R() < .35) tree(s * (W + rr(5, 8)), z, rr(2.5, 4), '#2c4a3c'); }
    for (let z = -3; z > z1; z -= 7) { const s = Math.round(-z / 7) % 2 ? 1 : -1; lamp(s * (W - .7), z, 2.8, '#ffb85a'); box(m.planks, .55, .1, 1.8, -s * (W - .55), .45, z - 2, { c: '#8a5a30' }); box(m.planks, .1, .55, 1.8, -s * (W - .25), .55, z - 2, { c: '#8a5a30' }); for (const k of [-.75, .75]) box(m.metal, .5, .45, .08, -s * (W - .55), 0, z - 2 + k, { c: '#22242c' }); }
    /* lanterns on a line, and a moon like a shirt button */
    for (let z = -8; z > z1; z -= 11) { const pts = []; for (let i = 0; i <= 6; i++) pts.push([-W + i * W / 3, 5.3 - Math.sin(i / 6 * PI) * .7, z]); thread(pts, '#3a2a20', .018); for (let i = 1; i < 6; i++) { const x = -W + i * W / 3, y = 5.3 - Math.sin(i / 6 * PI) * .7 - .3; sph(m.lit, .2, x, y, z, { c: pick(['#ffb040', '#ff7a50', '#ffd860']), sy: 1.25 }); cyl(m.metal, .1, .1, .06, x, y + .22, z, { c: '#4a2a20' }); } lamps.push([0, 3.4, z, '#ff9a50', 10, 9]); }
    button(-9, 11, z1 - 22, 2.4, '#f4f0dc', { rx: PI / 2, mid: 1 }); for (const [x, y] of [[-.6, .6], [.6, .6], [-.6, -.6], [.6, -.6]]) button(-9 + x, 11 + y, z1 - 21.6, .28, '#8a90b0', { rx: PI / 2, mid: 1 });
    if (si === 1) { const z = z1 - 4; cyl(m.stone, 4.2, 4.4, .5, 0, 0, z, { c: '#b8ac98', seg: 8 }); for (let i = 0; i < 8; i++) cyl(m.paint, .12, .14, 3.2, Math.cos(i * PI / 4) * 3.6, .5, z + Math.sin(i * PI / 4) * 3.6, { c: '#f4ecd8' }); b.cyl(m.slate, .2, 4.4, 2.2, 0, 4.8, z, { c: '#2f6a5a', seg: 8 }); sph(m.lit, .4, 0, 3.4, z, { c: '#ffd890' }); lamps.push([0, 3, z + 3, '#ffd890', 22, 12]); }
    else if (si === 2) { cyl(mat('plain', { rough: .05, metal: .7, env: 2, wear: 0, snow: 0 }), 7, 7, .06, 0, 0, z1 - 7.5, { c: '#3a5a8a', seg: 40 }); for (let i = 0; i < 22; i++) { const a = rr(0, TAU), d = rr(2, 6.4); cyl(m.felt, .32, .32, .03, Math.cos(a) * d, .06, z1 - 7.5 + Math.sin(a) * d, { c: '#3f7a48', seg: 9 }); } for (const [x, zz] of [[-2, -5], [2.4, -8], [.6, -10]]) { sph(m.felt, .35, x, .3, z1 + zz, { c: '#f2c23e', sz: 1.3 }); sph(m.felt, .2, x, .62, z1 + zz + .3, { c: '#f2c23e' }); b.cyl(m.felt, 0, .07, .18, x, .6, z1 + zz + .52, { c: '#e8821a', rx: PI / 2, mid: 1 }); movers.push([x, .5, z1 + zz]); } }
    else for (const s of [-1, 1]) { box(m.stone, 1.3, 4.6, 1.3, s * 3, 0, z1 - 1, { c: '#8a8a98' }); sph(m.lit, .35, s * 3, 5, z1 - 1, { c: '#ffc060' }); for (let k = 0; k < 5; k++) cyl(m.metal, .05, .05, 4, s * (.3 + k * .5), 0, z1 - 1, { c: '#1c2030' }); }
    const px = si === 1 ? .6 : 0; for (let z = z0; z > z1; z -= .7) for (const k of [-1, 1]) box(m.stone, .26, .07, .6, px + k * 1.92, 0, z, { c: col('#b8ae9c', rr(.85, 1.1)), ry: rr(-.08, .08) });
    for (let z = -2; z > z1; z -= 5.5) for (const s of [-1, 1]) { const zz = z + rr(-1, 1); box(m.planks, .5, .14, 2.2, s * (W - .3), 0, zz, { c: '#6a4a30' }); for (let i = 0; i < some(14); i++) { const fx = s * (W - .3) + rr(-.17, .17), fz = zz + rr(-1, 1), h = rr(.18, .34); cyl(m.felt, .015, .015, h, fx, .12, fz, { c: '#4a7a3a', seg: 4 }); sph(m.felt, rr(.06, .1), fx, .12 + h, fz, { c: pick(['#ff8ab0', '#ffd24a', '#f4f0ff', '#b08aff', '#ff6a5a']), seg: 8 }); } }
    litter(['#d8902a', '#b8502a', '#c8b040', '#8a9a3a'], 150);
    for (let i = 0; i < some(70); i++) sph(m.lit, .035, pick([-1, 1]) * rr(W - 1, W + 4), rr(.5, 3), rr(z1, 2), { c: '#d8ff80', seg: 6 });
    for (let z = -6; z > z1; z -= 8) { const s = R() < .5 ? -1 : 1, x = s * (W - .9); cyl(m.felt, .07, .1, .24, x, 0, z, { c: '#efe6d2', seg: 8 }); sph(m.felt, .2, x, .26, z, { c: '#d8382c', sy: .6, seg: 12 }); for (let i = 0; i < 5; i++) sph(m.felt, .035, x + rr(-.14, .14), .36, z + rr(-.14, .14), { c: '#fff6e8', seg: 6 }); }
  } else if (id === 'under') {
    if (si === 1) { floor(m.deck, m.metal, '#8a8f88', '#70787a', 2.0);
      for (let z = z0 - 1; z > z1; z -= 3) for (const s of [-1, 1]) { const x = s * (W + .15); box(m.paint, .3, 1.15, 3, x, 0, z, { c: '#8a2f3a' }); box(m.paint, .3, .9, 3, x, 3.0, z, { c: '#d8d0bc' }); box(m.metal, .34, 2.0, .34, x, 1.1, z - 1.5, { c: '#aab0b6' }); box(m.felt, .75, .42, 2.3, s * (W - .35), .3, z - .1, { c: '#2f7a6a', r: .12 }); box(m.felt, .25, .8, 2.3, s * (W - .05), .6, z - .1, { c: '#2f7a6a', r: .1 }); b.tube(m.metal, [[s * (W - .9), 0, z + 1.4], [s * (W - .9), 3.4, z + 1.4]], .035, { c: '#d0b04a' }); }
      for (let z = -1; z > z1; z -= 2.2) { for (const s of [-1, 1]) box(m.lit, .2, .08, 1.3, s * (W - .5), 4.1, z, { c: '#e8fff0' }); } for (let z = -3; z > z1; z -= 6) lamps.push([0, 3.6, z, '#e8fff0', 11, 8]);
      /* the tunnel going by outside the windows */
      for (const s of [-1, 1]) for (let z = z0; z > z1 - 10; z -= 1.8) box(m.lit, .06, .1, .5, s * (W + 3 + rr(0, 1)), rr(1.2, 2.8), z, { c: pick(['#ffd060', '#60e0ff', '#ff6080']), r: 0 });
      box(m.paint, 2 * W + .5, 4.4, .3, 0, 0, z1 - .15, { c: '#d8d0bc' }); box(m.metal, 1.8, 2.8, .1, 0, 0, z1 + .05, { c: '#8a9098' }); box(m.glass, 1.2, 1.1, .1, 0, 1.4, z1 + .12, { c: '#243040' });
      for (let i = 1; i < n; i++) for (const s of [-1, 1]) box(m.paint, 2.6, 4.4, .3, s * (W - 1.0), 0, -i * SEG, { c: '#c8c0ac' });
    } else {
      floor(m.stone, m.pebble, si ? '#8a9488' : '#aab6a4', '#6a746c', 1.6); litter(['#d8d0b0', '#8a5a40', '#c8c8c0'], 120);
      box(m.paint, .28, .012, z0 - z1, -(HALF - .15), .002, (z0 + z1) / 2, { c: '#e8c02a', r: 0 });
      /* right: tiled wall and posters. left: the drop to the rails, with a train standing in it */
      for (let z = z0 - 1; z > z1; z -= 2) { const x = W + .35; box(m.plaster, .5, 4.6, 2, x, 0, z, { c: '#d8e8d8' }); for (let y = .2; y < 1.9; y += .34) box(m.paint, .06, .3, 1.94, x - .28, y, z, { c: (y * 3 | 0) % 2 ? '#2f7a5a' : '#3a8a68' }); if (R() < .4) { box(m.paint, .08, 1.3, 1.1, x - .3, 2.1, z, { c: pick(['#e8b040', '#c04a6a', '#3a70b0']) }); spool(x - .34, 2.3, z, .5, pick(['#f4ecd8', '#2a2a40'])); } }
      for (let z = z0; z > z1; z -= 5.2) { box(m.paint, .2, 2.0, 4.8, -W - 2.2, .2, z, { c: si ? '#2f5a9a' : '#b0b8c0' }); box(m.paint, .24, .3, 4.82, -W - 2.2, 1.0, z, { c: '#c0453a' }); for (let k = -1.6; k <= 1.6; k += 1.05) box(R() < .6 ? m.lit : m.glass, .1, .65, .8, -W - 2.08, 1.35, z + k, { c: '#ffe8b0' }); box(m.metal, .5, .12, 5.2, -W - .9, -.25, z, { c: '#8a6a50' }); box(m.metal, .5, .12, 5.2, -W - 1.9, -.25, z, { c: '#8a6a50' }); }
      for (let z = -4; z > z1; z -= 6) { cyl(m.paint, .3, .3, 4.4, -(W - .1), 0, z, { c: '#2f7a5a', seg: 14 }); box(m.lit, 1.2, .1, .3, W - .2, 4.4, z - 2, { c: '#d8ffe8' }); lamps.push([1.5, 3.8, z - 2, '#d8ffe8', 14, 10]); box(m.planks, .5, .12, 1.8, W - .5, .45, z - 3, { c: '#3a66a0' }); box(m.metal, .4, .45, 1.5, W - .5, 0, z - 3, { c: '#30343c' }); }
      for (let y = 0; y < 2; y++) b.tor(m.brick, 6 + y * .6, .35, 0, .2, z1 - 3 - y, { arc: PI, c: '#4a3a34', ts: 6, seg: 40 }); box(m.paint, 14, 7, .2, 0, -.5, z1 - 6, { c: '#06080a' }); for (const s of [-1, 1]) sph(m.lit, .2, s * .9, 1.6, z1 - 5.6, { c: '#fff0b0' });
      for (let i = 1; i < n; i++) { box(m.paint, 2.2, .6, .12, 0, 3.6, -i * SEG, { c: '#1f4a3a' }); for (const s of [-.6, 0, .6]) button(s, 3.9, -i * SEG + .09, .14, '#f2c23e', { rx: PI / 2, mid: 1 }); }
    }
    if (si !== 1) { for (let z = z0; z > z1; z -= .42) for (const k of [0, .24]) cyl(m.paint, .065, .075, .018, -(HALF - .55) + k, 0, z, { c: '#e8c02a', seg: 8 });
      for (let z = -7; z > z1; z -= 11) { box(m.metal, 2.6, .9, .14, 0, 4.7, z, { c: '#14161a' }); for (const s of [-1.1, 1.1]) box(m.metal, .05, .9, .05, s, 5.6, z, { c: '#40444c' }); for (let r = 0; r < 3; r++) for (let x = -1.1; x < 1.1; x += .17) if (R() < .7) box(m.lit, .11, .12, .02, x, 4.85 + r * .22, z + .08, { c: r === 2 ? '#ffd060' : '#80ffb0', r: 0 });
        button(W - .12, 3.3, z - 4, .55, '#f4f0e4', { rz: PI / 2, mid: 1 }); box(m.metal, .04, .36, .05, W - .2, 3.3, z - 4, { c: '#1a1a20' }); box(m.metal, .04, .05, .28, W - .2, 3.3, z - 3.88, { c: '#1a1a20' }); }
      for (let z = -6; z > z1; z -= 9) { const x = W - .35; box(m.paint, .7, 1.9, 1.1, x, 0, z, { c: pick(['#c0453a', '#2f66a8', '#d89a2a']) }); box(m.lit, .04, 1.0, .8, x - .37, .7, z, { c: '#bfe8ff' }); for (let y = .85; y < 1.6; y += .28) for (let k = -.28; k <= .3; k += .28) sph(m.felt, .08, x - .42, y, z + k, { c: pick(['#e0483c', '#f2c23e', '#3f9a8a', '#f08aa4']), seg: 8 });
        for (let i = 0; i < 3; i++) box(m.felt, .42, .3 + .12 * (i % 2), .6, W - .3, 0, z - 1.3 - i * .55, { c: pick(['#8a4a2a', '#2f5a6a', '#6a3a6a', '#b8902a']), ry: rr(-.2, .2), r: .06 }); } }
    pipes(-W - .1, 3.9, '#8a6a3a'); pipes(-W - .1, 3.55, '#5a6a70');
  } else if (id === 'docks') {
    floor(si === 0 ? m.planks : m.deck, m.planks, ['#b8a48e', '#a8b4b8', '#a09c94'][si], '#7a5a40', si === 0 ? 1.4 : 2.4); litter(['#c8a878', '#e8e0d0', '#6a5040'], 70);
    const sea = mat('plain', { rough: .12, metal: .75, env: 1.8, wear: 0, snow: 0 }); box(sea, 90, .2, L + 70, 0, -1.6, -L / 2, { c: '#6a5a80', r: 0 });
    for (let i = 0; i < some(260); i++) { const s = R() < .5 ? -1 : 1; box(sea, rr(.6, 2), .05, .12, s * rr(W + 1, 30), -1.39, rr(z1 - 30, z0), { c: pick(['#f0a060', '#8a78a8', '#c87a80']), r: 0 }); }
    for (const s of [-1, 1]) { for (let z = z0; z > z1; z -= 2.6) { cyl(m.planks, .18, .2, 2.2, s * (W + .2), -1.5, z, { c: '#6a4a34', seg: 9 }); cyl(m.metal, .2, .2, .08, s * (W + .2), .7, z, { c: '#c0903a' }); } const pts = []; for (let z = z0; z > z1; z -= 1.3) pts.push([s * (W + .2), .52 - ((Math.round((z0 - z) / 1.3)) % 2) * .16, z]); thread(pts, '#d8c8a0', .04); }
    for (let z = -5; z > z1; z -= 8) { const s = R() < .5 ? -1 : 1; crate(s * (W - .35), z, .85, 0, rr(0, .6)); barrel(s * (W - .4), z - 1.1, pick(['#c0453a', '#2f6a8a', '#e0a02a'])); lamp(-s * (W - .4), z - 3, 3.2, '#ffd27a', '#3a3038'); }
    for (let z = -4; z > z1 - 10; z -= 9) for (const s of [-1, 1]) { const x = s * (W + rr(4.5, 8)); if (R() < .55) for (let k = 0; k < 3; k++) box(m.paint, 2.4, 1.2, 5, x, -1 + k * 1.22, z + rr(-.3, .3), { c: pick(['#c0453a', '#2f7a8a', '#e0a02a', '#5a7a3a']) }); else { box(m.paint, 3, 1.8, 7, x, -1.4, z, { c: '#2a2a3a' }); box(m.paint, 2, 1.4, 2.4, x, .4, z - 1.5, { c: '#e8e0d0' }); cyl(m.paint, .3, .35, 1.6, x, 1.8, z - 1.5, { c: '#c0453a' }); } }
    const crane = (x, z) => { for (const dx of [-1.4, 1.4]) box(m.paint, .45, 10, .45, x + dx, -1, z, { c: '#d8902a' }); for (let y = 1; y < 9; y += 1.6) box(m.paint, 3.2, .16, .16, x, y, z, { c: '#d8902a', rz: (y % 3.2 > 1.6 ? .5 : -.5) }); box(m.paint, 11, .6, .6, x - Math.sign(x) * 3.5, 9, z, { c: '#d8902a' }); thread([[x - Math.sign(x) * 7, 9, z], [x - Math.sign(x) * 7, 4.6, z]], '#2a2628', .03); crate(x - Math.sign(x) * 7, z, 1.3, 3.3); };
    crane(W + 3.5, -L * .45); crane(-W - 3.5, -L - 4);
    if (si === 2) for (let i = 1; i < n; i++) gate(-i * SEG, '#d8902a', m.paint);
    button(8, 3.2, z1 - 46, 4, '#ffb050', { rx: PI / 2, mid: 1 }); box(m.paint, 9, 3, 2, -6, -1.4, z1 - 20, { c: '#3a2a48' }); box(m.paint, 3, 2.6, 1.8, -4, 1.4, z1 - 20, { c: '#4a3a58' });
    for (let z = -3; z > z1; z -= 5.5) for (const s of [-1, 1]) { const x = s * (W - .12); cyl(m.metal, .17, .22, .46, x, 0, z, { c: '#2a2c34', seg: 12 }); sph(m.metal, .24, x, .5, z, { c: '#2a2c34', sy: .55 }); for (let i = 0; i < 4; i++) b.tor(m.felt, .36 - i * .04, .05, s * (W - .5), .05 + i * .08, z - 1.6, { rx: PI / 2, c: '#c8a870' }); }
    for (let z = -8; z > z1; z -= 9) for (const s of [-1, 1]) { b.tor(m.felt, .34, .11, s * (W + .42), .5, z + 1.3, { ry: PI / 2, c: '#e8483c' }); const bx = s * rr(W + 1.6, W + 3.4), bz = z + rr(-3, 3); sph(m.paint, .42, bx, -1.25, bz, { c: s > 0 ? '#d8382c' : '#2f8a5a' }); cyl(m.metal, .04, .04, .7, bx, -.9, bz, { c: '#22242c' }); sph(m.lit, .09, bx, -.15, bz, { c: '#ffe070' }); }
    for (let z = -4; z > z1; z -= 7.5) { const s = R() < .5 ? -1 : 1, x = s * (W + .2); sph(m.felt, .2, x, .98, z, { c: '#f4f2ee', sz: 1.35 }); sph(m.felt, .12, x, 1.2, z + .18, { c: '#f4f2ee' }); b.cyl(m.felt, 0, .045, .14, x, 1.19, z + .34, { c: '#f0a020', rx: PI / 2, mid: 1 }); for (const k of [-1, 1]) sph(m.felt, .1, x + k * .17, 1.0, z - .04, { c: '#8a909c', sx: .5, sz: 1.5 }); }
    for (let z = -10; z > z1; z -= 13) { const pts = []; for (let i = 0; i <= 8; i++) pts.push([-W + i * W / 4, 5.6 - Math.sin(i / 8 * PI) * .6, z]); thread(pts, '#2a201c', .018); for (let i = 1; i < 8; i++) sph(m.lit, .11, -W + i * W / 4, 5.45 - Math.sin(i / 8 * PI) * .6, z, { c: pick(['#ffd27a', '#ff9a60', '#ffe8b0']) }); }
  } else if (id === 'rig') {
    floor(m.metal, m.deck, ['#8a949c', '#7a868e', '#6a747c'][si], '#5a646c', 2.0);
    for (const s of [-1, 1]) { for (let z = z0; z > z1; z -= 1.1) box(m.paint, .14, .012, .5, s * (HALF - .05), .002, z, { c: '#e8b820', ry: s * .7, r: 0 }); rail(s * W, z0, z0 - z1, '#d8601a'); }
    const sea = mat('plain', { rough: .1, metal: .7, env: 1.6, wear: 0, snow: 0 }); box(sea, 140, .2, L + 100, 0, -9, -L / 2, { c: '#3a5568', r: 0 }); for (let i = 0; i < some(220); i++) sph(sea, rr(.5, 1.6), rr(-45, 45), -9.2, rr(z1 - 45, z0), { c: '#6a8aa0', sy: .25, seg: 8 });
    for (let z = z0 - 3; z > z1; z -= 7) for (const s of [-1, 1]) { cyl(m.paint, .6, .6, 10, s * (W + .8), -10, z, { c: '#c8961a' }); b.tube(m.metal, [[s * (W + .8), -1, z], [s * (W + .8), -6, z - 7]], .15, { c: '#8a6a20' }); }
    const mill = (x, z, h, rot) => { cyl(m.paint, .14, .34, h, x, 0, z, { c: '#e8eef2' }); sph(m.paint, .28, x, h, z + .12, { c: '#d8382c' }); for (let k = 0; k < 4; k++) { const a = k * PI / 2 + rot; box(m.felt, .4, 1.9, .05, x - Math.sin(a) * 1.05, h + Math.cos(a) * 1.05 - .95, z + .25, { c: k % 2 ? '#f4ecd8' : '#d8e4ec', rz: a }); } };
    for (let z = -6; z > z1 - 6; z -= (si === 1 ? 5 : 12)) { const s = Math.round(-z / 5) % 2 ? 1 : -1; mill(s * (W + 2.4), z, rr(3.4, 5), rr(0, 1)); }
    if (si === 2) { for (let z = -3; z > z1; z -= 3.2) for (const s of [-1, 1]) { box(m.paint, .7, 2.6, 2.6, s * (W + .55), 0, z, { c: '#5a7078' }); for (let y = .7; y < 2.2; y += .55) button(s * (W + .15), y, z + rr(-.8, .8), .18, pick(['#c0453a', '#e8b820', '#3a8a68']), { rz: PI / 2, mid: 1 }); } pipes(-W + .15, 3.2, '#c0603a'); pipes(W - .15, 3.5, '#4a8a9a'); for (let z = -2; z > z1; z -= 8) { barrel(W - .4, z, '#c0453a'); box(m.lit, .2, .2, .2, -W + .1, 2.9, z, { c: '#ff7030' }); lamps.push([-W + .6, 2.8, z, '#ff9a4a', 12, 8]); } }
    else for (let z = -4; z > z1; z -= 9) { const s = R() < .5 ? -1 : 1; barrel(s * (W - .4), z, '#c0453a'); barrel(s * (W - .42), z - .85, '#3a6a9a'); lamp(-s * (W - .4), z - 4, 2.8, '#ff9a4a', '#d8601a'); }
    box(m.paint, 7, 4, 3, 0, 0, z1 - 2.2, { c: '#d8d8d0' }); box(m.paint, 7.4, .3, 3.4, 0, 4, z1 - 2.2, { c: '#d8601a' }); for (let x = -2.4; x <= 2.4; x += 1.2) box(m.lit, .7, .7, .05, x, 2.3, z1 - .68, { c: '#ffd890' }); box(m.metal, 1.6, 2, .1, 0, 0, z1 - .68, { c: '#8a3a2a' }); cyl(m.paint, .3, .5, 6, 2.6, 4, z1 - 2.4, { c: '#d8601a' }); sph(m.lit, .35, 2.6, 10.3, z1 - 2.4, { c: '#ff8a30' });
  } else { /* the Mothworks */
    floor(si === 2 ? m.linen : m.slate, m.metal, ['#c4b4d8', '#b8a4bc', '#d8c8d0'][si], '#4a3a60', 1.8); litter(['#66f0d8', '#d878c0', '#f2c23e'], 70);
    for (const s of [-1, 1]) for (let z = z0 - 1.5; z > z1; z -= 3) {
      if (si < 2) { box(m.metal, .8, 4.6, 2.9, s * (W + .55), 0, z, { c: '#4a3a5a' }); cyl(m.glass, .6, .6, 2.4, s * (W + .1), .5, z, { c: '#3a8a90', seg: 18 }); cyl(m.lit, .3, .3, 1.8, s * (W - .3), .8, z, { c: pick(['#66f0d8', '#d878f0', '#ffb040']) }); for (const y of [.3, 2.9]) cyl(m.metal, .7, .7, .25, s * (W + .1), y, z, { c: '#2a2434' }); if (R() < .5) spool(s * (W - .1), 3.2, z, 1.2, pick(['#c2458a', '#2f9a86', '#e8a02a'])); }
      else { rail(s * W, z + 1.5, 3, '#8a6ab0'); if (R() < .6) spool(s * (W + rr(.8, 2)), -1, z, rr(1.4, 3), pick(['#c2458a', '#2f9a86', '#e8a02a', '#4a70c8'])); }
    }
    for (let z = -5; z > z1; z -= 6) { const s = Math.round(-z / 6) % 2 ? 1 : -1; thread([[-W, 6.6, z], [0, 5.8 + rr(-.3, .3), z - 1.5], [W, 6.8, z - 2]], pick(['#e8589a', '#66f0d8', '#f2e8d0']), .035); lamps.push([s * (W - .6), 2.2, z, pick(['#66f0d8', '#d878f0']), 14, 9]); }
    if (si === 1) for (let z = -8; z > z1; z -= 12) { b.tor(m.metal, 1.3, .14, W + .9, 2.6, z, { ry: PI / 2, c: '#c0903a' }); for (let k = 0; k < 4; k++) box(m.metal, .1, 2.6, .14, W + .9, 1.3, z, { c: '#c0903a', rx: k * PI / 4 }); }
    /* the cocoon */
    const cz = z1 - 5; sph(m.felt, 3.2, 0, 3.4, cz, { c: '#e8dcc8', sy: 1.45, seg: 30 }); for (let i = 0; i < 26; i++) b.tor(m.felt, 3.22 * Math.sqrt(Math.max(.12, 1 - ((i - 13) / 14.5) ** 2)), .09, 0, 3.4 + (i - 13) * .33, cz, { rx: PI / 2 + rr(-.16, .16), ry: rr(-.1, .1), c: col('#f4ead8', rr(.85, 1.05)), seg: 40 }); sph(m.lit, .6, 0, 3.2, cz + 3.0, { c: '#ffb8e8', sy: 1.5 }); lamps.push([0, 3, cz + 5, '#ffb8e8', 26, 14]);
    for (const s of [-1, 1]) for (let k = 0; k < 3; k++) thread([[s * 2.6, 4 + k, cz], [s * (6 + k), 7 - k * 1.5, cz + 3], [s * (9 + k), -1, cz + 6]], '#e8dcc8', .06);
    for (let i = 0; i < some(70); i++) sph(m.lit, .05, rr(-18, 18), rr(3, 14), z1 - rr(8, 22), { c: '#e8d8ff', seg: 6 });
    skyline('#1c1030', '#2a1840', true, z1 - 22);
  }
  if (id === 'tower' || id === 'under') { /* indoors: a skirting beyond the walls so no edge of the world shows */ box(m.paint, 12, .2, L + 30, -(W + 7), -1, -L / 2, { c: '#14100e', r: 0 }); box(m.paint, 12, .2, L + 30, W + 7, -1, -L / 2, { c: '#14100e', r: 0 }); }
  else if (id === 'market' || id === 'park' || id === 'works') box(id === 'park' ? m.grass : id === 'market' ? m.cobble : m.slate, 90, .3, L + 90, 0, -.72, -L / 2 - 10, { c: id === 'park' ? '#2f5038' : id === 'market' ? '#8a8478' : '#241830', r: 0 });
  /* behind the start */
  if (id !== 'rig' && id !== 'docks') for (const s of [-1, 1]) box(m.brick, 3, 1.4, .6, s * (W - .8), 0, z0 + .2, { c: '#8a6a5a' });

  const proto = b.proto(), group = new THREE.Group();
  for (const q of proto.parts) { const mesh = new THREE.Mesh(q.geo, q.mat); mesh.castShadow = !q.mat.transparent && !q.mat.isMeshBasicMaterial; mesh.receiveShadow = true; mesh.matrixAutoUpdate = false; group.add(mesh); }
  const look = Object.assign({}, LOOK[id]); const [sc, si0, d] = look.sun; const dir = d.slice(); if (si === 1) { dir[0] *= -1; dir[1] *= 1.3; } if (si === 2) { dir[1] *= .65; dir[2] = -Math.abs(dir[2]) - 2; } look.sun = [sc, si0 * (si === 2 ? 1.1 : 1), dir]; look.exp *= si === 2 ? .96 : si === 1 ? 1.03 : 1;
  return { group, lamps, movers, look, free() { group.traverse(o => o.geometry && o.geometry.dispose()); } };
}

/* sky: a painted dome, two colours meeting at the horizon */
export function skyDome(top, low) {
  const g = new THREE.SphereGeometry(95, 24, 16), p = g.attributes.position, c = new Float32Array(p.count * 3), a = new THREE.Color(top), l = new THREE.Color(low), q = new THREE.Color();
  for (let i = 0; i < p.count; i++) { q.copy(l).lerp(a, Math.pow(Math.max(0, p.getY(i) / 95), .55)); c.set([q.r, q.g, q.b], i * 3); }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false, depthWrite: false })); m.renderOrder = -10; return m;
}

/* things to break, things to pick up, things in flight */
export function propMesh(kind, place) {
  const b = new B(), m = P();
  if (kind === 0) { b.box(m.planks, .85, .85, .85, 0, 0, 0, { c: '#d8a05a' }); for (const y of [.02, .74]) b.box(m.planks, .9, .1, .9, 0, y, 0, { c: '#8a5a30' }); b.box(m.planks, .09, 1.05, .04, 0, -.1, .45, { c: '#8a5a30', rz: .75 }); }
  else if (kind === 1) { b.lathe(m.paint, [[0, 0], [.22, 0], [.42, .3], [.36, .7], [.18, .88], [.27, 1.0], [.2, 1.0], [0, .9]], 0, 0, 0, { c: ['#3f8ac0', '#c0506a', '#e0a030'][place % 3], seg: 24 }); b.tor(m.paint, .41, .03, 0, .38, 0, { rx: PI / 2, c: '#f4ecd8' }); }
  else { b.cyl(m.metal, .36, .32, .85, 0, 0, 0, { c: '#7a9a8a', seg: 20 }); b.cyl(m.metal, .41, .41, .09, 0, .85, 0, { c: '#5a7a6a', seg: 20 }); b.tor(m.metal, .1, .03, 0, .97, 0, { c: '#3a4a44', arc: PI }); }
  return pm(b);
}
export function treatMesh(kind) {
  const b = new B(), m = P();
  if (kind === 'cake') { b.cyl(m.felt, .26, .26, .2, 0, 0, 0, { c: '#e8c080' }); b.cyl(m.felt, .27, .27, .07, 0, .2, 0, { c: '#f8e8ec' }); b.sph(m.paint, .08, 0, .33, 0, { c: '#d8283c' }); }
  else if (kind === 'cookie') { b.cyl(m.felt, .24, .24, .08, 0, .02, 0, { c: '#c88a48' }); for (let i = 0; i < 6; i++) b.sph(m.paint, .035, Math.cos(i * 1.9) * .13, .11, Math.sin(i * 2.3) * .13, { c: '#4a2a1a' }); }
  else { b.cyl(glow(1.5), .25, .25, .07, 0, .25, 0, { c: '#ffd23a', rx: PI / 2, mid: 1, seg: 24 }); for (const [x, y] of [[-.07, .07], [.07, .07], [-.07, -.07], [.07, -.07]]) b.cyl(m.paint, .03, .03, .1, x, .25 + y, 0, { c: '#8a5a10', rx: PI / 2, mid: 1 }); }
  return pm(b);
}
export function shotMesh(kind) {
  const b = new B(), m = P();
  if (kind === 'button') { b.cyl(glow(2), .14, .14, .06, 0, 0, 0, { c: '#ffe060', mid: 1 }); }
  else if (kind === 'barrel') { b.cyl(m.paint, .34, .34, .72, 0, 0, 0, { c: '#c0453a', rz: PI / 2, mid: 1, seg: 18 }); for (const x of [-.22, .22]) b.tor(m.metal, .35, .03, x, 0, 0, { ry: PI / 2, c: '#55585f' }); }
  else if (kind === 'yarn') { b.sph(m.felt, .19, 0, 0, 0, { c: '#d8486a' }); for (let i = 0; i < 4; i++) b.tor(m.felt, .185, .02, 0, 0, 0, { rx: i, ry: i * 1.7, c: '#f07890' }); }
  else { b.cyl(glow(1.3), .12, .12, .26, 0, 0, 0, { c: '#ff5a4a', rz: PI / 2, mid: 1 }); for (const x of [-.16, .16]) b.cyl(m.planks, .18, .18, .06, x, 0, 0, { c: '#f0c888', rz: PI / 2, mid: 1 }); }
  return pm(b);
}
function pm(b) { const g = new THREE.Group(); for (const q of b.proto().parts) { const m = new THREE.Mesh(q.geo, q.mat); m.castShadow = !q.mat.isMeshBasicMaterial; m.receiveShadow = true; g.add(m); } return g; }
