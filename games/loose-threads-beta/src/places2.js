/* Loose Threads Beta, part two: seven more places. Each builder gets the same kit of parts as the first seven.
   Produced by Jack Orville Rose Jr. */
import { col, TAU, glow, mat } from '../gfx/kit.js';
import { SEG, HALF } from './fight.js';
const PI = Math.PI;

export const LOOK2 = {
  bakery:  { sky: ['#3a2418', '#c88a50'], sun: ['#ffe0b0', 2.5, [-5, 10, 4]], hemi: ['#ffe8c8', '#7a5238', 1.1], fog: ['#5a3a28', 24, 64], exp: 1.08, lamp: '#ffc070' },
  roofs:  { sky: ['#1c1c4a', '#ff8a5a'], sun: ['#ffb888', 3.0, [-9, 7, -2]], hemi: ['#b0b8ff', '#6a4860', 1.25], fog: ['#6a466a', 26, 82], exp: 1.08, lamp: '#ffd27a' },
  frost:   { sky: ['#6a90c0', '#e8f2ff'], sun: ['#fff4e8', 2.5, [6, 9, 3]], hemi: ['#e0eeff', '#8a98b0', 1.1], fog: ['#c8dcf0', 24, 70], exp: .9, lamp: '#ffd890' },
  fair:    { sky: ['#140a30', '#6a2a7a'], sun: ['#d0c0ff', 2.4, [-6, 11, 2]], hemi: ['#b0a0ff', '#5a3a60', 1.7], fog: ['#3a1c5a', 24, 70], exp: 1.45, lamp: '#ffd060' },
  library: { sky: ['#140e0a', '#4a3420'], sun: ['#ffe4b8', 2.3, [4, 10, 3]], hemi: ['#f0dcc0', '#5a4230', 1.15], fog: ['#2a1c12', 20, 58], exp: 1.25, lamp: '#ffd890' },
  garden:  { sky: ['#5aa8e0', '#e8f8d8'], sun: ['#fff6d0', 3.2, [8, 12, 2]], hemi: ['#d8f0ff', '#6a8a50', 1.0], fog: ['#c8e8d0', 30, 85], exp: .96, lamp: '#fff0c0' },
  palace:  { sky: ['#10061c', '#8a1a4a'], sun: ['#ffd8f0', 2.8, [-4, 10, -2]], hemi: ['#d0b0ff', '#5a2a48', 1.7], fog: ['#3a1030', 22, 66], exp: 1.4, lamp: '#ff80c0' }
};

export const BUILD = {
  bakery({ m, box, cyl, sph, floor, litter, button, lamps, R, rr, pick, W, z0, z1, L, si, b }) {
    floor(m.wood, m.stone, ['#d8b080', '#e8d8c0', '#c89868'][si], '#a87848', 1.7); litter(['#f8f0e0', '#c88a48', '#e8c080'], 150);
    for (let z = z0 - 2; z > z1; z -= 4.2) for (const s of [-1, 1]) { const x = s * (W + .5);
      box(m.brick, 1, 4.4, 4.1, x + s * .3, 0, z, { c: ['#b86a4a', '#a85a48', '#c87a50'][si] });
      if (R() < .5) { sph(m.brick, 1.15, x - s * .1, 0, z, { c: '#8a4a36', sy: 1.3, sx: .55 }); sph(m.lit, .7, x - s * .5, .7, z, { c: '#ff8a20', sx: .2, sy: .8 }); cyl(m.brick, .28, .34, 2.4, x + s * .1, 1.4, z, { c: '#8a4a36' }); lamps.push([s * (W - .8), 1.6, z, '#ff8a30', 14, 8]); }
      else for (let y = .9; y < 3.4; y += .85) { box(m.planks, .5, .08, 3.6, x - s * .3, y, z, { c: '#8a5a30' }); for (let k = -1.5; k <= 1.5; k += .6) { const t = R(); if (t < .4) sph(m.felt, .22, x - s * .3, y + .2, z + k, { c: '#c8883a', sy: .65, sz: 1.3 }); else if (t < .7) { cyl(m.felt, .2, .24, .26, x - s * .3, y + .08, z + k, { c: pick(['#f8c8d8', '#f8f0d8', '#b8e0d0']) }); sph(m.paint, .07, x - s * .3, y + .42, z + k, { c: '#d8283c' }); } else cyl(m.glass, .17, .17, .4, x - s * .3, y + .08, z + k, { c: pick(['#e8a0b0', '#f0d080', '#a0c8e0']) }); } } }
    for (let z = -5; z > z1; z -= 9) { for (const s of [-1, 1]) for (let i = 0; i < 3; i++) sph(m.felt, .42 - i * .05, s * (W - .25), .3 + i * .5, z + i * .12, { c: col('#e8dcc0', 1 - i * .05), sy: .85 }); cyl(m.lit, .35, .5, .35, 0, 6.2, z, { c: '#ffd890' }); lamps.push([0, 4, z, '#ffc878', 18, 11]); }
    box(m.brick, 2 * W + 2, 6.5, .6, 0, 0, z1 - .4, { c: '#9a5a40' });
    const z = z1 + .1; cyl(m.felt, 1.9, 2.0, 1.1, 0, 0, z + .9, { c: '#f8c8d8', seg: 30 }); cyl(m.felt, 1.35, 1.4, 1.0, 0, 1.1, z + .9, { c: '#f8f0e0', seg: 26 }); cyl(m.felt, .8, .85, .9, 0, 2.1, z + .9, { c: '#c8a0e0', seg: 22 }); sph(m.paint, .34, 0, 3.3, z + .9, { c: '#d8283c' }); for (let i = 0; i < 18; i++) { const a = i / 18 * TAU; sph(m.felt, .14, Math.cos(a) * 1.9, 1.12, z + .9 + Math.sin(a) * 1.9, { c: '#fff6f0' }); }
  },
  roofs({ m, box, cyl, sph, floor, litter, thread, lamp, skyline, button, R, rr, pick, W, z0, z1, L, si, b }) {
    floor(m.stone, m.planks, ['#f0c0b0', '#c8c0ec', '#f4cca0'][si], '#a07880', 1.6); litter(['#d8902a', '#6a5a70'], 60);
    for (const s of [-1, 1]) { box(m.brick, .5, .75, z0 - z1, s * (W + .15), 0, (z0 + z1) / 2, { c: '#a85a48' }); box(m.stone, .66, .14, z0 - z1, s * (W + .15), .75, (z0 + z1) / 2, { c: '#cfc0b0' }); }
    for (let z = z0 - 1; z > z1; z -= 4.6) for (const s of [-1, 1]) { const x = s * (W + rr(2, 4.5)), h = rr(-1, 1.6); box(pick([m.brick, m.plaster]), 3.4, 4, 3.8, x, h - 4, z, { c: pick(['#c87a5a', '#8a6a9a', '#6a8aa0', '#d8a870']) }); b.cyl(m.slate, 0, 2.6, 1.7, x, h + .85, z, { c: pick(['#4a3a50', '#8a3a30', '#3a5a5a']), seg: 4, ry: PI / 4 });
      if (R() < .7) { box(m.brick, .6, 2.2, .6, x - s * 1.2, h, z + 1, { c: '#8a4a3a' }); for (let i = 0; i < 4; i++) sph(m.felt, .24 + i * .1, x - s * 1.2 + i * .14, h + 2.5 + i * .45, z + 1, { c: '#b8a8c0' }); } box(m.lit, .06, .5, .5, x - s * 1.72, h - .9, z, { c: '#ffd880' }); }
    for (let z = -6; z > z1; z -= 10) { const y = 7.6, pts = []; for (let i = 0; i <= 8; i++) pts.push([-W + i * W / 4, y - Math.sin(i / 8 * PI) * .5, z]); thread(pts, '#e8dcc0', .02); for (let i = 1; i < 8; i++) { const x = -W + i * W / 4, yy = y - .1 - Math.sin(i / 8 * PI) * .5; box(m.felt, .6, rr(.45, .8), .04, x, yy - .7, z, { c: pick(['#e8605a', '#f4f0e4', '#5a8ad0', '#f2c23e', '#7ab87a']), ry: rr(-.2, .2) }); } lamp(Math.round(z / 10) % 2 ? W - .4 : -W + .4, z - 5, 2.6, '#ffd27a', '#2a2438'); }
    button(-7, 9, z1 - 30, 3.6, '#ffcf80', { rx: PI / 2, mid: 1 }); skyline('#3a2a58', '#5a3a68', true, z1 - 16);
    for (let k = 0; k < 2; k++) { const x = k ? 5 : -5.5, z = z1 - 5 - k * 2; cyl(m.planks, 1.3, 1.3, 1.8, x, 2.2, z, { c: '#a87048' }); b.cyl(m.slate, 0, 1.5, 1, x, 4.5, z, { c: '#4a3a50' }); for (const dx of [-1, 1]) for (const dz of [-1, 1]) box(m.metal, .12, 2.4, .12, x + dx * .8, 0, z + dz * .8, { c: '#3a3440' }); }
  },
  frost({ m, box, cyl, sph, floor, litter, rail, lamp, tree, skyline, R, rr, pick, some, W, z0, z1, L, si, b }) {
    floor(m.plaster, m.stone, ['#f4f8ff', '#e4eefc', '#ffffff'][si], '#b8c8e0', 2.0); litter(['#ffffff', '#cfe4ff'], 220);
    for (const s of [-1, 1]) { rail(s * W, z0, z0 - z1, '#3a5a80'); for (let z = z0; z > z1; z -= 1.6) sph(m.felt, rr(.4, .75), s * (W + .5), rr(-.1, .15), z + rr(-.4, .4), { c: '#f8fbff', sy: .6 }); }
    for (let z = z0 - 1; z > z1 - 6; z -= 3.2) for (const s of [-1, 1]) { const x = s * (W + rr(2.4, 6)), h = rr(2.4, 4.6); cyl(m.felt, .14, .22, .8, x, 0, z, { c: '#6a4a38', seg: 8 }); for (let i = 0; i < 3; i++) { b.cyl(m.felt, 0, 1.2 - i * .28, h * .45, x, .7 + i * h * .24 + h * .22, z, { c: col('#2f6a58', rr(.85, 1.15)), seg: 10 }); b.cyl(m.felt, 0, .45 - i * .1, h * .17, x, .7 + i * h * .24 + h * .37, z, { c: '#f4f8ff', seg: 10 }); } }
    for (let z = -7; z > z1; z -= 12) { const s = Math.round(-z / 12) % 2 ? 1 : -1; box(m.planks, 2.6, 2.4, 3.4, s * (W + 2), 0, z, { c: '#b8483c' }); b.cyl(m.felt, 0, 2.6, 1.3, s * (W + 2), 3.0, z, { c: '#f4f8ff', seg: 4, ry: PI / 4 }); box(m.lit, .08, .9, 1.2, s * (W + .68), .8, z, { c: '#ffd070' }); lamp(-s * (W - .4), z - 5, 2.8, '#ffd890', '#2a3a58');
      const sx = -s * (W - .3); sph(m.felt, .42, sx, .34, z, { c: '#fafcff' }); sph(m.felt, .29, sx, .9, z, { c: '#fafcff' }); b.cyl(m.felt, 0, .07, .3, sx + s * .3, .92, z, { c: '#f08a20', rz: -s * PI / 2, mid: 1 }); b.tor(m.felt, .24, .07, sx, .68, z, { rx: PI / 2, c: '#d8383c' }); cyl(m.felt, .17, .17, .3, sx, 1.14, z, { c: '#2a2a38' }); }
    /* the station: a clock tower and a waiting train */
    box(m.brick, 5, 6, 2.4, 0, 0, z1 - 3, { c: '#8a9ac0' }); b.cyl(m.felt, 0, 3.8, 2.2, 0, 7.1, z1 - 3, { c: '#f4f8ff', seg: 4, ry: PI / 4 }); cyl(m.lit, .8, .8, .1, 0, 3.9, z1 - 1.74, { c: '#fff4d0', rx: PI / 2 }); box(m.metal, .08, .6, .06, 0, 4.3, z1 - 1.62, { c: '#22242c' }); box(m.metal, .5, .08, .06, .2, 4.3, z1 - 1.62, { c: '#22242c' }); box(m.planks, 1.6, 2.2, .1, 0, 0, z1 - 1.76, { c: '#5a3a2a' });
    skyline('#8aa8cc', '#b0c8e0', false, z1 - 18);
  },
  fair({ m, box, cyl, sph, floor, litter, thread, lamp, lamps, bunting, R, rr, pick, W, z0, z1, L, si, b }) {
    floor(m.dirt, m.planks, ['#f0c890', '#e8a8a8', '#d0b0e0'][si], '#90685a', 2.0); litter(['#ff5a7a', '#ffd040', '#50d0ff', '#80e070', '#ffffff'], 260);
    for (const s of [-1, 1]) for (let z = z0 - 2; z > z1; z -= 5) { const x = s * (W + 2.1), c = pick(['#d8383c', '#3a70c8', '#e8a020', '#8a40b0', '#20a080']);
      for (let k = -4; k < 4; k++) box(m.felt, .5, 2.2, .46, x - s * 1.2, 0, z + k * .46 + .23, { c: k % 2 ? '#f4ecd8' : c, ry: 0 }); b.cyl(m.felt, .1, 2.4, 1.8, x, 3.1, z, { c, seg: 10 }); b.cyl(m.felt, 1.5, 1.5, .25, x, 2.2, z, { c: '#f4ecd8', seg: 10 }); sph(m.lit, .2, x, 4.15, z, { c: '#ffe070' }); for (let k = -1.6; k <= 1.6; k += .4) sph(m.lit, .075, x - s * 1.5, 2.25, z + k, { c: pick(['#ffd060', '#ff70a0', '#70e0ff']), seg: 6 }); }
    for (let z = -5; z > z1; z -= 7) { bunting(z, 5.4); const pts = []; for (let i = 0; i <= 10; i++) pts.push([-W + i * W / 5, 6.3 - Math.sin(i / 10 * PI) * .8, z - 3]); thread(pts, '#2a1a30', .015); for (let i = 1; i < 10; i++) sph(m.lit, .12, -W + i * W / 5, 6.15 - Math.sin(i / 10 * PI) * .8, z - 3, { c: pick(['#ffd060', '#ff70a0', '#70e0ff', '#90ff80']), seg: 7 }); lamps.push([0, 4, z - 3, pick(['#ffb060', '#ff70b0', '#70c0ff']), 14, 10]); }
    const z = z1 - 7; for (let k = -5; k < 5; k++) box(m.felt, 1.0, 4.4, .4, k + .5, 0, z, { c: k % 2 ? '#f4ecd8' : '#d8383c' }); b.cyl(m.felt, .2, 7, 4.5, 0, 6.6, z, { c: '#d8383c', seg: 12 }); box(m.felt, 2.4, 3.2, .2, 0, 0, z + .25, { c: '#2a1030' }); sph(m.lit, .45, 0, 9.3, z, { c: '#ffe070' }); for (let x = -5; x <= 5; x += .55) sph(m.lit, .11, x, 4.45, z + .3, { c: pick(['#ffd060', '#ff70a0']), seg: 6 });
  },
  library({ m, box, cyl, sph, floor, litter, button, lamps, R, rr, pick, W, z0, z1, L, si, b }) {
    floor(m.wood, m.planks, ['#a87048', '#8a5a40', '#b88860'][si], '#6a4028', 1.5); box(m.rug, 3.2, .02, L + 6, 0, .002, -L / 2 + 2, { c: ['#2a6a58', '#3a3a7a', '#7a2a3a'][si], r: 0 }); litter(['#f4ecd8', '#e8dcb8'], 110);
    const COV = ['#a8303a', '#2f5a8a', '#3a7a4a', '#c8902a', '#6a3a7a', '#2a7a7a', '#d8c8a8'];
    for (let z = z0 - 1.6; z > z1; z -= 3.2) for (const s of [-1, 1]) { const x = s * (W + .45); box(m.planks, .7, 5.6, 3.1, x + s * .25, 0, z, { c: '#5a3420' });
      for (let y = .35; y < 5; y += .95) { box(m.planks, .5, .08, 3.0, x - s * .2, y - .1, z, { c: '#8a5a30' }); for (let k = -1.42; k < 1.4;) { const w = rr(.12, .25), h = rr(.5, .78); box(m.felt, .34, h, w - .025, x - s * .2, y - .02, z + k + w / 2, { c: pick(COV), rx: R() < .08 ? .25 : 0 }); k += w; } } box(m.planks, .8, 5.8, .14, x - s * .1, 0, z + 1.6, { c: '#7a4a28' }); }
    for (let z = -4; z > z1; z -= 8) { for (const s of [-1, 1]) { const x = s * (W - .3); for (let i = 0; i < 6; i++) box(m.felt, .5, .12, .68, x, i * .125, z, { c: pick(COV), ry: rr(-.4, .4) }); cyl(m.metal, .03, .05, .5, x, .75, z, { c: '#c8a050' }); b.cyl(m.felt, .12, .26, .22, x, 1.32, z, { c: '#2f7a5a', seg: 12 }); sph(m.lit, .09, x, 1.22, z, { c: '#ffe8a0' }); } cyl(m.lit, .4, .4, .12, 0, 6.8, z - 3, { c: '#ffe0a8' }); lamps.push([0, 4, z - 3, '#ffd090', 18, 11]); }
    box(m.planks, 2 * W + 2, 7, .5, 0, 0, z1 - .4, { c: '#4a2a18' }); button(0, 3.6, z1 + .02, 2.0, '#c8a050', { rx: PI / 2, mid: 1 }); b.cyl(m.soft, 1.7, 1.7, .05, 0, 3.6, z1 + .3, { c: '#6a80c0', rx: PI / 2, mid: 1, seg: 36 }); for (let k = 0; k < 6; k++) box(m.planks, .07, 3.4, .07, 0, 1.9, z1 + .36, { c: '#4a2a18', rz: k * PI / 6, mid: 0, y: 3.6 });
  },
  garden({ m, box, cyl, sph, floor, litter, pipes, R, rr, pick, some, bush, tree, W, z0, z1, L, si, b }) {
    floor(m.cobble, m.grass, ['#d8c8a8', '#c8d0b0', '#e0c8b0'][si], '#8a9a68', 2.0); litter(['#ff8ab0', '#ffd24a', '#7ab84a'], 200);
    for (const s of [-1, 1]) { for (let z = z0; z > z1; z -= 1.5) { box(m.brick, .9, .55, 1.48, s * (W + .3), 0, z, { c: '#b8684a' }); bush(s * (W + .35), z, .55, '#4a9a48'); for (let i = 0; i < some(5); i++) sph(m.felt, rr(.1, .17), s * (W + rr(0, .6)), rr(.7, 1.15), z + rr(-.6, .6), { c: pick(['#ff5a7a', '#ffd040', '#f4f0ff', '#b070ff', '#ff9040']), seg: 9 }); }
      /* the glasshouse ribs */
      for (let z = z0 - 2; z > z1; z -= 4) { cyl(m.paint, .09, .09, 3.6, s * (W + 1.3), 0, z, { c: '#f0f4ec' }); b.tube(m.paint, [[s * (W + 1.3), 3.6, z], [s * (W - .4), 5.6, z], [s * 3, 6.8, z], [0, 7.2, z]], .08, { c: '#f0f4ec', n: 14 }); }
      b.tube(m.paint, [[s * (W + 1.3), 3.6, z0], [s * (W + 1.3), 3.6, z1]], .08, { c: '#f0f4ec', n: 3 }); }
    for (let z = z0 - 3; z > z1; z -= 6) for (const s of [-1, 1]) { tree(s * (W + rr(3, 5)), z + rr(-1.5, 1.5), rr(2, 3.4), '#3f9a4a'); const x = s * (W + 1.7), h = rr(2.2, 3.4); cyl(m.felt, .08, .1, h, x, 0, z - 2, { c: '#4a8a3a', seg: 7 }); cyl(m.felt, .4, .4, .16, x - s * .1, h, z - 2, { c: '#6a4020', rz: s * PI / 2.4 }); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; sph(m.felt, .2, x - s * .16, h + .08 + Math.sin(a) * .55, z - 2 + Math.cos(a) * .55, { c: '#ffc820', sx: .3, seg: 9 }); } }
    for (let z = -8; z > z1; z -= 13) { const x = Math.round(z / 13) % 2 ? W - .3 : -W + .3; sph(m.felt, .5, x, .5, z, { c: '#5aa04a', sy: 1.2 }); sph(m.felt, .34, x, 1.3, z, { c: '#5aa04a' }); b.cyl(m.paint, .42, .3, .2, x, 1.62, z, { c: '#e8c070', seg: 14 }); }
    const z = z1 - 4; cyl(m.stone, 3.4, 3.6, .8, 0, 0, z, { c: '#d8ccb4', seg: 30 }); b.cyl(mat('plain', { rough: .05, metal: .6, env: 2, wear: 0, snow: 0 }), 3.1, 3.1, .1, 0, .84, z, { c: '#5ac0e0', seg: 30 }); cyl(m.stone, .45, .6, 2.4, 0, .8, z, { c: '#e8dcc4' }); cyl(m.stone, 1.4, .8, .35, 0, 3.0, z, { c: '#d8ccb4', seg: 22 }); sph(m.lit, .4, 0, 3.8, z, { c: '#c8f0ff' });
  },
  palace({ m, box, cyl, sph, floor, litter, button, spool, thread, lamps, R, rr, pick, W, z0, z1, L, si, b }) {
    floor(m.wood, m.stone, ['#c87898', '#9868b0', '#b85868'][si], '#4a2040', 2.2); box(m.rug, 3.6, .02, L + 6, 0, .002, -L / 2 + 2, { c: '#5a1a5a', r: 0 }); litter(['#f2c23e', '#ff80c0'], 100);
    for (let z = z0 - 2; z > z1; z -= 4) for (const s of [-1, 1]) { const x = s * (W + .5); box(m.stone, .6, 5.4, 3.9, x + s * .25, 0, z, { c: ['#6a3a6a', '#4a2a6a', '#7a2a4a'][si] });
      cyl(m.stone, .3, .36, 5.4, x - s * .25, 0, z + 2, { c: '#f0d8e8' }); box(m.metal, .8, .25, .8, x - s * .25, 5.3, z + 2, { c: '#e0b040' }); box(m.felt, .12, 3.2, 1.5, x - s * .1, 1.6, z, { c: '#a81a4a' }); b.poly(m.felt, [[-.75, 0], [.75, 0], [0, -.7]], .1, { x: x - s * .12, y: 1.6, z, ry: PI / 2, c: '#a81a4a' }); button(x - s * .2, 3.6, z, .45, '#f2c23e', { rz: PI / 2, mid: 1 });
      cyl(m.metal, .12, .06, .5, x - s * .35, 2.4, z + 1.5, { c: '#e0b040' }); sph(m.lit, .15, x - s * .35, 3.1, z + 1.5, { c: '#ff90d0', sy: 1.6 }); }
    for (let z = -6; z > z1; z -= 9) { lamps.push([0, 4, z, pick(['#ff70c0', '#c090ff', '#ffd080']), 18, 11]); for (const s of [-1, 1]) for (let i = 0; i < 5; i++) button(s * (W - .25 - R() * .2), .06 + i * .09, z + rr(-.25, .25), rr(.22, .34), pick(['#f2c23e', '#ff80c0', '#70d0ff', '#f4ecd8'])); }
    box(m.stone, 2 * W + 2, 8, .5, 0, 0, z1 - .6, { c: '#3a1840' });
    /* the button throne */
    const z = z1 + .2; for (let i = 0; i < 3; i++) box(m.stone, 5.4 - i * 1.1, .3, 2.2 - i * .4, 0, i * .3, z + .6 - i * .1, { c: '#8a4a8a' }); button(0, 3.6, z + .1, 1.9, '#f2c23e', { rx: PI / 2, mid: 1 }); box(m.felt, 1.7, 2.2, .3, 0, .9, z + .45, { c: '#a81a4a', r: .2 }); box(m.felt, 1.9, .3, 1.0, 0, 1.2, z + .9, { c: '#a81a4a', r: .1 }); for (const s of [-1, 1]) { spool(s * 4.2, 0, z + .8, 2.4, '#c02a6a'); sph(m.lit, .3, s * 2.3, 4.2, z + .3, { c: '#ff90d0' }); thread([[s * 6.5, 7.5, z + .5], [s * 3, 5.6, z + 1], [0, 6.6, z + .6]], '#f2c23e', .05); }
  }
};
