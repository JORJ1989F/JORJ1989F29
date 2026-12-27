/* Loose Threads Beta: the toys themselves. Body from the toy maker, then each one's clothes, so every outline reads alone,
   then how they move when they fight. Produced by Jack Orville Rose Jr. */
import { THREE, B, mat, col, TAU } from '../gfx/kit.js';
import { PX, rigFor, partMesh } from '../gfx/plush.js';
import { MOVES, WEAPONS } from './data.js';
import { propMesh } from './props.js';
const PI = Math.PI;
Object.assign(PX, { HATS: {}, ITEMS: {}, TOOLS: new Set(), SPECIES: {
  bear: { ears: 'round', snout: 'snout', tail: 'stub' }, bunny: { ears: 'long', snout: 'nose', tail: 'puff' }, cat: { ears: 'tri', snout: 'nose', tail: 'long' },
  frog: { ears: 'frog', snout: 'none', tail: 'none', bigMouth: 1 }, bat: { ears: 'bat', snout: 'fang', tail: 'none', batWings: 1 }, badger: { ears: 'small', snout: 'nose', tail: 'stub', stripe: 1 },
  mouse: { ears: 'big', snout: 'nose', tail: 'thin' }, owl: { ears: 'tuft', snout: 'beak', tail: 'none', wings: 1 }, fox: { ears: 'tri', snout: 'nose', tail: 'bushy' },
  goat: { ears: 'floppy', snout: 'muzzle', tail: 'stub', horns: 1 }, dog: { ears: 'floppy', snout: 'snout', tail: 'long' }, armadillo: { ears: 'small', snout: 'nose', tail: 'thin', bands: 1 },
  lamb: { ears: 'floppy', snout: 'muzzle', tail: 'puff', wool: 1 }, tortoise: { ears: 'none', snout: 'none', tail: 'stub', shell: 1 }, walrus: { ears: 'none', snout: 'tusk', tail: 'none' },
  moth: { ears: 'antenna', snout: 'none', tail: 'none', mothWings: 1 }, beaver: { ears: 'small', snout: 'teeth', tail: 'flat' }, monkey: { ears: 'side', snout: 'muzzle', tail: 'long', sock: 1 },
  penguin: { ears: 'none', snout: 'beak', tail: 'none', wings: 1 }
} });
const felt = () => mat('plain', { rough: .92, wear: .15, bump: 'linen', ns: .9, uv: .25, snow: 0, wet: 0, fade: 0 });
const shiny = () => mat('plain', { rough: .18, wear: 0, snow: 0, wet: 0, fade: 0, env: 1.6 });

/* clothes in bone space: 1 = the body (origin y .2), 2 = the head (origin y .64) */
function clothes(kind, tint) {
  const body = new B(), head = new B(), c = new THREE.Color(tint), dk = c.clone().multiplyScalar(.6), f = felt(), g = shiny();
  const vest = (open, lo = .06, hi = .44) => { const pts = []; for (let i = 0; i <= 8; i++) { const y = lo + (hi - lo) * i / 8, k = (y + .2 - .39) / .345; pts.push(new THREE.Vector2(Math.sqrt(Math.max(.05, 1 - k * k)) * (.35 + .03 * (1 - i / 8)), y)); }
    const lg = new THREE.LatheGeometry(pts, 30, open / 2, TAU - open); body.add(lg, f, { c, sz: .93 }); for (const y of [lo, hi]) { const k = (y + .2 - .39) / .345, r = Math.sqrt(Math.max(.05, 1 - k * k)) * .365; body.tor(f, r, .016, 0, y, 0, { rx: PI / 2, c: dk, sy: .93, arc: TAU }); } };
  const buttons = (n, y0, dy, bc = 0xf2c23e) => { for (let i = 0; i < n; i++) body.sph(g, .025, 0, y0 + i * dy, .325 - i * .012, { c: bc, sz: .5 }); };
  const belt = y => { body.tor(f, .345, .032, 0, y, 0, { rx: PI / 2, c: dk, sy: .9 }); body.box(g, .1, .075, .03, 0, y - .035, .315, { c: 0xe0b84a }); };
  const collar = y => { for (const s of [-1, 1]) body.poly(f, [[0, 0], [s * .17, .05], [s * .1, -.11]], .022, { y, z: .255, rx: -.35, c: 0xf6f0e4 }); };
  const cap = (brim, crown = .27) => { head.sph(f, crown, 0, .55, -.02, { c, sy: .62, cut: PI * .5 }); head.cyl(f, crown + .005, crown + .005, .05, 0, .525, -.02, { c: dk }); if (brim) head.cyl(g, .17, .19, .025, 0, .53, .2, { c: dk, sz: .8, rx: .15 }); };
  switch (kind) {
    case 'courier': vest(1.1); collar(.44); body.tube(f, [[-.24, .44, .14], [0, .26, .34], [.26, .08, .2]], .028, { c: 0x6a4426 }); body.box(f, .2, .17, .1, .3, -.02, .14, { c: 0x8a5a30, r: .035, ry: .9 }); cap(true); break;
    case 'dancer': belt(.14); for (let i = 0; i < 22; i++) { const a = i / 22 * TAU; body.poly(f, [[-.06, 0], [.06, 0], [.085, -.14], [-.085, -.14]], .012, { x: Math.sin(a) * .34, y: .14, z: Math.cos(a) * .31, ry: a, rx: -.5, c: i % 2 ? c : 0xf2a6c8 }); } head.tor(f, .33, .032, 0, .42, 0, { rx: PI / 2 - .25, c, sy: .92 }); break;
    case 'overalls': vest(0, .0, .26); for (const s of [-1, 1]) { body.tube(f, [[s * .14, .25, .29], [s * .2, .45, .2], [s * .18, .48, -.14], [s * .14, .25, -.3]], .032, { c }); body.sph(g, .028, s * .14, .25, .325, { c: 0xf2c23e, sz: .5 }); } body.box(f, .2, .12, .03, 0, .06, .33, { c: dk }); break;
    case 'mechanic': vest(.8); collar(.45); belt(.08); for (const s of [-1, 1]) { head.tor(f, .075, .018, s * .12, .52, .25, { c: 0x2a2628, rx: -.5 }); head.sph(g, .068, s * .12, .52, .25, { c: 0x8ad0e8, sz: .35, rx: -.5 }); } head.tor(f, .33, .024, 0, .44, 0, { rx: PI / 2 - .2, c: 0x2a2628, sy: .92 }); break;
    case 'bandana': head.sph(f, .365, 0, .355, .0, { c, sy: .62, cut: PI * .42 }); for (const s of [-1, 1]) head.poly(f, [[0, 0], [s * .2, .03], [s * .15, -.09]], .02, { x: s * .04, y: .47, z: -.34, c }); break;
    case 'jacket': vest(.7, .02, .46); collar(.47); buttons(2, .14, .1, 0x1c1a1a); break;
    case 'sash': body.tor(f, .35, .05, 0, .12, 0, { rx: PI / 2, c, sy: .9 }); body.poly(f, [[-.07, 0], [.07, 0], [.12, -.26], [.0, -.2]], .02, { x: .2, y: .12, z: .27, c }); head.tor(f, .345, .028, 0, .4, 0, { rx: PI / 2 - .12, c, sy: .92 }); break;
    case 'satchel': body.tube(f, [[.25, .46, .1], [0, .24, .34], [-.3, .05, .1]], .028, { c }); body.box(f, .22, .2, .16, -.34, -.04, .04, { c, r: .05 }); for (let i = 0; i < 3; i++) body.cyl(f, .035, .035, .09, -.4 + i * .06, .14, .04, { c: [0xd8382c, 0x2f7ac8, 0xf2c23e][i] }); break;
    case 'helmet': vest(1.3); head.sph(g, .3, 0, .52, -.02, { c, sy: .72, cut: PI * .5 }); head.cyl(g, .345, .345, .03, 0, .515, -.02, { c }); head.box(g, .06, .05, .5, 0, .72, -.02, { c }); break;
    case 'goggles': vest(1.6, .04, .34); for (const s of [-1, 1]) { head.tor(f, .1, .026, s * .2, .6, .24, { c: 0x22202a, rx: -.3 }); head.sph(g, .09, s * .2, .6, .24, { c, sz: .4, rx: -.3 }); } break;
    case 'captain': vest(.35, .02, .47); buttons(4, .1, .09); for (const s of [-1, 1]) { body.sph(f, .1, s * .29, .43, 0, { c: 0xe0b02a, sy: .35 }); } head.cyl(f, .25, .22, .15, 0, .55, -.02, { c }); head.cyl(f, .28, .28, .035, 0, .7, -.02, { c }); head.cyl(g, .2, .22, .025, 0, .55, .17, { c: 0x18161c, sz: .8, rx: .2 }); head.sph(g, .045, 0, .63, .23, { c: 0xf2c23e, sz: .4 }); break;
    case 'scarf': body.tor(f, .22, .075, 0, .47, 0, { rx: PI / 2, c }); body.box(f, .11, .3, .05, .12, .17, .27, { c, r: .02, rz: .12 }); for (let i = 0; i < 4; i++) body.cyl(f, .012, .012, .06, .07 + i * .03, .12, .28, { c: dk }); break;
    case 'labcoat': vest(.55, -.08, .47); collar(.48); buttons(3, .08, .1, 0x8a8f9a); for (const s of [-1, 1]) { head.tor(f, .085, .016, s * .155, .345, .345, { c: 0x2a2628 }); } head.box(f, .07, .015, .02, 0, .345, .36, { c: 0x2a2628 }); break;
    case 'shawl': vest(1.5, .18, .48); body.sph(g, .045, 0, .36, .33, { c: 0xf2c23e }); for (const s of [-1, 1]) head.tor(f, .08, .012, s * .155, .34, .345, { c: 0xc9a23a }); break;
  }
  return { body: body.proto(), head: head.proto() };
}
const CL = new Map();

/* things a paw can hold, drawn along -y from the paw */
export function weaponMesh(kind) {
  if (WEAPONS[kind] && WEAPONS[kind].prop) { const g = new THREE.Group(), p = propMesh(kind, 1); if (WEAPONS[kind].over) g.add(p); else { p.rotation.x = Math.PI; p.scale.setScalar(.85); p.position.y = kind === 'chair' ? -.2 : -.15; g.add(p); } return g; }
  const b = new B(), f = felt(), g = shiny();
  if (kind === 'plank') { b.box(f, .2, 1.5, .06, 0, -1.3, 0, { c: 0xa8703a }); for (const y of [-1.2, -.3]) b.sph(g, .025, 0, y, .04, { c: 0x55585f }); }
  else if (kind === 'pipe') { b.cyl(g, .035, .045, 1.5, 0, -1.3, 0, { c: 0x3a3f48 }); b.cyl(g, .06, .18, .14, 0, -1.38, 0, { c: 0x3a3f48 }); b.sph(g, .11, 0, -1.4, 0, { c: 0xffd890 }); }
  else if (kind === 'broom') { b.cyl(f, .028, .028, 1.15, 0, -.9, 0, { c: 0x9a6a38 }); b.cyl(f, .06, .16, .28, 0, -1.18, 0, { c: 0xd8b24a, seg: 10 }); b.tor(f, .08, .018, 0, -.96, 0, { rx: PI / 2, c: 0xb0382c }); }
  else if (kind === 'pan') { b.cyl(g, .026, .026, .4, 0, -.4, 0, { c: 0x2a2628 }); b.cyl(g, .22, .18, .07, 0, -.58, 0, { c: 0x55585f, rx: PI / 2, mid: 1, seg: 26 }); b.tor(g, .22, .022, 0, -.58, .035, { c: 0x8a8f98 }); }
  else if (kind === 'bat') { b.cyl(f, .035, .035, .3, 0, -.3, 0, { c: 0x2a2628 }); b.cyl(f, .06, .11, .7, 0, -1.0, 0, { c: 0x3a8ad0 }); b.sph(f, .11, 0, -1.0, 0, { c: 0x3a8ad0 }); }
  else if (kind === 'yarn') { b.sph(f, .17, 0, -.14, 0, { c: 0xd8486a }); for (let i = 0; i < 5; i++) b.tor(f, .165, .016, 0, -.14, 0, { rx: i * .7, ry: i * 1.3, c: 0xf07890 }); }
  else if (kind === 'blaster') { b.box(g, .12, .16, .42, 0, -.16, .1, { c: 0x2f9a86, r: .04 }); b.cyl(g, .06, .075, .2, 0, -.08, .38, { c: 0xf2c23e, rx: PI / 2, mid: 1 }); b.sph(g, .09, 0, .02, .05, { c: 0xe8e4da }); }
  return partMesh(b.proto());
}

export class Toy {
  constructor(D) {
    this.D = D; const L = { species: D.species, body: D.body, belly: D.belly || mix(D.body), npc: 1 };
    this.rig = rigFor(L); const key = D.wear + D.tint; let c = CL.get(key); if (!c) CL.set(key, c = clothes(D.wear, D.tint));
    const b = partMesh(c.body), h = partMesh(c.head); this.rig.b[1].add(b); this.rig.b[2].add(h);
    this.o = this.rig.o; this.held = null; this.heldK = ''; this.hop = Math.random() * 7;
  }
  hold(k) { if (k === this.heldK) return; if (this.held) this.held.removeFromParent(); this.heldK = k; this.held = null; if (k) { this.held = weaponMesh(k); if (WEAPONS[k].over) { this.held.position.set(0, 1.55, 0); this.o.add(this.held); } else { this.held.position.set(.04, -.26, .06); this.rig.b[6].add(this.held); } } }
  /* a: the fighter from the rules (or a stand-in with st, t, move, face, walk) */
  pose(a, t, dt, scale = 1) {
    const r = this.rig, moving = a.st === 'walk';
    let eyes = 'normal', mouth = 'smile';
    if (a.st === 'attack' || a.st === 'grab') { eyes = 'wide'; mouth = 'o'; } else if (a.st === 'hurt' || a.st === 'held' || a.st === 'thrown') { eyes = 'happy'; mouth = 'o'; } else if (a.st === 'down' || a.st === 'dead') { eyes = 'sleepy'; mouth = 'o'; } else if (a.cheer) { eyes = 'sparkly'; mouth = 'smile'; }
    r.pose({ t: t + this.hop, walk: moving ? Math.max(.001, a.walk) : 0, running: moving, face: a.face, anim: 'idle', eyes, mouth, seed: this.hop, armsUp: a.cheer }, { hat: 'none' }, dt);
    const b = r.b, arm = (j, x, z = 0, out = 0) => { b[j].rotation.set(x, 0, z); if (out) b[j].position.z += out; }, R = r.roll; R.rotation.set(0, 0, 0); R.position.set(0, 0, 0); r.turn.rotation.y = r.turn.rotation.y; let spin = 0;
    const breath = Math.sin((t + this.hop) * 3) * .018; b[1].scale.set(1 - breath * .5, 1 + breath, 1 - breath * .5);
    if (moving) { b[1].rotation.x = .12; b[1].rotation.z = Math.sin(a.walk * TAU) * .07; }
    if (a.st === 'idle' || moving) { if (!moving) { arm(5, -.35, -.25); arm(6, -.35, .25); } if (this.heldK) arm(6, -.9, .2); if (this.heldK && WEAPONS[this.heldK].over) { arm(5, -3.0, -.25); arm(6, -3.0, .25); b[5].scale.y = b[6].scale.y = 1.35; } }
    if (a.y > 0 && a.st !== 'down' && a.st !== 'thrown') { b[7].rotation.x = -.8; b[8].rotation.x = .35; arm(5, -.4, -1.1); arm(6, -.4, 1.1); }
    if (a.st === 'attack' && a.move) {
      const M = MOVES[a.move], wind = Math.min(1, a.t / Math.max(.01, M.a)), hit = a.t >= M.a ? 1 : 0, after = a.t > M.b ? Math.min(1, (a.t - M.b) / Math.max(.05, M.dur - M.b)) : 0, k = hit ? 1 - after : 0, back = hit ? 0 : wind;
      const punch = (j, s) => { arm(j, -1.65 * k + .7 * back, s * .1, .2 * k); b[j].scale.y = 1 + .45 * k; b[1].rotation.y = -s * (.55 * k - .35 * back); b[1].rotation.x = .2 * k; };
      if (a.move === 'jab1' || a.move === 'foe') punch(6, 1);
      else if (a.move === 'jab2' || a.move === 'knee') { if (a.move === 'knee') { b[8].rotation.x = -1.5 * k; b[8].position.y += .12 * k; arm(5, -1.3); arm(6, -1.3); } else punch(5, -1); }
      else if (a.move === 'jab3') { arm(6, k ? -2.5 * k : .9 * back, .1, .15 * k); b[6].scale.y = 1 + .5 * k; b[1].rotation.x = -.25 * k + .2 * back; R.position.y = .18 * k; }
      else if (a.move === 'kick' || a.move === 'foeKick') { b[8].rotation.x = -1.75 * k + .6 * back; b[8].scale.y = 1 + .7 * k; b[8].position.z += .16 * k; b[1].rotation.x = -.35 * k; arm(5, .4 * k, -.9 * k); arm(6, .4 * k, .9 * k); }
      else if (a.move === 'air' || a.move === 'foeDive') { b[8].rotation.x = -1.5; b[8].scale.y = 1.7; b[7].rotation.x = .5; R.rotation.x = -.35; arm(5, .5, -1.2); arm(6, .5, 1.2); }
      else if (a.move === 'special' || a.move === 'spin') { spin = a.t * 17; arm(5, 0, -1.6); arm(6, 0, 1.6); b[5].scale.y = b[6].scale.y = 1.5; if (a.move === 'spin' && !hit) { spin = 0; b[1].scale.set(1.1, .85, 1.1); } }
      else if (a.move === 'swing') { arm(6, hit ? -1.3 + 1.0 * after : -2.9 * wind, hit ? -.5 * k : .5, 0); b[1].rotation.y = hit ? .8 * k : -.8 * back; }
      else if (a.move === 'shoot') { arm(6, -1.55 + .25 * k, 0, .1); arm(5, -1.1, .4); }
      else if (a.move === 'throw' || a.move === 'foeToss') { arm(6, hit ? -1.6 + after : -3.0 * wind); arm(5, hit ? -1.6 + after : -3.0 * wind); b[1].rotation.x = hit ? .5 * k : -.3 * back; }
      else if (a.move === 'slam') { const up = hit ? 0 : wind; arm(5, hit ? -1.2 : -3.0 * up, -.3); arm(6, hit ? -1.2 : -3.0 * up, .3); R.position.y = hit ? 0 : .6 * up; b[1].rotation.x = hit ? .6 * k : -.3 * up; }
      else if (a.move === 'slide') { if (hit && k) { R.rotation.x = 1.3; R.position.y = .3; arm(5, .9, -.9); arm(6, .9, .9); } else { b[1].rotation.x = -.3 * back; arm(5, .6 * back, -1.2); arm(6, .6 * back, 1.2); } }
      else if (a.move === 'roll') { if (hit && k) { spin = a.t * 22; b[1].scale.set(1.22, .68, 1.22); b[2].rotation.x = .7; arm(5, -1.2, .9); arm(6, -1.2, -.9); } else { b[1].scale.set(1 + .15 * back, 1 - .2 * back, 1 + .15 * back); b[2].rotation.x = .5 * back; } }
      else if (a.move === 'butt') { b[1].rotation.x = hit ? .75 * k : -.4 * back; b[2].rotation.x = hit ? .65 * k : -.2 * back; arm(5, hit ? 1.0 * k : -.4, -.6); arm(6, hit ? 1.0 * k : -.4, .6); if (hit && k) { b[7].rotation.x = Math.sin(t * 24) * .9; b[8].rotation.x = -b[7].rotation.x; } }
      else if (a.move === 'pounce') { if (hit && k) { arm(5, -2.6, -.9); arm(6, -2.6, .9); b[7].rotation.x = -1.1; b[8].rotation.x = -1.1; b[1].rotation.x = .35; } else { b[1].scale.set(1 + .14 * back, 1 - .22 * back, 1 + .14 * back); arm(5, .5 * back, -.6); arm(6, .5 * back, .6); } }
      else if (a.move === 'charge') { b[1].rotation.x = hit ? .7 : -.25 * back; b[2].rotation.x = hit ? -.35 : .2; arm(5, hit ? 1.0 : -.5, -.4); arm(6, hit ? 1.0 : -.5, .4); if (hit && k) { b[7].rotation.x = Math.sin(t * 26) * .9; b[8].rotation.x = -b[7].rotation.x; } }
      /* every foe's wind-up leans back and swells, so it can be read and dodged */
      if (!a.player && !hit) { const s = 1 + .08 * wind; b[2].scale.setScalar(s); R.position.x = Math.sin(a.t * 45) * .02 * wind; }
    }
    if (a.st === 'grab') { arm(5, -1.5, .25); arm(6, -1.5, -.25); }
    if (a.st === 'block') { arm(5, -2.2, .7); arm(6, -2.2, -.7); b[2].rotation.x = .35; }
    if (a.st === 'hurt' || a.st === 'held') { const j = Math.max(0, 1 - a.t * 4); b[1].rotation.x = -.35; b[2].rotation.x = -.3 - .2 * j; arm(5, .3, -1.0); arm(6, .3, 1.0); b[1].scale.set(1 + .14 * j, 1 - .14 * j, 1 + .14 * j); }
    if (a.st === 'thrown') { R.rotation.x = -a.t * 11; R.position.y = .3; arm(5, 0, -2.2); arm(6, 0, 2.2); }
    if (a.st === 'down' || a.st === 'dead') { const f = Math.min(1, a.t / .25); R.rotation.x = -1.5 * f; R.position.y = .22 * f; arm(5, .1, -1.5); arm(6, .1, 1.5); const sq = a.y <= 0 && a.t < .45 ? Math.sin(a.t * 14) * .1 * Math.max(0, 1 - a.t * 2) : 0; b[0].scale.set(1 + sq, 1 - sq, 1 + sq); }
    if (a.st === 'getup') { const f = Math.max(0, 1 - a.t / .42); R.rotation.x = -1.5 * f; R.position.y = .22 * f; }
    r.turn.rotation.y += spin; if (!spin) r.turn.rotation.y = r.ang; else r.turn.rotation.y = r.ang + spin;
    let s = scale; if (a.st === 'dead') s *= Math.max(.01, 1 - (a.t / .7));
    r.place(a.x || 0, a.y || 0, a.z || 0, s);
  }
}
const mix = c => '#' + new THREE.Color(c).lerp(new THREE.Color(0xfff6e6), .55).getHexString();
