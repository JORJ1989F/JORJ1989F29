/* Loose Threads Beta: the fighting itself. No drawing and no sound here, so a script can play it through.
   Produced by Jack Orville Rose Jr. */
import { HEROES, FOES, BOSSES, MOVES, WEAPONS, STAGES, DIFF, PROPS, PROPSET } from './data.js';
export const SEG = 13, HALF = 6.2, DT = 1 / 60;
const G = 22, clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const angDiff = (a, b) => Math.atan2(Math.sin(a - b), Math.cos(a - b));

function actor(o) { return Object.assign({ x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, face: Math.PI, st: 'idle', t: 0, move: null, hit: new Set(), inv: 0, flash: 0, weapon: null, ammo: 0, walk: 0, stun: 0 }, o); }
let ids = 1;

export function createGame({ stage = 0, heroes = ['pip'], difficulty = 'normal', score = [], continues, hp = [], seed = 7 } = {}) {
  const S = STAGES[stage], D = DIFF[difficulty] || DIFF.normal; let s = seed + stage * 977;
  const g = { stage, S, D, difficulty, seg: 0, wave: 0, open: false, status: 'play', t: 0, clearT: 0, events: [], foes: [], items: [], props: [], shots: [], broken: 0, haz: null, hazT: 7,
    continues: continues === undefined ? D.continues : continues, boss: null, rnd: () => ((s = (s * 48271) % 2147483647) / 2147483647) };
  g.players = heroes.map((h, i) => { const H = HEROES[h]; return actor({ id: ids++, slot: i, hero: h, H, player: true, x: (i - (heroes.length - 1) / 2) * 1.6, z: -1.6, hp: hp[i] > 0 ? Math.max(hp[i], H.hp * .5) : H.hp, max: H.hp, scale: H.scale, score: score[i] || 0, combo: 0, comboT: 0, press: {}, buf: {} }); });
  furnish(g); spawnWave(g);
  return g;
}

/* crates, stalls, benches and what lies about */
const LOOT = ['cake', 'cookie', 'button', 'broom', 'cookie', 'pan', 'button', 'yarn', 'bat', 'blaster', 'cake', 'button'];
function furnish(g) {
  const set = PROPSET[g.S.place.id];
  const free = (x, z, r) => !g.props.some(p => Math.hypot(p.x - x, p.z - z) < p.r + r + .12);
  const put = (kind, x, z, sg) => { const P = PROPS[kind]; if (!free(x, z, P.r)) return false; const n = g.props.length;
    g.props.push({ id: ids++, x, z, r: P.r, hp: P.hp, kind, drop: P.loot || (n % 3 === 0) ? LOOT[(g.stage * 3 + sg * 5 + n * 7) % LOOT.length] : null, seg: sg, dead: false, shake: 0 }); return true; };
  for (let sg = 0; sg < g.S.segs.length; sg++) {
    const back = -(sg + 1) * SEG;
    let side = 1, k = g.stage * 2 + sg * 3;
    /* both kerbs are crowded */
    for (let tries = 0, got = 0; tries < 60 && got < 10; tries++) {
      const kind = set[k % set.length], P = PROPS[kind]; side = -side;
      const x = side * (HALF - P.r * .6 - g.rnd() * 1.7), z = back + 1.3 + g.rnd() * (SEG - 3.2);
      if (put(kind, x, z, sg)) { got++; k++; }
    }
    /* and a few things out in the open, clear of where the fighters start */
    for (let i = 0; i < 2; i++) { const x = (i ? 1 : -1) * (1.5 + g.rnd() * 1.4), z = back + 2.5 + g.rnd() * (SEG - 6); put(['keg', 'pot', 'chair', 'crate'][(g.stage + sg + i) % 4], x, z, sg); }
  }
  g.items.push({ id: ids++, kind: ['broom', 'bat', 'pan'][g.stage % 3], x: 2.6, z: -5.5, uses: 0 });
}

function spawnWave(g) {
  const list = g.S.segs[g.seg][g.wave]; if (!list) return false;
  const boss = list[0] === 'BOSS', names = boss ? list.slice(1) : list.slice(), back = -(g.seg + 1) * SEG;
  if (g.players.length > 1 && !boss) names.push(names[0]);
  names.forEach((k, i) => {
    const F = boss ? BOSSES[k] : FOES[k]; const side = i % 2 ? 1 : -1, first = g.seg === 0 && g.wave === 0;
    const hp = Math.round(F.hp * g.D.hp * (boss && g.players.length > 1 ? 1.5 : 1));
    const f = actor({ id: ids++, kind: k, F, boss, hp, max: hp, scale: F.scale, face: 0, cool: 1 + g.rnd() * 1.2 + i * .25, slot: i,
      x: side * (1 + (i >> 1) * 1.5 + g.rnd()), z: back + 1.4 + (i % 3) * .9, y: first ? 0 : 3.5 + i * .5, st: first ? 'idle' : 'enter' });
    g.foes.push(f); if (boss) { g.boss = f; g.events.push({ t: 'boss', name: F.name, x: f.x, z: f.z }); }
    else if (!first) g.events.push({ t: 'spawn', x: f.x, z: f.z });
  });
  return true;
}

const set = (a, st, move) => { a.st = st; a.t = 0; a.move = move || null; a.hit.clear(); };
const busy = a => a.st !== 'idle' && a.st !== 'walk';

function bounds(g, a) {
  a.x = clamp(a.x, -HALF, HALF);
  const front = -.6, back = -(g.seg + 1) * SEG + .7;
  if (a.player) a.z = clamp(a.z, g.open ? back - SEG : back, -g.seg * SEG + (g.seg ? 2.5 : front));
  else a.z = clamp(a.z, back, -g.seg * SEG - .2);
}

function hurt(g, t, dmg, from, push, down) {
  if (t.hp <= 0 || t.inv > 0 || t.st === 'down' || t.st === 'getup' || t.st === 'dead' || t.st === 'enter') return false;
  const dx = t.x - from.x, dz = t.z - from.z, d = Math.hypot(dx, dz) || 1;
  if (!t.player) {
    /* a guard raises its helmet to plain punches from the front */
    const facing = Math.abs(angDiff(Math.atan2(-dx, -dz), t.face)) < 1.1;
    if (t.F.guard && !down && !busy(t) && facing && g.rnd() < t.F.guard) { set(t, 'block'); g.events.push({ t: 'block', x: t.x, y: t.y + 1, z: t.z }); return true; }
  } else dmg *= g.D.dmg;
  t.hp -= dmg; t.flash = .14;
  g.events.push({ t: 'hit', x: t.x - dx / d * .3, y: t.y + .8 * t.scale, z: t.z - dz / d * .3, dmg: Math.round(dmg), heavy: down || dmg >= 14, player: !!t.player, id: t.id });
  if (from.player) { from.score += Math.round(dmg) * 10; from.combo++; from.comboT = 1.6; }
  if (t.holding) release(g, t);
  const armour = (t.boss || (t.F && t.F.heavy)) && !down && dmg < 14;
  if (t.hp <= 0) { t.hp = 0; set(t, 'down'); t.vx = dx / d * (push + 2); t.vz = dz / d * (push + 2); t.vy = 5; dropHeld(g, t); if (from.player && t.F) from.score += t.F.score;
    g.events.push({ t: t.player ? 'ko' : t.boss ? 'bossDown' : 'defeat', x: t.x, y: .6, z: t.z }); return true; }
  if (armour) return true;
  if (down && !(t.boss && g.rnd() < .5)) { set(t, 'down'); t.vx = dx / d * push; t.vz = dz / d * push; t.vy = 4.2; if (t.player) dropHeld(g, t); }
  else if (!(t.boss && t.st === 'attack' && g.rnd() < .5)) { set(t, 'hurt'); t.vx = dx / d * push; t.vz = dz / d * push; t.face = Math.atan2(-dx, -dz); }
  return true;
}
function release(g, a) { if (a.holding) { if (a.holding.st === 'held') set(a.holding, 'idle'); a.holding = null; } }
function dropHeld(g, a) { if (a.weapon) { g.items.push({ id: ids++, kind: a.weapon, x: clamp(a.x + .6, -HALF, HALF), z: a.z, uses: a.ammo, wait: .5 }); a.weapon = null; a.ammo = 0; } }

/* pieces fly, snacks spill, and a fizz keg takes its neighbours with it */
function burstAt(g, kind, x, z, from) {
  const P = PROPS[kind]; g.events.push({ t: 'break', x, y: .5, z, kind, stuff: P.stuff, c: P.c });
  if (!P.blast) return;
  g.events.push({ t: 'boom', x, z, r: P.blast });
  for (const f of g.foes) if (f.hp > 0 && Math.hypot(f.x - x, f.z - z) < P.blast) hurt(g, f, 30, { x, z, player: true, score: 0, combo: 0 }, 7, true);
  for (const q of g.props) if (!q.dead && Math.hypot(q.x - x, q.z - z) < P.blast * .8) smash(g, q, 30, from);
}
function smash(g, p, dmg, from) {
  if (p.dead) return;
  const P = PROPS[p.kind]; p.hp -= dmg; p.shake = .2; g.events.push({ t: 'thud', x: p.x, y: .6, z: p.z, c: P.c });
  if (p.hp > 0) return;
  p.dead = true; g.broken++; if (from && from.player) from.score += 100;
  if (p.drop) { const n = P.loot || 1; for (let i = 0; i < n; i++) g.items.push({ id: ids++, kind: i ? ['cookie', 'button', 'cake', 'button'][(i + p.id) % 4] : p.drop, x: clamp(p.x + (i ? Math.cos(i * 2.1) * .9 : 0), -HALF, HALF), z: p.z + (i ? Math.sin(i * 2.1) * .9 : 0), uses: 0, wait: .3 }); }
  if (P.leaves) g.items.push({ id: ids++, kind: P.leaves, x: clamp(p.x * .85, -HALF, HALF), z: p.z + .4, uses: 0, wait: .35 });
  burstAt(g, p.kind, p.x, p.z, from);
}

/* everything a swing can reach, once each */
function strike(g, a, M, dmg, reach) {
  const R = (reach || M.reach) * (a.scale > 1 ? 1 + (a.scale - 1) * .7 : 1), targets = a.player ? g.foes : g.players;
  const reaches = (x, z, r) => { const dx = x - a.x, dz = z - a.z, d = Math.hypot(dx, dz); if (d > R + r) return false; return M.round || d < .55 || Math.abs(angDiff(Math.atan2(dx, dz), a.face)) < M.wide + .1; };
  for (const t of targets) { if (a.hit.has(t.id) || t.hp <= 0 || Math.abs(t.y - a.y) > 1.6 || !reaches(t.x, t.z, .3 * t.scale)) continue; a.hit.add(t.id); if (hurt(g, t, dmg, a, M.push, M.down) && M.stun && t.st === 'hurt') t.stun = M.stun; }
  if (a.player) for (const p of g.props) { if (p.dead || a.hit.has(p.id) || !reaches(p.x, p.z, p.r)) continue; a.hit.add(p.id); smash(g, p, dmg, a); }
}

function shoot(g, a, kind, speed, dmg) { const fx = Math.sin(a.face), fz = Math.cos(a.face); g.shots.push({ id: ids++, kind, x: a.x + fx * .6, y: a.y + .8 * a.scale, z: a.z + fz * .6, vx: fx * speed, vz: fz * speed, t: 0, dmg, owner: a, hit: new Set() }); g.events.push({ t: kind === 'button' ? 'shot' : 'throw', x: a.x, z: a.z }); }

function startPlayerMove(g, a, name) {
  set(a, 'attack', name); a.airborne = a.y > 0;
  if (name === 'special') { a.hp = Math.max(1, a.hp - MOVES.special.cost); a.inv = Math.max(a.inv, .5); g.events.push({ t: 'special', x: a.x, z: a.z }); }
  else g.events.push({ t: 'swing', x: a.x, z: a.z, move: name });
}

export const liftable = (g, a) => { let best = null, bd = 1e9; for (const q of g.props) { if (q.dead || !WEAPONS[q.kind]) continue; const d = Math.hypot(q.x - a.x, q.z - a.z) - q.r; if (d < .75 && d < bd) { bd = d; best = q; } } return best; };
const nearestItem = (g, a) => g.items.find(i => !(i.wait > 0) && WEAPONS[i.kind] && Math.hypot(i.x - a.x, i.z - a.z) < .85);

function player(g, p, inp, dt) {
  const pr = k => inp[k] && !p.press[k];
  for (const k of ['attack', 'kick', 'jump', 'grab', 'special']) { if (pr(k)) p.buf[k] = .18; else if (p.buf[k] > 0) p.buf[k] -= dt; p.press[k] = !!inp[k]; }
  const take = k => p.buf[k] > 0 && (p.buf[k] = 0, true);
  if (p.hp <= 0) return;
  let mx = inp.x || 0, mz = inp.y || 0; const ml = Math.hypot(mx, mz); if (ml > 1) { mx /= ml; mz /= ml; }
  const free = !busy(p);
  if (p.st === 'grab') {
    const t = p.holding; if (!t || t.hp <= 0 || t.st !== 'held') { release(g, p); set(p, 'idle'); return; }
    t.x = p.x + Math.sin(p.face) * .85; t.z = p.z + Math.cos(p.face) * .85; t.face = p.face + Math.PI;
    if (p.t > 2.2) { release(g, p); set(p, 'idle'); }
    else if (take('attack')) { p.knees = (p.knees || 0) + 1; t.st = 'idle'; const last = p.knees >= 3; hurt(g, t, MOVES.knee.dmg * p.H.power, p, last ? 5 : 0, last); if (last || t.hp <= 0) { p.holding = null; set(p, 'idle'); } else { set(t, 'held'); p.t = Math.min(p.t, 1.4); } }
    else if (take('kick') || take('grab')) { if (ml > .3) { p.face = Math.atan2(mx, mz); t.x = p.x; t.z = p.z; } p.holding = null; set(p, 'attack', 'throw'); set(t, 'thrown'); t.vx = Math.sin(p.face) * 8.5; t.vz = Math.cos(p.face) * 8.5; t.vy = 4.5; t.thrower = p; g.events.push({ t: 'throw', x: p.x, z: p.z }); }
    return;
  }
  if (p.st === 'attack') {
    const M = MOVES[p.move], W = p.weapon && WEAPONS[p.weapon];
    if (p.t >= M.a && p.t <= M.b) {
      if (p.move === 'shoot') { if (!p.hit.size && W) { p.hit.add(0); shoot(g, p, 'button', 17, W.dmg * p.H.power); if (--p.ammo <= 0) p.weapon = null; } }
      else if (p.move === 'throw') { if (!p.hit.size && W && W.thrown) { p.hit.add(0); if (W.over) { shoot(g, p, 'obj', 11, W.dmg * p.H.power); const s = g.shots[g.shots.length - 1]; s.obj = p.weapon; s.pierce = W.pierce; s.y = 1.6 * p.scale; } else shoot(g, p, 'yarn', 12, W.dmg * p.H.power); if (--p.ammo <= 0) p.weapon = null; } }
      else if (p.move === 'swing' && W) { const before = p.hit.size; strike(g, p, M, W.dmg * p.H.power, W.reach); if (!before && p.hit.size && --p.ammo <= 0) { const P = PROPS[p.weapon]; g.events.push({ t: 'break', x: p.x, y: 1, z: p.z, stuff: P ? P.stuff : 'wood', c: P ? P.c : '#a87a48' }); p.weapon = null; } }
      else strike(g, p, M, M.dmg * p.H.power);
    }
    /* press again in time and the punches run on */
    if (p.move === 'jab1' && p.t > .16 && take('attack')) startPlayerMove(g, p, 'jab2');
    else if (p.move === 'jab2' && p.t > .18 && take('attack')) startPlayerMove(g, p, 'jab3');
    else if (p.t >= M.dur && p.y <= 0) set(p, 'idle');
  }
  if (free) {
    if (ml > .12) { p.vx = mx * p.H.speed; p.vz = mz * p.H.speed; p.face = Math.atan2(mx, mz); if (p.y <= 0) p.st = 'walk'; } else { p.vx *= .6; p.vz *= .6; if (p.y <= 0) p.st = 'idle'; }
    if (take('jump') && p.y <= 0) { p.vy = p.H.jump; p.y = .001; g.events.push({ t: 'jump', x: p.x, z: p.z }); }
    if (take('special') && p.y <= 0) startPlayerMove(g, p, 'special');
    else if (take('grab') && p.y <= 0) {
      const t = g.foes.find(f => f.hp > 0 && !f.boss && !(f.F.heavy && p.H.power < 1.2) && /idle|walk|hurt|block/.test(f.st) && Math.hypot(f.x - p.x, f.z - p.z) < 1.35);
      if (t) { p.holding = t; p.knees = 0; p.face = Math.atan2(t.x - p.x, t.z - p.z); set(p, 'grab'); set(t, 'held'); g.events.push({ t: 'grab', x: p.x, z: p.z }); }
      else { const it = nearestItem(g, p), q = !it && !p.weapon && liftable(g, p); if (it) pickUp(g, p, it); else if (q) { q.dead = true; p.weapon = q.kind; p.ammo = WEAPONS[q.kind].uses; p.face = Math.atan2(q.x - p.x, q.z - p.z); g.events.push({ t: 'take', x: p.x, z: p.z, kind: q.kind }); } else if (p.weapon) dropHeld(g, p); }
    } else if (take('kick')) { if (p.y > 0) startPlayerMove(g, p, 'air'); else if (p.weapon && WEAPONS[p.weapon].over) { aim(g, p, 9); startPlayerMove(g, p, 'throw'); } else startPlayerMove(g, p, 'kick'); }
    else if (take('attack')) {
      const it = p.y <= 0 && !p.weapon && nearestItem(g, p);
      if (it) pickUp(g, p, it);
      else if (p.y > 0) startPlayerMove(g, p, 'air');
      else if (p.weapon) { const W = WEAPONS[p.weapon]; aim(g, p, W.gun || W.thrown ? 9 : 2.6); startPlayerMove(g, p, W.gun ? 'shoot' : W.thrown ? 'throw' : 'swing'); }
      else { aim(g, p, 1.8); startPlayerMove(g, p, 'jab1'); }
    }
  }
}
/* a punch turns a little toward whoever is nearly in front */
function aim(g, p, range) { let best = null, bd = 1e9; for (const f of g.foes) { if (f.hp <= 0 || f.st === 'down') continue; const dx = f.x - p.x, dz = f.z - p.z, d = Math.hypot(dx, dz), a = Math.abs(angDiff(Math.atan2(dx, dz), p.face)); if (d < range && a < 1.0 && d + a < bd) { bd = d + a; best = Math.atan2(dx, dz); } } if (best !== null) p.face = best; }
function pickUp(g, p, it) { dropHeld(g, p); p.weapon = it.kind; p.ammo = it.uses || WEAPONS[it.kind].uses; g.items.splice(g.items.indexOf(it), 1); g.events.push({ t: 'take', x: p.x, z: p.z, kind: it.kind }); }

function foe(g, f, dt) {
  if (f.hp <= 0 || busy(f) && f.st !== 'attack') return;
  const live = g.players.filter(p => p.hp > 0); if (!live.length) return;
  let p = live[0]; for (const q of live) if (Math.hypot(q.x - f.x, q.z - f.z) < Math.hypot(p.x - f.x, p.z - f.z)) p = q;
  const dx = p.x - f.x, dz = p.z - f.z, d = Math.hypot(dx, dz) || .01;
  if (f.st === 'attack') {
    const M = MOVES[f.move];
    if (f.t < M.a * .6) f.face = Math.atan2(dx, dz);
    if (M.lunge) { const on = f.t > M.a * .9 && f.t < M.b; const s = on ? M.lunge : 0; if (f.move === 'spin' && on) f.face += 0; f.vx = Math.sin(f.move === 'spin' ? Math.atan2(dx, dz) : f.face) * s; f.vz = Math.cos(f.move === 'spin' ? Math.atan2(dx, dz) : f.face) * s; if ((f.move === 'foeDive' || f.move === 'pounce') && f.t > M.a * .9 && f.y <= 0 && !f.dived) { f.dived = true; f.vy = 4.5; f.y = .001; } }
    if (f.t >= M.a && f.t <= M.b) {
      if (f.move === 'foeToss') { if (!f.hit.size) { f.hit.add(0); shoot(g, f, f.boss ? 'barrel' : 'spool', 8.5, M.dmg); if (f.kind === 'moth' || f.F.spread) for (const off of [-.45, .45]) { f.face += off; shoot(g, f, 'spool', 8, f.boss ? M.dmg : 6); f.face -= off; } } }
      else { if (f.move === 'slam' && !f.boom) { f.boom = true; g.events.push({ t: 'slam', x: f.x, z: f.z }); } strike(g, f, M, M.dmg); if (f.move === 'spin' && f.t % .5 < dt) f.hit.clear(); }
    }
    if (f.t >= M.dur && f.y <= 0) { set(f, 'idle'); f.vx = f.vz = 0; f.cool = (f.boss ? .55 : 1.1) + g.rnd() * (f.boss ? .9 : 1.6) * (g.difficulty === 'hard' ? .6 : g.difficulty === 'easy' ? 1.5 : 1); }
    return;
  }
  f.cool -= dt; f.face = Math.atan2(dx, dz);
  if (f.kind === 'moth' && f.hp < f.max * (f.summoned ? .3 : .65) && (f.summoned || 0) < 2) { f.summoned = (f.summoned || 0) + 1; f.F.summons.forEach((k, i) => { const F = FOES[k]; g.foes.push(actor({ id: ids++, kind: k, F, hp: F.hp, max: F.hp, scale: F.scale, x: (i ? 3 : -3), z: f.z + 1, y: 4, st: 'enter', cool: 1.5, slot: i + 1 })); }); g.events.push({ t: 'summon', x: f.x, z: f.z }); }
  const rushing = g.foes.filter(o => o !== f && o.st === 'attack' && !o.boss).length, turn = f.boss || rushing < g.D.rush;
  /* ready and allowed: close in. Otherwise circle at a polite distance */
  const want = turn && f.cool <= 0;
  const M0 = f.next || (f.next = f.F.moves[Math.floor(g.rnd() * f.F.moves.length)]), M = MOVES[M0];
  const range = M0 === 'foeToss' ? 5.5 : M0 === 'charge' || M0 === 'spin' ? 5 : M0 === 'foeDive' ? 3 : M0 === 'slide' || M0 === 'roll' ? 4.2 : M0 === 'butt' || M0 === 'pounce' ? 2.8 : M.reach * .9;
  if (want && d < range + .15 && Math.abs(p.y) < 1 && p.st !== 'down') { set(f, 'attack', M0); f.next = null; f.boom = false; f.dived = false; f.vx = f.vz = 0; g.events.push({ t: 'windup', x: f.x, z: f.z, boss: f.boss, move: M0 }); return; }
  let tx, tz;
  if (want) { tx = p.x - dx / d * range * .8; tz = p.z - dz / d * range * .8; }
  else { const a = (f.slot * 2.1 + g.t * .25) % (Math.PI * 2), r = f.F.ranged || (f.F.skittish && f.cool > 0) ? 4.8 : 2.6; tx = p.x + Math.sin(a) * r; tz = p.z + Math.cos(a) * r; }
  tx = clamp(tx, -HALF, HALF); tz = clamp(tz, -(g.seg + 1) * SEG + .7, -g.seg * SEG - .2);
  const ex = tx - f.x, ez = tz - f.z, e = Math.hypot(ex, ez);
  if (e > .18) { const s = f.F.speed * (want ? 1 : .65); f.vx = ex / e * s; f.vz = ez / e * s; f.st = 'walk'; } else { f.vx = f.vz = 0; f.st = 'idle'; }
  /* nobody stands inside anybody */
  for (const o of g.foes) if (o !== f && o.hp > 0) { const ox = f.x - o.x, oz = f.z - o.z, od = Math.hypot(ox, oz); if (od > 0 && od < .7) { f.vx += ox / od * 1.6; f.vz += oz / od * 1.6; } }
}

function physics(g, a, dt) {
  a.t += dt; a.inv = Math.max(0, a.inv - dt); a.flash = Math.max(0, a.flash - dt);
  if (a.st === 'held') return;
  a.x += a.vx * dt; a.z += a.vz * dt;
  if (a.y > 0 || a.vy > 0) { a.vy -= G * dt; a.y += a.vy * dt; if (a.y <= 0) { a.y = 0; a.vy = 0; if (a.st !== 'down' && a.st !== 'thrown') g.events.push({ t: 'land', x: a.x, z: a.z }); } }
  if (a.st === 'thrown') {
    const list = g.foes; for (const o of list) if (o !== a && o.hp > 0 && !a.hit.has(o.id) && Math.hypot(o.x - a.x, o.z - a.z) < 1.0) { a.hit.add(o.id); hurt(g, o, MOVES.throw.dmg * .8, a, 5, true); if (a.thrower) a.thrower.score += 200; }
    for (const p of g.props) if (!p.dead && Math.hypot(p.x - a.x, p.z - a.z) < .9) smash(g, p, 30, a.thrower);
    if (a.y <= 0) { const t = a.thrower; set(a, 'down'); hurt2(g, a, MOVES.throw.dmg * (t ? t.H.power : 1), t); }
  }
  if (a.st === 'down') { if (a.y <= 0) { a.vx *= .86; a.vz *= .86; } if (a.hp > 0 && a.t > (a.player ? .9 : a.boss ? .8 : 1.15) && a.y <= 0) { set(a, 'getup'); } else if (a.hp <= 0 && a.t > 1.1) set(a, 'dead'); }
  else if (a.st === 'getup') { if (a.t > .42) { set(a, 'idle'); a.inv = a.player ? 1.2 : .25; } }
  else if (a.st === 'hurt') { a.vx *= .85; a.vz *= .85; if (a.t > (a.player ? .28 : .34) + (a.stun || 0)) { set(a, 'idle'); a.stun = 0; a.vx = a.vz = 0; if (!a.player) a.cool = Math.max(a.cool, .35); } }
  else if (a.st === 'block') { if (a.t > .4) { set(a, 'idle'); a.cool = Math.min(a.cool, .25); } }
  else if (a.st === 'enter') { if (a.y <= 0) set(a, 'idle'); else if (a.y > 0 && a.vy === 0) a.vy = -.01; }
  else if (a.st === 'attack' || a.st === 'grab') { if (!a.move || !MOVES[a.move].lunge) { if (a.y <= 0) { a.vx *= .7; a.vz *= .7; } } }
  if (a.st === 'walk') a.walk = (a.walk + dt * Math.hypot(a.vx, a.vz) * .55) % 1;
  bounds(g, a);
  if (a.y <= 0) for (const p of g.props) if (!p.dead) { const dx = a.x - p.x, dz = a.z - p.z, d = Math.hypot(dx, dz), r = p.r + .28; if (d < r && d > 0) { a.x = p.x + dx / d * r; a.z = p.z + dz / d * r; a.x = clamp(a.x, -HALF, HALF); } }
}
function hurt2(g, t, dmg, from) { t.hp = Math.max(0, t.hp - dmg); t.flash = .14; g.events.push({ t: 'hit', x: t.x, y: .4, z: t.z, dmg: Math.round(dmg), heavy: true, id: t.id }); if (from) { from.score += Math.round(dmg) * 10; if (t.hp <= 0) from.score += t.F.score; } if (t.hp <= 0) g.events.push({ t: 'defeat', x: t.x, y: .5, z: t.z }); }

/* now and then something tears across: a warning first, then jump it or get out of the way */
function hazard(g, dt) {
  const h = g.haz;
  if (!h) {
    if (g.open || (g.boss && g.boss.hp > 0) || !g.foes.some(f => f.hp > 0)) return;
    if ((g.hazT -= dt) > 0) return;
    const p = g.players.find(q => q.hp > 0); if (!p) return;
    const dir = g.rnd() < .5 ? 1 : -1;
    g.haz = { dir, x: -dir * (HALF + 2.2), z: clamp(p.z, -(g.seg + 1) * SEG + 1.4, -g.seg * SEG - 1.4), warn: 1.3, hit: new Set() };
    g.events.push({ t: 'hazwarn', x: g.haz.x, z: g.haz.z }); return;
  }
  if (h.warn > 0) { h.warn -= dt; if (h.warn <= 0) g.events.push({ t: 'haz', x: h.x, z: h.z }); return; }
  h.x += h.dir * 10 * dt;
  for (const a of g.players.concat(g.foes)) if (a.hp > 0 && !(a.player && g.difficulty === 'easy') && !h.hit.has(a.id) && a.y < .65 && Math.abs(a.z - h.z) < .75 && Math.abs(a.x - h.x) < .75) { h.hit.add(a.id); if (a.st === 'grab') release(g, a); hurt(g, a, a.player ? 9 : 24, { x: h.x - h.dir, z: a.z, score: 0, combo: 0 }, 6, true); }
  for (const q of g.props) if (!q.dead && Math.abs(q.z - h.z) < .7 && Math.abs(q.x - h.x) < .7) smash(g, q, 99, null);
  if (Math.abs(h.x) > HALF + 2.4) { g.haz = null; g.hazT = 11 + g.rnd() * 7; }
}

export function step(g, inputs, dt = DT) {
  g.events.length = 0; g.t += dt;
  if (g.status !== 'play') return g;
  g.players.forEach((p, i) => { if (p.comboT > 0) { p.comboT -= dt; if (p.comboT <= 0) p.combo = 0; } player(g, p, inputs[i] || {}, dt); });
  for (const f of g.foes) foe(g, f, dt);
  for (const a of g.players) physics(g, a, dt);
  for (const a of g.foes) physics(g, a, dt);
  for (const s of g.shots) {
    s.t += dt; s.x += s.vx * dt; s.z += s.vz * dt;
    if (s.kind === 'obj') { /* a thrown thing ploughs through, then shatters */
      s.y = Math.max(.45, s.y - dt * 2.4);
      for (const t of g.foes) if (!s.done && t.hp > 0 && !s.hit.has(t.id) && Math.hypot(t.x - s.x, t.z - s.z) < .6 + .25 * t.scale) { s.hit.add(t.id); if (hurt(g, t, s.dmg, { x: s.x - s.vx * .1, z: s.z - s.vz * .1, player: true, score: 0, combo: 0 }, 7, true)) { s.owner.score += Math.round(s.dmg) * 10; if (t.hp <= 0 && t.F) s.owner.score += t.F.score; if (--s.pierce <= 0) s.done = true; } }
      for (const q of g.props) if (!s.done && !q.dead && Math.hypot(q.x - s.x, q.z - s.z) < q.r + .35) { smash(g, q, s.dmg, s.owner); if (--s.pierce <= 0) s.done = true; }
      if (s.t > .9 || Math.abs(s.x) > HALF + .3) s.done = true;
      if (s.done) burstAt(g, s.obj, s.x, s.z, s.owner);
      continue;
    }
    const list = s.owner.player ? g.foes : g.players;
    for (const t of list) if (!s.done && t.hp > 0 && Math.hypot(t.x - s.x, t.z - s.z) < .35 + .25 * t.scale && s.y > t.y && s.y < t.y + 1.7 * t.scale) { if (hurt(g, t, s.dmg, { x: s.x - s.vx * .1, z: s.z - s.vz * .1, player: s.owner.player, score: 0, combo: 0 }, 4, s.kind !== 'button')) { s.done = true; if (s.owner.player) { s.owner.score += Math.round(s.dmg) * 10; if (t.hp <= 0 && t.F) s.owner.score += t.F.score; } } }
    if (s.owner.player) for (const p of g.props) if (!s.done && !p.dead && Math.hypot(p.x - s.x, p.z - s.z) < p.r + .1) { smash(g, p, s.dmg, s.owner); s.done = true; }
    if (s.t > 2 || Math.abs(s.x) > HALF + 1) s.done = true;
  }
  g.shots = g.shots.filter(s => !s.done);
  for (const p of g.props) p.shake = Math.max(0, p.shake - dt);
  hazard(g, dt);
  /* treats are taken by walking over them */
  for (const it of g.items.slice()) {
    if (it.wait > 0) { it.wait -= dt; continue; }
    if (WEAPONS[it.kind]) continue;
    const p = g.players.find(q => q.hp > 0 && Math.hypot(q.x - it.x, q.z - it.z) < .7); if (!p) continue;
    if (it.kind === 'cake') p.hp = Math.min(p.max, p.hp + 45); else if (it.kind === 'cookie') p.hp = Math.min(p.max, p.hp + 20); else p.score += 1000;
    g.items.splice(g.items.indexOf(it), 1); g.events.push({ t: it.kind === 'button' ? 'bonus' : 'heal', x: p.x, z: p.z });
  }
  g.foes = g.foes.filter(f => !(f.st === 'dead' && f.t > .7));
  /* waves, doors and the end */
  const alive = g.foes.filter(f => f.hp > 0).length;
  if (!g.open) {
    if (alive <= (g.S.segs[g.seg][g.wave + 1] && !g.boss ? 1 : 0) && g.S.segs[g.seg][g.wave + 1]) { g.wave++; spawnWave(g); }
    else if (!alive && !g.foes.length) {
      if (g.seg < g.S.segs.length - 1) { g.open = true; g.events.push({ t: 'go' }); }
      else { g.clearT += dt; if (g.clearT > .8) { g.status = 'clear'; g.bonus = g.broken * 100; g.players.forEach(p => { p.score += g.bonus; }); g.events.push({ t: 'clear' }); } }
    }
  } else {
    const lead = Math.min(...g.players.filter(p => p.hp > 0).map(p => p.z));
    if (lead < -(g.seg + 1) * SEG - 1.2) { g.seg++; g.wave = 0; g.open = false; g.haz = null; g.hazT = 5; g.players.forEach(p => { if (p.z > -g.seg * SEG) p.z = -g.seg * SEG - .4; }); spawnWave(g); }
  }
  if (g.players.every(p => p.hp <= 0 && (p.st === 'dead' || p.st === 'down') && p.t > 1)) { g.status = 'over'; g.events.push({ t: 'over' }); }
  return g;
}
/* use a continue: everyone back on their feet where the fight stands */
export function carryOn(g) {
  if (g.continues <= 0) return false; g.continues--; g.status = 'play';
  for (const p of g.players) { p.hp = p.max; set(p, 'getup'); p.inv = 2; }
  for (const f of g.foes) { f.cool = 1.5; if (f.st === 'attack') set(f, 'idle'); }
  return true;
}
