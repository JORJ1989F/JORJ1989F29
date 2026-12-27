// Whoever lives here when nobody is fighting: an audience of toys, steam, sparks, birds and bugs. Produced by Jack Orville Rose Jr.
import { THREE, T, TAU, clamp, lerp, damp, rng, hashS, WX, WZ, angDiff } from './kit.js';
import * as PR from './props.js';
import { loadToy, Toy, UNIT } from './toys.js';
export const LV = { crowd: 5, air: 1, still: 0, shells: 9 }; // how many watchers, how much drifting air, do they move, how furry
const PAL = {}; export const setPals = m => Object.assign(PAL, m); // toy key -> its colours, told by the game
// 'bear@x,height,z,turn,size,x2^hat!act'   x2: walks between x and x2.   act: d dances, c cooks, n naps, w waves
const word = s => { const p = r => (r.exec(s) || [])[1], k = p(/^([a-z0-9]+)/), at = p(/@([-\d.,]+)/); if (!k) throw new Error('crowd ' + s); return { k, pal: +(p(/#(\d)/) || 0), at: at ? at.split(',').map(Number) : null, hat: p(/\^(\w+)/), act: p(/!(\w)/) || 's' }; };
export const crowdNames = d => (d.crowd || '').split(/\s+/).filter(Boolean).slice(0, LV.crowd).map(word);
export class Life {
  constructor(world) { this.w = world; this.g = new THREE.Group(); world.scene.add(this.g); this.l = []; this.f = []; this.em = []; this.ch = 0; }
  clear() { for (const c of this.l) { c.t.dispose(); } for (const f of this.f) { f.o.removeFromParent(); f.o.traverse(q => { if (q.isMesh) { q.geometry.dispose(); q.material.dispose(); } }); } this.g.clear(); this.l = []; this.f = []; this.em = []; }
  async load(def) { await Promise.all(crowdNames(def).map(c => Promise.all([loadToy(c.k), c.hat ? PR.need(['h_' + c.hat]) : 0]).catch(e => console.warn(e)))); }
  async build(def, seats, key) {
    this.clear(); const R = rng(hashS(key) + 5), used = []; let i = 0;
    for (const c of crowdNames(def)) { let at = c.at; if (!at) { const s = seats.filter(q => !used.includes(q)); if (!s.length) continue; s.sort((a, b) => Math.abs(a[0] - (-5.2 + i * 2.7)) + (a[3] ? 9 : 0) - Math.abs(b[0] - (-5.2 + i * 2.7)) - (b[3] ? 9 : 0)); const q = s[0]; used.push(q); at = [q[0], q[1], q[2], q[3] ? (q[0] < 0 ? 40 : -40) : 0, .56]; } i++;
      let H; try { H = await loadToy(c.k); } catch (e) { continue; } const pal = (PAL[c.k] || [['#c8a078', '#f0dcc0']]); const t = new Toy(H, pal[c.pal % pal.length], { shells: LV.shells, yaw: 0 }); this.g.add(t.root); const p = { id: i * 7 + 3, anim: { walk: 0, sx: 1, sy: 1, bob: 0 }, vx: 0, vy: 0, st: {}, hp: 1, maxHp: 1, sizeMul: at[4] || .6 }; if (c.hat && PR.has('h_' + c.hat)) { const h = PR.make('h_' + c.hat); h.scale.setScalar(1.2 / UNIT); h.position.y = -.035 / UNIT; t.hatN.add(h); }
      this.l.push({ done: 0, c, t, p, x: at[0], y: at[1], z: at[2], yaw: (at[3] || 0) * Math.PI / 180, x2: at[5], ph: R() * 9, j: 0, d: R() * .35, look: 0 }); }
    for (const q of def.fly || []) this.flock(q, R);
    for (const e of def.emit || []) this.em.push({ k: e[0], x: e[1], y: e[2], z: e[3], n: e[4] || 1, c: e[5], ph: R() * 9 });
  }
  cheer(v = 1) { this.ch = Math.max(this.ch, 1.6 * v); }
  // [kind, how many, middle x y z, reach x z, speed, colours]
  flock([k, n, x, y, z, rx, rz, sp, cols], R) {
    const big = { bird: .16, gull: .24, bat: .17, fly: .05, bee: .03, fish: .15, moth: .045, plane: .16, ghost: .2 }[k] || .1, C = cols || { bird: ['#3a3430'], gull: ['#f4f6f8'], bat: ['#241c2c'], fly: ['#ffb030', '#6ab8ff', '#ff7aa8', '#fff2c0'], bee: ['#e8b020'], fish: ['#ff8a3a', '#ffd23a', '#4ab8ff'], moth: ['#d8ccb0'], plane: ['#ffffff'] }[k] || ['#ffffff'];
    for (let i = 0; i < Math.ceil(n * LV.air); i++) { const o = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: C[i % C.length], side: THREE.DoubleSide, roughness: .8 }); let L, r;
      if (k === 'fish') { const b = new THREE.Mesh(new THREE.SphereGeometry(.5, 14, 10), m); b.scale.set(.42, .7, 1.1); o.add(b); L = new THREE.Mesh(tri([[0, 0, -.4], [0, .42, -1.0], [0, -.42, -1.0]]), m); o.add(L); }
      else if (k === 'plane') { o.add(new THREE.Mesh(tri([[0, 0, .9], [-.6, .1, -.6], [0, 0, -.5], [0, 0, .9], [0, 0, -.5], [.6, .1, -.6], [0, 0, .9], [0, -.25, -.5], [0, 0, -.5]]), m)); }
      else { const b = new THREE.Mesh(new THREE.SphereGeometry(.5, 8, 6), m); b.scale.set(k === 'fly' || k === 'moth' ? .12 : .26, .2, k === 'bee' ? .6 : .9); o.add(b); const w = k === 'fly' || k === 'moth' ? [[0, 0, .3], [1, 0, .7], [.85, 0, -.1], [0, 0, .1], [.7, 0, -.1], [.6, 0, -.8]] : k === 'bat' ? [[0, 0, .3], [.7, 0, .4], [1.4, 0, -.2], [0, 0, .3], [1.4, 0, -.2], [.8, 0, -.05], [0, 0, .3], [.8, 0, -.05], [0, 0, -.35]] : [[0, 0, .3], [.8, 0, .25], [1.5, 0, -.25], [0, 0, .3], [1.5, 0, -.25], [0, 0, -.3]]; L = new THREE.Mesh(tri(w), m); r = new THREE.Mesh(tri(w.map(q => [-q[0], q[1], q[2]])), m); o.add(L, r); }
      o.scale.setScalar(big * lerp(.8, 1.25, R())); o.traverse(q => { q.castShadow = big > .06; }); this.g.add(o); this.f.push({ o, L, r, k, x, y, z, rx, rz, sp: sp * lerp(.8, 1.2, R()), a: R() * TAU, b: R() * TAU, h: R() }); }
  }
  update(dt, t, foes) { if (LV.still) this.ch = 0;
    this.ch = Math.max(0, this.ch - dt); let fx = 0, fz = 0; if (foes && foes.length) { for (const f of foes) { fx += WX(f.x) / foes.length; fz += WZ(f.y) / foes.length; } }
    for (const c of this.l) { if (LV.still && c.done > 6) continue; c.done++; const p = c.p, a = p.anim, up = this.ch > .05 && this.ch < 1.6 - c.d; let y = c.y, x = c.x, yaw = c.yaw; a.pose = up || c.c.act === 'w' && Math.sin(t * .7 + c.ph) > .75 ? 'victory' : ''; if (up) { const h = Math.abs(Math.sin((t + c.d * 5) * 7.5)); y += h * .13; a.sy = 1 + .10 * h; a.sx = 1 - .06 * h; } else { a.sy = damp(a.sy, 1, 8, dt); a.sx = damp(a.sx, 1, 8, dt); }
      p.vx = p.vy = 0; if (c.x2 !== undefined) { const L = Math.abs(c.x2 - c.x), u = (t * .42 + c.ph) / L, k = u % 2, f = k < 1 ? k : 2 - k; x = lerp(c.x, c.x2, clamp(f * 1.16 - .08, 0, 1)); const go = f > .07 && f < .93; yaw = go ? ((k < 1) === (c.x2 > c.x) ? 1.45 : -1.45) : 0; if (go) { p.vx = 60; a.walk = (a.walk || 0) + dt * 3.2; } }
      const act = c.c.act; if (act === 'd' && !up) { a.rot = Math.sin(t * 4.4 + c.ph) * .12; y += Math.abs(Math.sin(t * 4.4 + c.ph)) * .025; } else a.rot = 0; const nap = act === 'n' && !up; if (act === 'c' && !up) { p.held = 1; a.rot = Math.sin(t * 2.6 + c.ph) * .05; } else p.held = 0;
      const want = nap ? 0 : clamp(angDiff(yaw, Math.atan2(fx - x, fz - c.z)), -.8, .8) * (c.x2 !== undefined && p.vx ? .2 : 1); c.look = damp(c.look, want, 2.4, dt); const bl = (t * .31 + c.ph) % 1 > .965;
      c.t.pose(p, dt, { x, y, z: c.z, yaw, look: c.look, nod: nap ? .34 : -.02 + (act === 'c' ? .16 : 0), expr: nap ? ['sleepy', 'smile'] : up ? ['sparkly', 'open'] : bl ? ['blink', 'smile'] : ['normal', act === 'd' ? 'open' : 'smile'] }); }
    for (const f of this.f) { const s = f.sp, a = f.a + t * s; let x = f.x + Math.cos(a) * f.rx, z = f.z + Math.sin(a) * f.rz, y = f.y + Math.sin(t * .8 + f.b) * .18, dx = -Math.sin(a) * f.rx * s, dz = Math.cos(a) * f.rz * s; if (f.k === 'fly' || f.k === 'bee' || f.k === 'moth') { x += Math.sin(t * 1.9 + f.b) * .35; z += Math.cos(t * 1.6 + f.b * 2) * .25; y += Math.sin(t * 3.1 + f.b) * .12; dx += Math.cos(t * 1.9 + f.b) * .66; dz -= Math.sin(t * 1.6 + f.b * 2) * .4; } f.o.position.set(x, y, z); f.o.rotation.set(0, Math.atan2(dx, dz), 0);
      if (f.k === 'fish') { f.L.rotation.y = Math.sin(t * 9 + f.b) * .5; f.o.rotation.y += Math.sin(t * 9 + f.b) * .08; } else if (f.L) { const q = f.k === 'gull' || f.k === 'bird' ? Math.sin(t * (f.k === 'gull' ? 4 : 9) + f.b) * .55 * (Math.sin(t * .6 + f.b) > -.3 ? 1 : .2) + .12 : Math.sin(t * (f.k === 'bee' ? 60 : f.k === 'bat' ? 14 : 13) + f.b) * .9; f.L.rotation.z = q; f.r.rotation.z = -q; } }
  }
  air(P, t) {
    for (const e of this.em) { const n = Math.ceil(5 * e.n * LV.air); switch (e.k) {
      case 'steam': for (let i = 0; i < n; i++) { const u = (t * .34 + i / n + e.ph) % 1; P.add(e.x + Math.sin(t * .8 + i * 2 + u * 3) * .07 * (1 + u), e.y + u * .95, e.z, .13 + u * .42, e.c || '#ffffff', Math.sin(u * Math.PI) * .42, 1, i * 2 + u, i * .37 + u * .4); } break;
      case 'smoke': for (let i = 0; i < n; i++) { const u = (t * .16 + i / n + e.ph) % 1; P.add(e.x + Math.sin(t * .4 + i) * .1 + u * .35, e.y + u * 1.6, e.z - u * .3, .2 + u * .75, e.c || '#8a8488', Math.sin(u * Math.PI) * .38, 0, i * 2 + u, i * .37 + u * .3); } break;
      case 'fire': for (let i = 0; i < n * 2; i++) { const u = (t * 1.3 + i / n / 2 + e.ph) % 1; P.add(e.x + Math.sin(i * 2.4) * .13 * e.n * (1 - u), e.y + u * .4 * e.n, e.z + Math.cos(i * 3.1) * .05, (.20 - u * .13) * e.n, u < .45 ? '#ffc04a' : '#ff6a1a', (1 - u) * .5, 4, i); } break;
      case 'spark': { const q = (t * .5 + e.ph) % 1; if (q < .3) for (let i = 0; i < n * 2; i++) { const u = q / .3, a = i * 2.4; P.add(e.x + Math.cos(a) * u * .4, e.y + u * .35 - u * u * .7, e.z + Math.sin(a) * u * .3, .05, e.c || '#ffd070', 1 - u, 4, a); } break; }
      case 'glow': for (let i = 0; i < n; i++) { const a = t * .6 + i * TAU / n + e.ph; P.add(e.x + Math.cos(a) * .34 * e.n, e.y + Math.sin(a * 1.7) * .3, e.z + Math.sin(a) * .22, .10, e.c || '#ffe6a0', .35 + .35 * Math.sin(t * 3 + i * 2), 4, a); } break;
      case 'bub': for (let i = 0; i < n; i++) { const u = (t * .3 + i / n + e.ph) % 1; P.add(e.x + Math.sin(i * 2.4 + t) * .12, e.y + u * 1.3, e.z + Math.cos(i * 1.7) * .1, .05 + .04 * Math.sin(i), e.c || '#d8f4ff', .6 * (1 - u), 2, i); } break;
      case 'drip': for (let i = 0; i < 2; i++) { const u = (t * .45 + i / 2 + e.ph) % 1; P.add(e.x + i * .13, e.y * (1 - u * u), e.z, .04, e.c || '#a8d8e8', .8, 2, i); } break;
      case 'zzz': for (let i = 0; i < 3; i++) { const u = (t * .25 + i / 3) % 1; P.add(e.x + u * .2, e.y + u * .6, e.z, .05 + u * .05, '#ffffff', Math.sin(u * Math.PI) * .7, 4, i); } break;
    } }
  }
}
const tri = p => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p.flat(), 3)); g.computeVertexNormals(); return g; };
