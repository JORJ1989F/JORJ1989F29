/* Loose Threads Beta: a plush street brawler. Drawing, screens and the order things happen in.
   Produced by Jack Orville Rose Jr. */
import { THREE, U, Q, clamp, lerp, TAU, allLoaded, onProgress, tx } from '../gfx/kit.js';
import { Post } from '../gfx/post.js';
import { setShells } from '../gfx/plush.js';
import { PROPS, HAZARD, HEROES, FOES, BOSSES, WEAPONS, MOVES, PLACES, STAGES, STORY, GRAN, DIFF, PRODUCER } from './data.js';
import { createGame, step, carryOn, liftable, DT, SEG, HALF } from './fight.js';
import { propMesh, hazardMesh, warnMesh } from './props.js';
import { buildLife } from './life.js';
import { Toy, weaponMesh as weaponOf } from './cast.js';
import { buildStage, skyDome, treatMesh, shotMesh, LOOK } from './world.js';
import { opt, disk, SET } from './settings.js';
import * as Snd from './audio.js';
import { sfx } from './audio.js';
import * as In from './input.js';
import { initComic, comicEvent, clearComic, drawComic } from './comic.js';
import { $, el, show, current, menuKey, reshow, toast, confirm, glyph, keyName, padStyle } from './ui.js';

const LP = window.LoadPage, BOOT = window.LTBOOT, canvas = $('gl'), now = () => performance.now();
let post, scene, camera, sun, hemi, lamps = [], world = null, sky = null, envRT = null, pmrem;
let life = null, G = null, toys = new Map(), meshes = new Map(), acc = 0, last = now(), clock = 0, state = 'boot', shake = 0, flash = 0, hitstop = 0, bossSeen = false, lowT = 0, stepT = [0, 0];
let run = { heroes: ['pip'], difficulty: 'normal', stage: 0, score: [0], hp: [], continues: undefined };
const cam = { x: 0, z: 0 }; let slowT = 0, scaleDrop = 1, frameN = 0, fpsT = 0, fps = 0;

/* ---------- picture ---------- */
function setup() {
  Q.tier = BOOT.tier; Q.ultra = BOOT.ultra; Q.tex = opt.get('tex') ? 1024 : 512; Q.dir = opt.get('tex') ? 'tex/' : 'tex/lo/';
  window.PVOPT = { val: k => k === 'fur' ? +opt.name('fur') : undefined };
  post = new Post(canvas); pmrem = new THREE.PMREMGenerator(post.r);
  scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(42, 16 / 9, .2, 220); camera.layers.enable(5); camera.layers.enable(6);
  sun = new THREE.DirectionalLight(0xffffff, 3); sun.castShadow = true; Object.assign(sun.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, near: 1, far: 60 }); sun.shadow.bias = -.0004; sun.shadow.normalBias = .03; scene.add(sun, sun.target); post.sun = sun;
  hemi = new THREE.HemisphereLight(0xffffff, 0x444444, 1); scene.add(hemi);
  for (let i = 0; i < 5; i++) { const l = new THREE.PointLight(0xffffff, 0, 9, 1.6); scene.add(l); lamps.push(l); }
  initFx(); apply('*');
  addEventListener('resize', size); size();
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); if (G && state === 'play') pause(); toast('The picture was lost. Bringing it back...', 6000); setTimeout(() => location.reload(), 4000); });
}
function renderSize() {
  const dpr = Math.min(3, devicePixelRatio || 1), W = innerWidth * dpr, H = innerHeight * dpr, r = opt.get('res'), cap = [720, 1080, 1440, 2160, 2160][r];
  let k = Math.min(1, cap / Math.min(W, H), 3840 / Math.max(W, H), 2160 / Math.min(W, H)); if (r < 4) k = Math.min(3840 / Math.max(W, H), cap / Math.min(W, H));
  return [Math.round(W * k * scaleDrop), Math.round(H * k * scaleDrop)];
}
function size() {
  camera.aspect = innerWidth / innerHeight; camera.fov = camera.aspect < 1 ? 50 : 40; camera.updateProjectionMatrix();
  const [w, h] = renderSize(); post.size(w, h);
  document.body.classList.toggle('portrait', innerHeight > innerWidth); document.body.classList.toggle('short', innerHeight < 500);
}
function apply(id) {
  if (!post) return; const all = id === '*' || id === 'preset', on = k => all || id === k;
  if (on('msaa')) { post.msaa = [0, 2, 4][opt.get('msaa')]; post.ms = -1; }
  if (on('ao')) post.on.ao = opt.get('ao'); if (on('dof')) post.on.dof = opt.get('dof');
  if (on('bloom')) { post.on.bloom = opt.get('bloom') > 0; post.g.bloom.value = [0, .05, .09][opt.get('bloom')]; }
  if (on('fur')) setShells(+opt.name('fur'));
  if (on('shadows') || on('soft')) { const s = opt.get('shadows'); sun.castShadow = s > 0; const n = s === 2 ? 2048 : 1024; if (sun.shadow.mapSize.x !== n) { sun.shadow.mapSize.set(n, n); if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; } } sun.shadow.radius = [1, 2.5, 5][opt.get('soft')]; }
  if (on('aniso')) { Q.aniso = +opt.name('aniso').replace('x', ''); }
  if (on('bright')) post.g.uB.value = 1 + (opt.get('bright') - 3) * .07;
  if (on('contrast')) post.g.uC.value = 1 + (opt.get('contrast') - 3) * .07;
  if (on('color')) post.g.uS.value = 1 + (opt.get('color') - 3) * .12;
  if (on('vig')) post.g.vig.value = opt.get('vig') ? .2 : 0;
  if (on('grain')) post.g.grain.value = opt.get('grain') ? .03 : 0;
  if (on('cb')) post.g.cb.value = opt.get('cb');
  if (on('dist') && world) fog();
  if (on('res') || on('autores') || on('msaa')) { scaleDrop = 1; size(); }
  if (on('showfps')) $('fps').hidden = !opt.get('showfps');
  for (const k of ['motion', 'text', 'lefty']) document.body.classList.toggle(k, !!opt.get(k));
  document.body.dataset.hud = opt.get('hud'); document.body.dataset.tsize = opt.get('tsize'); document.body.dataset.talpha = opt.get('talpha'); document.body.dataset.tpos = opt.get('tpos');
  Snd.mix(); touchShow();
}
opt.on(apply);
const fog = () => { const [c, n, f] = world.look.fog, k = [.75, 1, 1.45][opt.get('dist')]; scene.fog.color.set(c); scene.fog.near = n * k; scene.fog.far = f * k; };

/* ---------- a place ---------- */
const PLACE_LIGHT = { tower: 'eve', market: 'day', park: 'night', under: 'night', docks: 'eve', rig: 'day', works: 'night', bakery: 'eve', roofs: 'eve', frost: 'day', fair: 'night', library: 'night', garden: 'day', palace: 'night' };
function load(stage) {
  if (world) { scene.remove(world.group); world.free(); scene.remove(sky); sky.geometry.dispose(); sky.material.dispose(); }
  clearActors();
  world = buildStage(stage, [.45, .75, 1][opt.get('clutter')]); scene.add(world.group);
  if (life) { scene.remove(life.group); life.free(); } life = buildLife(stage, [.45, .75, 1][opt.get('clutter')]); scene.add(life.group);
  const L = world.look; sky = skyDome(L.sky[0], L.sky[1]); scene.add(sky);
  scene.fog = scene.fog || new THREE.Fog(0, 1, 2); fog();
  const [sc, si] = L.sun; sun.color.set(sc); sun.intensity = si; hemi.color.set(L.hemi[0]); hemi.groundColor.set(L.hemi[1]); hemi.intensity = L.hemi[2];
  /* what shiny things reflect: this place's own sky, ground and a couple of its lamps */
  const es = new THREE.Scene(), dome = skyDome(L.sky[0], L.sky[1]); es.add(dome);
  const card = (c, x, y, z, s, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
  card(L.sun[0], 30, 40, 20, 26, 3); card(L.lamp, -40, 14, -10, 16, 2.2); card(L.hemi[1], 0, -40, 0, 140, .9);
  if (envRT) envRT.dispose(); envRT = pmrem.fromScene(es, 0, .5, 200); scene.environment = envRT.texture; scene.environmentIntensity = .7; es.traverse(o => { if (o.geometry) { o.geometry.dispose(); o.material.dispose(); } });
  post.g.exp.value = L.exp; scene.userData.clear = new THREE.Color(L.sky[1]);
}
function clearActors() { for (const t of toys.values()) dropToy(t); toys.clear(); for (const m of meshes.values()) scene.remove(m); meshes.clear(); for (const p of bits) p.life = 0; for (const c of chunks) c.life = 0; clearComic(); $('caption').classList.remove('on'); }
function dropToy(t) { scene.remove(t.o); if (t.ring) scene.remove(t.ring); if (t.rig && t.rig.sk) t.rig.sk.dispose(); }
function toy(key, D) { let t = toys.get(key); if (!t) { t = new Toy(D); toys.set(key, t); scene.add(t.o); } return t; }
function mesh(key, make) { let m = meshes.get(key); if (!m) { m = make(); meshes.set(key, m); scene.add(m); } return m; }
const ringGeo = new THREE.RingGeometry(.42, .56, 28).rotateX(-Math.PI / 2);
const ringMats = [0x6ff0ff, 0xffd23a, 0xff4a3a].map(c => new THREE.MeshBasicMaterial({ color: c, toneMapped: false }));

/* ---------- stuffing and sparks ---------- */
const bits = [], chunks = []; let bitMesh, starMesh, chunkMesh, chunkAt = 0; const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _s = new THREE.Vector3(), _p = new THREE.Vector3(), _c = new THREE.Color();
function initFx() {
  bitMesh = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ roughness: 1, emissive: 0x333333 }), 260);
  const sh = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * TAU, r = i % 2 ? .4 : 1; sh[i ? 'lineTo' : 'moveTo'](Math.sin(a) * r, Math.cos(a) * r); }
  starMesh = new THREE.InstancedMesh(new THREE.ShapeGeometry(sh), new THREE.MeshBasicMaterial({ toneMapped: false, side: THREE.DoubleSide }), 90);
  for (const m of [bitMesh, starMesh]) { m.frustumCulled = false; m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(m.instanceMatrix.count * 3), 3); scene.add(m); }
  for (let i = 0; i < 350; i++) bits.push({ life: 0 });
  chunkMesh = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ roughness: .7 }), 220); chunkMesh.frustumCulled = false; chunkMesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(220 * 3), 3); chunkMesh.count = 0; scene.add(chunkMesh);
  for (let i = 0; i < 220; i++) chunks.push({ life: 0 });
}
/* bits of whatever just broke: they bounce, then lie there a while */
function wreck(x, y, z, n, color) {
  n = Math.ceil(n * [.4, .75, 1][opt.get('particles')]);
  for (let i = 0; i < n; i++) { const c = chunks[chunkAt = (chunkAt + 1) % 220], a = Math.random() * TAU, v = 1.5 + Math.random() * 3.5;
    Object.assign(c, { x, y: y + Math.random() * .4, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v * .7, vy: 2 + Math.random() * 4, life: 3 + Math.random() * 2, w: .08 + Math.random() * .2, h: .04 + Math.random() * .06, d: .05 + Math.random() * .1, c: color, r: Math.random() * TAU, s: (Math.random() - .5) * 14 }); }
}
function drawChunks(dt) {
  let n = 0;
  for (const c of chunks) { if (c.life <= 0) continue; c.life -= dt; const floor = c.h / 2;
    if (c.y > floor || c.vy > 0) { c.vy -= 14 * dt; c.x += c.vx * dt; c.y += c.vy * dt; c.z += c.vz * dt; c.r += c.s * dt; if (c.y <= floor) { c.y = floor; if (c.vy < -2.5) { c.vy *= -.35; c.vx *= .6; c.vz *= .6; } else c.vy = 0; } }
    const lie = c.y <= floor && c.vy === 0, k = Math.min(1, c.life);
    _p.set(c.x, c.y, c.z); _q.setFromEuler(_e.set(lie ? 0 : c.r, c.r, lie ? 0 : c.r * .7)); _s.set(c.w * k, c.h * k, c.d * k); _m.compose(_p, _q, _s); chunkMesh.setMatrixAt(n, _m); chunkMesh.setColorAt(n++, _c.set(c.c)); }
  chunkMesh.count = n; chunkMesh.instanceMatrix.needsUpdate = true; chunkMesh.instanceColor.needsUpdate = true;
}
let bitAt = 0, starAt = 260;
function burst(x, y, z, n, color, star, power = 1) {
  n = Math.ceil(n * [.4, .75, 1][opt.get('particles')]);
  for (let i = 0; i < n; i++) { const b = bits[star ? (starAt = starAt >= 349 ? 260 : starAt + 1) : (bitAt = (bitAt + 1) % 260)]; const a = Math.random() * TAU, v = (1.2 + Math.random() * 2.4) * power;
    Object.assign(b, { x, y, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v * .6, vy: (1 + Math.random() * 3) * power, life: star ? .28 : .5 + Math.random() * .4, max: star ? .28 : .9, s: star ? .14 + Math.random() * .12 : .035 + Math.random() * .06, c: color, g: star ? 2 : 7, r: Math.random() * TAU, star }); }
}
function drawFx(dt) {
  drawChunks(dt);
  let na = 0, nb = 0;
  for (const b of bits) { if (b.life <= 0) continue; b.life -= dt; b.vy -= b.g * dt; b.vx *= .97; b.vz *= .97; b.x += b.vx * dt; b.y = Math.max(.03, b.y + b.vy * dt); b.z += b.vz * dt; const k = Math.min(1, b.life / b.max * 2);
    _p.set(b.x, b.y, b.z); _s.setScalar(b.s * (b.star ? .4 + k : k)); if (b.star) _q.copy(camera.quaternion).multiply(_qz.setFromAxisAngle(_z, b.r + b.life * 6)); else _q.setFromEuler(_e.set(b.r, b.r * 2 + b.life * 3, 0)); _m.compose(_p, _q, _s);
    const mm = b.star ? starMesh : bitMesh, i = b.star ? nb++ : na++; mm.setMatrixAt(i, _m); mm.setColorAt(i, _c.set(b.c)); }
  bitMesh.count = na; starMesh.count = nb; for (const m of [bitMesh, starMesh]) { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; }
}
const _qz = new THREE.Quaternion(), _z = new THREE.Vector3(0, 0, 1);

/* ---------- the fight ---------- */
const floorKind = () => ({ tower: 'wood', market: 'stone', park: 'soft', under: 'stone', docks: 'wood', rig: 'metal', works: 'metal', bakery: 'wood', roofs: 'stone', frost: 'soft', fair: 'soft', library: 'wood', garden: 'stone', palace: 'wood' })[G.S.place.id];
const heard = { boss: 'A boss arrives', boom: 'A keg bursts', windup: 'A foe winds up', go: 'The way is open', break: 'Something breaks', take: 'Picked up', heal: 'Snack eaten', slam: 'The ground shakes', summon: 'More are called', clear: 'Stage cleared' };
function events() {
  for (const e of G.events) {
    const x = clamp(((e.x || 0) - cam.x) / 7, -1, 1);
    sfx(e.t === 'hit' && e.heavy ? 'heavy' : e.t === 'bossDown' ? 'ko' : e.t === 'break' ? e.stuff : e.t, x);
    if (e.t === 'hazwarn') caption(HAZARD[G.S.place.id] + '! Jump it or move');
    if (opt.get('captions') && heard[e.t]) caption(heard[e.t]);
    if (opt.get('comic')) comicEvent(e, !!(opt.get('motion') || opt.get('flash')));
    if (e.t === 'hit') { burst(e.x, e.y, e.z, e.heavy ? 14 : 7, '#fdf6ea'); burst(e.x, e.y, e.z, e.heavy ? 6 : 3, e.player ? '#ff6a5a' : '#ffe060', true, e.heavy ? 1.3 : .8); hitstop = Math.max(hitstop, e.heavy ? .085 : .04); if (e.heavy && opt.get('shake') && !opt.get('motion')) shake = .22; In.rumble(e.heavy ? .7 : .35, e.heavy ? 160 : 80); if (!e.player) lastHit = e.id, lastHitT = 3; }
    else if (e.t === 'block') burst(e.x, e.y, e.z, 4, '#bfe8ff', true);
    else if (e.t === 'break') { wreck(e.x, e.y, e.z, 18, e.c); burst(e.x, e.y, e.z, 10, e.c, false, 1.3); burst(e.x, e.y, e.z, 7, '#fff0a0', true, 1.2); hitstop = Math.max(hitstop, .05); if (opt.get('shake') && !opt.get('motion')) shake = Math.max(shake, .14); }
    else if (e.t === 'thud') wreck(e.x, e.y, e.z, 3, e.c);
    else if (e.t === 'boom') { for (let i = 0; i < 20; i++) burst(e.x + Math.cos(i * .314) * e.r * .7, .3, e.z + Math.sin(i * .314) * e.r * .7, 2, i % 2 ? '#fff4d8' : '#ffb040', false, 1.2); burst(e.x, .9, e.z, 16, '#ffe060', true, 2.2); if (opt.get('shake') && !opt.get('motion')) shake = .42; In.rumble(1, 240); }
    else if (e.t === 'defeat' || e.t === 'bossDown') { burst(e.x, e.y + .3, e.z, 24, '#fdf6ea', false, 1.4); burst(e.x, e.y + .8, e.z, 8, '#ffe060', true, 1.4); }
    else if (e.t === 'slam') { for (let i = 0; i < 16; i++) burst(e.x + Math.cos(i * .39) * 2.2, .1, e.z + Math.sin(i * .39) * 2.2, 2, '#d8ccb8'); if (opt.get('shake') && !opt.get('motion')) shake = .4; In.rumble(1, 260); }
    else if (e.t === 'land') burst(e.x, .05, e.z, 4, '#d8ccb8', false, .5);
    else if (e.t === 'heal' || e.t === 'bonus') burst(e.x, 1, e.z, 8, e.t === 'heal' ? '#8ef08a' : '#ffd23a', true, .8);
    else if (e.t === 'boss') { banner(e.name, 'Big trouble'); Snd.music('boss'); bossSeen = true; }
    else if (e.t === 'go') banner('Onward', 'Walk up the screen');
    else if (e.t === 'clear') { state = 'won'; wonT = 0; Snd.music('win'); }
    else if (e.t === 'over') { state = 'overwait'; wonT = 0; Snd.music('lose'); }
  }
}
let lastHit = 0, lastHitT = 0, wonT = 0;
function caption(t) { const c = $('caption'); c.textContent = t; c.classList.add('on'); clearTimeout(c.h); c.h = setTimeout(() => c.classList.remove('on'), 1600); }
function banner(a, b) { const n = $('banner'); n.innerHTML = ''; el('b', '', a, n); el('i', '', b, n); n.classList.remove('on'); void n.offsetWidth; n.classList.add('on'); }

function inputs() { return G.players.map((p, i) => In.read(i, G.players.length)); }
let prevPause = false;
function simulate(dt) {
  const inp = inputs(), pk = inp.some(i => i.pause);
  if (pk && !prevPause && state === 'play') { prevPause = pk; return pause(); } prevPause = pk;
  if (state === 'play' || state === 'won' || state === 'overwait') {
    if (hitstop > 0) { hitstop -= dt; return; }
    acc += dt; let n = 0;
    while (acc >= DT && n < 5) { acc -= DT; n++; if (G.status === 'play') { step(G, inp); events(); } else { for (const a of G.players.concat(G.foes)) { a.t += DT; if (a.y > 0) { a.vy -= 22 * DT; a.y = Math.max(0, a.y + a.vy * DT); } } if (G.status === 'clear') for (const p of G.players) { p.st = 'idle'; p.cheer = 1; p.face = 0; } } }
    if (n === 5) acc = 0;
    if (state === 'won') { wonT += dt; if (wonT > 2.2) results(); }
    if (state === 'overwait') { wonT += dt; if (wonT > 1.6) gameOver(); }
    /* footsteps and the low-health heartbeat */
    G.players.forEach((p, i) => { if (p.st === 'walk') { stepT[i] -= dt; if (stepT[i] <= 0) { stepT[i] = .27; sfx('step', (p.x - cam.x) / 7, 0, floorKind()); } } });
    lowT -= dt; if (opt.get('low') && lowT <= 0 && G.players.some(p => p.hp > 0 && p.hp < p.max * .22)) { lowT = 1.1; sfx('beat'); }
    Snd.intensity(G.foes.some(f => f.hp > 0 && Math.hypot(f.x - G.players[0].x, f.z - G.players[0].z) < 5) ? 1 : 0);
    if (lastHitT > 0) lastHitT -= dt;
  }
}

/* ---------- drawing the fight ---------- */
function actors(dt) {
  const live = new Set();
  const vis = opt.get('vis');
  const one = (a, D) => {
    const key = 'a' + a.id; live.add(key); const t = toy(key, D); t.hold(a.weapon);
    const s = D.scale || 1; t.pose(a, clock, dt, s);
    if (a.inv > .3 && a.player && !opt.get('flash')) t.o.visible = (clock * 14 | 0) % 2 === 0 || a.st === 'down'; else t.o.visible = true;
    if (vis && a.hp > 0) { if (!t.ring) { t.ring = new THREE.Mesh(ringGeo, ringMats[a.player ? a.slot : 2]); scene.add(t.ring); } t.ring.visible = true; t.ring.position.set(a.x, .03, a.z); t.ring.scale.setScalar(s); } else if (t.ring) t.ring.visible = false;
  };
  for (const p of G.players) one(p, HEROES[p.hero]); for (const f of G.foes) one(f, f.F);
  for (const [k, t] of toys) if (!live.has(k)) { dropToy(t); toys.delete(k); }
  const seen = new Set();
  const put = (k, make, x, y, z) => { seen.add(k); const m = mesh(k, make); m.position.set(x, y, z); return m; };
  for (const p of G.props) if (!p.dead && p.z - cam.z < 9 && p.z - cam.z > -30) { const m = put('p' + p.id, () => { const g = propMesh(p.kind, G.S.pi); g.rotation.y = p.kind === 'bench' ? (p.x > 0 ? -1.57 : 1.57) : p.kind === 'vendor' || p.kind === 'stall' ? (p.x > 0 ? -.6 : .6) : (p.id % 7) * .25 - .75; return g; }, p.x, 0, p.z); m.rotation.z = p.shake > 0 ? Math.sin(clock * 60) * p.shake * .4 : 0; }
  const h = G.haz;
  if (h) {
    if (h.warn > 0) { const w = put('hw', () => warnMesh(HALF * 2), 0, 0, h.z); w.visible = opt.get('flash') ? true : (clock * 8 | 0) % 2 === 0; w.scale.x = h.dir; }
    else { const o = put('ho', () => { const g = new THREE.Group(); g.add(hazardMesh(G.S.place.id)); return g; }, h.x, .68, h.z); const c = o.children[0]; if (['market', 'under', 'fair', 'library', 'garden'].includes(G.S.place.id)) { c.position.y = Math.abs(Math.sin(clock * 14)) * .05; c.rotation.y = h.dir > 0 ? 0 : Math.PI; } else c.rotation.z = -h.x / .65; if (state === 'play' && Math.random() < .6) burst(h.x - h.dir * .5, .1, h.z, 1, '#d8ccb8', false, .5); }
  }
  for (const it of G.items) { const w = WEAPONS[it.kind]; if (w && w.prop) { put('i' + it.id, () => propMesh(it.kind, G.S.pi), it.x, 0, it.z); continue; } const m = put('i' + it.id, () => { if (!w) return treatMesh(it.kind); const g = new THREE.Group(); const inner = weaponOf(it.kind); inner.rotation.z = Math.PI / 2; inner.position.x = it.kind === 'yarn' || it.kind === 'blaster' ? 0 : -.6; g.add(inner); return g; }, it.x, w ? .25 : .12 + Math.sin(clock * 3 + it.id) * .06, it.z); if (!w) m.rotation.y = clock * 1.6; else m.rotation.y = it.id; }
  for (const s of G.shots) { if (s.kind === 'obj') { const m = put('s' + s.id, () => { const g = new THREE.Group(), o = propMesh(s.obj, G.S.pi); o.position.y = -.45; g.add(o); return g; }, s.x, s.y, s.z); m.rotation.set(clock * 9 * Math.cos(Math.atan2(s.vx, s.vz)), 0, -clock * 9 * Math.sin(Math.atan2(s.vx, s.vz))); continue; } const m = put('s' + s.id, () => shotMesh(s.kind), s.x, s.y, s.z); m.rotation.y = Math.atan2(s.vx, s.vz); if (s.kind !== 'button') m.rotation.x = clock * 9; }
  for (const [k, m] of meshes) if (!seen.has(k)) { scene.remove(m); meshes.delete(k); }
}

function follow(dt, snap) {
  let px = 0, pz = 0, lead = G ? G.players.filter(p => p.hp > 0) : []; if (G && !lead.length) lead = G.players;
  for (const p of lead) { px += p.x / lead.length; pz += p.z / lead.length; }
  const k = snap ? 1 : 1 - Math.exp(-dt * 5); cam.x += (px - cam.x) * k; cam.z += (pz - cam.z) * k;
  const narrow = Math.max(1, 1.35 / camera.aspect) ** .55, spread = lead.length > 1 ? Math.max(0, Math.hypot(lead[0].x - lead[1].x, lead[0].z - lead[1].z) - 4) * .35 : 0, d = narrow * (1 + spread / 9);
  const sx = camera.aspect < 1 ? .85 : .42;
  camera.position.set(cam.x * sx, .9 + 3.6 * d, cam.z - 1.4 + 8.6 * d); camera.lookAt(cam.x * (sx + .08), .9, cam.z - 1.5);
  if (shake > 0) { shake -= dt; const s = Math.max(0, shake) * .5; camera.position.x += Math.sin(clock * 71) * s; camera.position.y += Math.sin(clock * 93) * s; }
}
const _v = new THREE.Vector3();
function lights(x, z) {
  const d = world.look.sun[2]; sun.position.set(x + d[0] * 2, d[1] * 2, z + d[2] * 2); sun.target.position.set(x, 0, z - 2); sun.target.updateMatrixWorld();
  const near = world.lamps.map(l => [Math.hypot(l[0] - x, l[2] - (z - 2.5)), l]).sort((a, b) => a[0] - b[0]).slice(0, lamps.length + 1), far = near.length > lamps.length ? near[lamps.length][0] : 30;
  lamps.forEach((p, i) => { const n = near[i]; if (!n || !opt.get('lamps')) { p.intensity = 0; return; } const l = n[1]; p.position.set(l[0], l[1], l[2]); p.color.set(l[3]); p.distance = l[5]; p.intensity = l[4] * .55 * clamp((far - n[0]) / 4); });
  if (sky) sky.position.set(x * .4, 0, z);
  if (life) life.update(opt.get('motion') ? 0 : clock, z);
}
function fadeAround(x, y, z) { _v.set(x, y, z).project(camera); const d = camera.position.distanceTo(_p.set(x, y, z)); U.uFade.value.set(_v.x * camera.aspect, _v.y, .34, d - 1.6); }

/* ---------- head-up display ---------- */
const hud = { built: '' };
function buildHud() {
  const H = $('hud'); H.innerHTML = ''; hud.p = G.players.map((p, i) => { const b = el('div', 'who p' + i, null, H); const n = el('div', 'name', p.H.name, b); const bar = el('div', 'bar', null, b), lag = el('i', 'lag', null, bar), fill = el('i', '', null, bar); const s = el('div', 'score', '0', b), w = el('div', 'weap', '', b), c = el('div', 'combo', '', H); c.classList.add('c' + i); return { fill, lag, s, w, c, v: {} }; });
  const f = el('div', 'foe', null, H); hud.f = { box: f, name: el('div', 'name', '', f), bar: el('i', '', null, el('div', 'bar', null, f)) };
  const bb = el('div', 'bossbar', null, H); hud.b = { box: bb, name: el('div', 'name', '', bb), bar: el('i', '', null, el('div', 'bar', null, bb)) };
  hud.go = el('div', 'go', 'Onward', H); hud.stage = el('div', 'stagename', G.S.place.name + ' ' + (G.S.si + 1) + ' of 3: ' + G.S.name, H); hud.marks = el('div', 'marks', null, H); hud.lift = el('div', 'lift', null, H); hud.lift.hidden = true; hud.liftV = '';
  hud.keys = el('div', 'keys', null, H); hud.keysV = ''; hud.keysT = G.stage === 0 ? 40 : 12;
}
function drawHud() {
  G.players.forEach((p, i) => { const h = hud.p[i], w = (100 * p.hp / p.max).toFixed(1) + '%'; if (h.v.w !== w) { h.fill.style.width = h.lag.style.width = h.v.w = w; h.fill.classList.toggle('low', p.hp < p.max * .25); }
    if (h.v.s !== p.score) h.s.textContent = h.v.s = p.score; const wt = p.weapon ? WEAPONS[p.weapon].name + '  ' + p.ammo : ''; if (h.v.wt !== wt) h.w.textContent = h.v.wt = wt; const ct = p.combo > 2 ? p.combo + ' hits' : ''; if (h.v.ct !== ct) h.c.textContent = h.v.ct = ct; });
  const f = lastHitT > 0 && G.foes.find(o => o.id === lastHit && !o.boss && o.hp > 0); hud.f.box.hidden = !f; if (f) { hud.f.name.textContent = f.F.name; hud.f.bar.style.width = 100 * f.hp / f.max + '%'; }
  const bs = G.foes.filter(o => o.boss && o.hp > 0); hud.b.box.hidden = !bs.length; if (bs.length) { hud.b.name.textContent = bs.map(o => o.F.name).join(' and '); hud.b.bar.style.width = 100 * bs.reduce((a, o) => a + o.hp, 0) / bs.reduce((a, o) => a + o.max, 0) + '%'; }
  hud.go.hidden = !G.open;
  /* what Grab would do right here */
  let say = '', at = null, who = null;
  for (const p of G.players) { if (p.hp <= 0 || p.st === 'grab' || p.st === 'attack' || p.y > 0) continue;
    const it = !p.weapon && G.items.find(i => !(i.wait > 0) && WEAPONS[i.kind] && Math.hypot(i.x - p.x, i.z - p.z) < .85), q = !p.weapon && !it && liftable(G, p);
    if (it) { say = 'Pick up ' + WEAPONS[it.kind].name.toLowerCase(); at = it; who = p; break; } if (q) { say = 'Lift ' + WEAPONS[q.kind].name.toLowerCase(); at = q; who = p; break; }
    if (p.weapon && WEAPONS[p.weapon].over) { say = 'Throw'; at = p; who = p; break; } }
  if (at) { _v.set(at.x, say === 'Throw' ? 2.6 : 1.35, at.z).project(camera); hud.lift.style.transform = `translate(${(_v.x + 1) * innerWidth / 2}px,${(1 - _v.y) * innerHeight / 2}px)`; const sig = say + In.mode + who.slot; if (hud.liftV !== sig) { hud.liftV = sig; hud.lift.innerHTML = ''; const box = el('span', '', null, hud.lift); box.append(glyph(say === 'Throw' ? 'attack' : 'grab', In.padName, who.slot), ' ' + say); } }
  hud.lift.hidden = !at;
  if (hud.keysT > 0) hud.keysT -= 1 / 60;
  const showKeys = hud.keysT > 0 && In.mode !== 'touch';
  if (showKeys && hud.keysV !== In.mode + In.padName) { hud.keysV = In.mode + In.padName; hud.keys.innerHTML = ''; for (const [a, t] of [['attack', 'Punch'], ['kick', 'Kick'], ['jump', 'Jump'], ['grab', 'Grab / lift'], ['special', 'Spin']]) { const s = el('span', '', null, hud.keys); s.append(glyph(a, In.padName), ' ' + t); } }
  hud.keys.hidden = !showKeys;
  /* a mark over anyone about to strike */
  const M = hud.marks; let n = 0; if (opt.get('cues')) for (const o of G.foes) if (o.hp > 0 && o.st === 'attack' && o.t < MOVES[o.move].a) { _v.set(o.x, 1.75 * o.scale + .15, o.z).project(camera); if (_v.z > 1) continue; const m = M.children[n] || el('b', '', '!', M); m.hidden = false; m.style.transform = `translate(${(_v.x + 1) * innerWidth / 2}px,${(1 - _v.y) * innerHeight / 2}px)`; n++; }
  for (let i = n; i < M.children.length; i++) M.children[i].hidden = true;
}

/* ---------- the hoop between places ---------- */
let trans = null;
function transition(sign, light, build) { if (trans) return; show(null); touchShow(true); $('hud').hidden = true; $('story').hidden = true; trans = { build, built: false, ready: false }; LP.close({ sign, light }); }
function stepTrans(dt) {
  if (!trans) { if (LP.busy && LP.busy()) { LP.step(dt, true); LP.frame(); } return; }
  LP.step(dt, trans.ready); LP.frame();
  if (!trans.built && LP.settled()) { trans.built = true; const t = trans; Promise.resolve().then(t.build).then(allLoaded).then(() => new Promise(r => setTimeout(r, 30))).then(() => { t.ready = true; LP.held(); }).catch(fail); trans.ready = false; }
  if (trans.built && trans.ready && (LP.state === 'opening' || LP.state === 'idle')) trans = null;
}
function fail(e) { console.error(e); window.LTFAIL(String(e && e.stack || e)); }

/* ---------- a stage ---------- */
function startStage() {
  const S = STAGES[run.stage];
  G = createGame({ stage: run.stage, heroes: run.heroes, difficulty: run.difficulty, score: run.score, continues: run.continues, hp: run.hp, seed: 7 + run.stage });
  load(G.S); G.players.forEach(p => { p.press = { attack: true, kick: true, jump: true, grab: true, special: true }; });
  cam.x = 0; cam.z = -1.6; acc = 0; hitstop = 0; shake = 0; lastHitT = 0; bossSeen = false; buildHud(); actors(.016); follow(.016, true);
  Snd.music(S.place.theme); Snd.ambience(S.place.id);
}
function playStage(withStory) {
  const S = STAGES[run.stage];
  const go = () => transition(S.place.sign, PLACE_LIGHT[S.place.id], () => { startStage(); state = 'play'; $('hud').hidden = false; touchShow(); banner(S.name, S.place.name); save(); });
  if (withStory && S.si === 0) story(run.stage === 0 ? [STORY.intro, STORY.tower] : [STORY[S.place.id]], go); else go();
}

/* ---------- story panels: the toys act them out on the place itself ---------- */
let st = null;
function who(key) { return key === 'hero' ? HEROES[run.heroes[0]] : key === 'gran' ? GRAN : BOSSES[key]; }
function story(parts, then) {
  let k = 0;
  const open = () => {
    const P = parts[k];
    transition(PLACES[P.bg].sign, PLACE_LIGHT[PLACES[P.bg].id], () => {
      G = null; load(STAGES[P.bg * 3]); const cast = P.cast.map((c, i) => ({ key: c, D: who(c), a: { id: 'st' + i, x: i ? 1.5 + (i - 1) * 1.5 : -1.6, y: 0, z: -4.6 - (i > 1 ? .5 : 0), face: i ? -.7 : .7, st: 'idle', t: 0, walk: 0 } }));
      st = { P, cast, i: -1, chars: 0, then: () => { st = null; if (++k < parts.length) open(); else then(); }, t: 0 }; state = 'story'; $('story').hidden = false; $('hud').hidden = true; Snd.music(P === STORY.ending || P === STORY.finale ? 'win' : PLACES[P.bg].theme); Snd.ambience(PLACES[P.bg].id); nextLine();
    });
  };
  open();
}
function nextLine() {
  if (!st) return; if (st.i >= 0 && st.chars < st.line.length) { st.chars = st.line.length; $('s-text').textContent = st.line; return; }
  if (++st.i >= st.P.lines.length) { const f = st.then; $('story').hidden = true; st.done = true; state = 'between'; return f(); }
  const [sp, line] = st.P.lines[st.i], D = sp === 'Narrator' ? null : sp === 'hero' ? who('hero') : null, c = st.cast.find(c => c.key === sp || c.D.name === sp);
  st.speaker = c; st.line = line; st.chars = opt.get('subs') ? line.length : 0; $('s-name').textContent = sp === 'hero' ? D.name : sp; $('s-text').textContent = opt.get('subs') ? line : ''; $('s-name').className = sp === 'Narrator' ? 'nar' : ''; sfx('move');
}
function skipStory() { if (!st) return; st.i = st.P.lines.length; st.chars = 1e9; st.line = ''; nextLine(); }
function drawStory(dt) {
  if (!st || st.done) return; st.t += dt;
  if (st.chars < st.line.length) { const before = st.chars | 0; st.chars = Math.min(st.line.length, st.chars + dt * 42); if ((st.chars | 0) !== before) { $('s-text').textContent = st.line.slice(0, st.chars | 0); if ((st.chars | 0) % 3 === 0 && st.speaker) sfx('talk', 0, st.speaker.D.scale > 1.2 ? .65 : st.speaker.key === 'gran' ? 1.35 : 1.05); } }
  for (const c of st.cast) { const t = toy(c.a.id, c.D), talk = c === st.speaker && st.chars < st.line.length; c.a.t += dt; t.pose(c.a, clock, dt, c.D.scale || 1); t.o.position.y += talk ? Math.abs(Math.sin(clock * 9)) * .07 : 0; }
  const tall = camera.aspect < 1, sp = st.speaker ? st.speaker.a.x * (tall ? .4 : .18) : 0, d = tall ? 10.6 : 5.6, push = opt.get('motion') ? 0 : Math.min(st.t, 14) * .025;
  camera.position.set(sp + Math.sin(st.t * .12) * (opt.get('motion') ? 0 : .35), tall ? 2.6 : 1.9, -4.6 + d - push); camera.lookAt(sp, tall ? .35 : .62, -4.6);
  cam.x = 0; cam.z = -4; fadeAround(0, .8, -4.6); lights(0, -3);
}

/* ---------- title and the other quiet screens ---------- */
let stageSet = -1, dolls = [];
function setStage(i, keys, spread = 1.35) {
  G = null; if (stageSet !== i || !world) { load(STAGES[i]); stageSet = i; } else clearActors();
  dolls = keys.map((k, n) => ({ D: HEROES[k], a: { id: 'd' + n, x: (n - (keys.length - 1) / 2) * spread, y: 0, z: -4.4 + Math.abs(n - (keys.length - 1) / 2) * .25, face: -(n - (keys.length - 1) / 2) * .16, st: 'idle', t: 0, walk: 0 } }));
}
let pickI = 0;
function drawQuiet(dt) {
  dolls.forEach((d, n) => { const t = toy(d.a.id, d.D); d.a.cheer = state === 'select' && n === pickI ? 1 : 0; d.a.face += ((state === 'select' && n === pickI ? Math.sin(clock * 1.6) * .5 : -(n - (dolls.length - 1) / 2) * .16) - d.a.face) * .12; t.pose(d.a, clock + n, dt, d.D.scale); });
  const tall = camera.aspect < 1, m = opt.get('motion') ? 0 : 1, wide = state === 'select';
  if (tall) { camera.position.set(Math.sin(clock * .11) * .5 * m, wide ? 4 : 3.4, -4.4 + (wide ? 15.5 : 10.5)); camera.lookAt(0, wide ? -1 : 1.1, -4.4); }
  else if (wide) { const low = innerHeight < 500; camera.position.set(Math.sin(clock * .11) * .3 * m, 2.1, low ? 4.6 : 2.6); camera.lookAt(0, low ? -1.25 : .2, -4.4); }
  else { const off = document.body.classList.contains('menu') ? 2.0 : 0; camera.position.set(off + Math.sin(clock * .11) * .6 * m, 1.9, 2.2); camera.lookAt(off, document.body.classList.contains('menu') ? .8 : 1.05, -4.4); }
  cam.x = 0; cam.z = -3; fadeAround(0, .8, -4.4); lights(0, -3);
}
function atTitle() {
  state = 'title'; document.body.classList.remove('menu'); Snd.music('title'); Snd.ambience('market'); setStage(3, ['juno', 'pip', 'bruno', 'tilda']); $('hud').hidden = true; $('story').hidden = true; touchShow();
  show({ cls: 'title', sign: 'logo', title: 'Loose Threads Beta', nohint: true, items: [{ label: 'Press to start', act: mainMenu }], key: k => { if (k !== 'up' && k !== 'down') { sfx('ok'); mainMenu(); return true; } return false; } });
}
function saved() { try { const s = JSON.parse(disk.get('save') || 'null'); return s && s.v === 1 && s.stage >= 0 && s.stage < STAGES.length ? s : null; } catch (e) { return null; } }
const unlocked = () => Math.min(STAGES.length, Math.max(1, +disk.get('unlocked') || 1));
const PART2 = 21;
function save() { disk.set('save', JSON.stringify({ v: 1, stage: run.stage, heroes: run.heroes, difficulty: run.difficulty, score: run.score, hp: run.hp, continues: run.continues })); if (run.stage + 1 > unlocked()) disk.set('unlocked', run.stage + 1); }
function mainMenu() {
  state = 'menu'; G = null; document.body.classList.add('menu'); $('hud').hidden = true; touchShow(); if (stageSet !== 3) setStage(3, ['juno', 'pip', 'bruno', 'tilda']); Snd.music('title');
  const s = saved();
  const newGame = n => () => { const go = () => difficulty(n); if (s) confirm('Start again? Your Continue save will be replaced.', go, mainMenu); else go(); };
  show({ cls: 'side', title: 'Loose Threads', sub: 'Beta', back: atTitle, items: [
    s && { label: 'Continue', first: true, about: STAGES[s.stage].place.name + ', ' + STAGES[s.stage].name + '. ' + DIFF[s.difficulty].name + '.', act: () => { run = { heroes: s.heroes, difficulty: s.difficulty, stage: s.stage, score: s.score || [], hp: s.hp || [], continues: s.continues }; playStage(false); } },
    { label: 'Start game', about: 'One player, from the beginning.', act: newGame(1) },
    { label: 'Two players', about: 'Share the keyboard, or use two controllers.', act: newGame(2) },
    { label: 'Stage select', about: unlocked() + ' of ' + STAGES.length + ' stages reached.', act: stageSelect },
    { label: 'How to play', about: 'Moves and buttons.', act: () => howTo(mainMenu) },
    { label: 'Settings', about: 'Picture, help, sound and controls.', act: () => settings(mainMenu) },
    { label: 'Sound test', about: 'Hear every tune and noise.', act: soundTest },
    { label: 'Save code', about: 'Carry your progress to another device.', act: saveCode },
    { label: 'Credits', act: () => credits(mainMenu) }
  ].filter(Boolean) });
}
function difficulty(n) {
  show({ cls: 'side', title: 'How tough?', back: mainMenu, items: Object.entries(DIFF).map(([k, d]) => ({ label: d.name, first: k === 'normal', about: { easy: 'Softer knocks, five continues. Good for a first go or small paws.', normal: 'The way it was meant.', hard: 'More of them swing at once, and it hurts.' }[k], act: () => select(n, k, []) })) });
}
function select(n, diff, picked) {
  state = 'select'; const keys = Object.keys(HEROES); if (stageSet !== 0 || dolls.length !== 4) setStage(0, keys, 1.5); document.body.classList.remove('menu');
  show({ cls: 'select', title: n > 1 ? 'Player ' + (picked.length + 1) + ', pick your toy' : 'Pick your toy', across: true, back: () => picked.length ? select(n, diff, []) : (stageSet = -1, difficulty(n)),
    focused: i => { pickI = i; const H = HEROES[keys[i]]; const s = $('stats'); if (!s) return; s.innerHTML = ''; el('b', '', H.name, s); el('p', '', H.job, s); ['Power', 'Speed', 'Reach and tools'].forEach((t, k) => { const r = el('div', 'stat', null, s); el('span', '', t, r); const d = el('span', 'pips', null, r); for (let j = 0; j < 5; j++) el('i', j < H.stats[k] ? 'on' : '', null, d); }); },
    body: b => { b.id = 'stats'; },
    items: keys.map((k, i) => ({ label: HEROES[k].name.split(' ')[0], first: i === 0, off: picked.includes(k), act: () => { picked.push(k); if (picked.length < n) return select(n, diff, picked); run = { heroes: picked, difficulty: diff, stage: 0, score: [], hp: [], continues: undefined }; playStage(true); } })) });
}
function stageSelect() {
  const u = unlocked(), items = [];
  PLACES.forEach((p, i) => items.push({ label: p.name, val: () => (sel[i] + 1) + '. ' + p.stages[sel[i]].name, step: d => { const max = Math.min(3, u - i * 3); if (max > 0) sel[i] = (sel[i] + d + max) % max; }, off: u <= i * 3, about: u <= i * 3 ? 'Not reached yet.' : 'Left and right picks the stage, then choose.', act: () => { const s = saved(), stage = i * 3 + sel[i]; run = { heroes: s ? s.heroes : ['pip'], difficulty: s ? s.difficulty : 'normal', stage, score: [], hp: [], continues: undefined }; playStage(false); } }));
  show({ cls: 'side wide', title: 'Stage select', back: mainMenu, items });
}
const sel = PLACES.map(() => 0);
const MOVELIST = [['attack', 'Punch. Press three times for a combo. Also picks up and uses tools.'], ['kick', 'Kick. In the air it becomes a flying kick.'], ['jump', 'Jump.'], ['grab', 'Grab a foe, then Punch to bump or Kick to throw. Or lift a chair, crate, barrel and more: Punch to swing or throw it. Also drops what you hold.'], ['special', 'Spin attack. Clears a space, costs a little health.'], ['pause', 'Pause.']];
function howTo(back) {
  show({ cls: 'mid wide', title: 'How to play', back, items: [{ label: 'Done', act: back }], body: b => {
    el('p', '', 'Walk ' + (In.mode === 'keys' ? 'with W A S D or the arrow keys' : In.mode === 'pad' ? 'with the left stick' : 'with the round pad') + '. Clear each stretch, then walk on up the screen. Smash anything on the street for snacks, buttons and tools. Red fizz kegs burst and take neighbours with them. When the road flashes, jump or move.', b);
    for (const [a, t] of MOVELIST) { const r = el('div', 'move', null, b); r.append(glyph(a, In.padName)); el('span', '', t, r); }
    if (In.mode === 'keys') el('p', 'small', 'Player two: arrows to walk, number pad 1 punch, 2 kick, 0 jump, 3 grab, 5 spin.', b);
  } });
}
/* ---------- settings ---------- */
const TABS = ['Graphics', 'Sound', 'Controls', 'Access'];
function settings(back, tab = 0) {
  const name = TABS[tab];
  const items = SET.filter(s => s.tab === name).map(s => ({ label: s.name, about: s.about, val: () => opt.name(s.id), step: d => { opt.cycle(s.id, d); if (s.id === 'tex') toast('Texture detail changes after a reload.'); if (s.tab === 'Sound') sfx('ok'); if (s.id === 'glyph') reshow(); } }));
  if (name === 'Controls') items.push({ label: 'Change the buttons', act: () => remap(() => settings(back, tab), 0) }, { label: 'Test a controller', act: () => padTest(() => settings(back, tab)) });
  items.push({ label: 'Reset this page', act: () => confirm('Put every ' + name.toLowerCase() + ' setting back to how it came?', () => { opt.reset(name); settings(back, tab); }, () => settings(back, tab)) });
  show({ cls: 'mid wide tall', title: 'Settings', tabs: TABS, tab, pick: i => settings(back, i), back, items, key: k => { if (k === 'tabl' || k === 'tabr') { settings(back, (tab + (k === 'tabl' ? 3 : 1)) % 4); return true; } return false; }, sub: In.mode === 'touch' ? 'Tap a page above.' : In.mode === 'pad' ? 'Choose a page above, or with LB and RB.' : 'Choose a page above, or with Q and E.' });
}
addEventListener('keydown', e => { if (current() && current().tabs && (e.code === 'KeyQ' || e.code === 'KeyE')) menuKey(e.code === 'KeyQ' ? 'tabl' : 'tabr'); });
function remap(back, player) {
  const B = () => In.bindings(), pad = In.mode === 'pad';
  const items = In.ACTIONS.map(a => ({ label: In.LABEL[a], val: () => { if (!pad) return keyName(B().keys[player][a]); const g = glyph(a, In.padName, 0, 'pad'); return g.textContent || g.querySelector('svg').getAttribute('aria-label'); }, step: () => wait(a), act: () => wait(a) }));
  const wait = a => { toast(pad ? 'Press the button for ' + In.LABEL[a] : 'Press the key for ' + In.LABEL[a], 4000); setTimeout(() => In.captureNext((kind, code) => { if (kind === 'keys' && code === 'Escape' && a !== 'pause') return toast('Kept as it was.'); In.rebind(kind, player, a, code); toast('Changed.'); setTimeout(reshow, 30); }), 60); };
  if (!pad) items.push({ label: player ? 'Show player one' : 'Show player two', act: () => remap(back, 1 - player) });
  items.push({ label: 'Put them all back', act: () => { In.resetBinds(); remap(back, player); } });
  show({ cls: 'mid wide tall', title: pad ? 'Controller buttons' : 'Player ' + (player + 1) + ' keys', back, items });
}
let testing = null;
function padTest(back) {
  show({ cls: 'mid wide', title: 'Controller test', back: () => { testing = null; back(); }, items: [{ label: 'Done (hold Back)', act: () => { testing = null; back(); } }], key: () => true, body: b => { testing = { b, hold: 0, back }; el('p', '', 'Press buttons and move the sticks.', b); el('pre', '', 'No controller seen yet. Press any button.', b); } });
}
function padTestStep(dt) {
  if (!testing) return; const p = In.pads()[0], out = testing.b.querySelector('pre'); if (!p) return;
  const on = p.buttons.map((b, i) => b.pressed ? i : -1).filter(i => i >= 0);
  out.textContent = p.id.slice(0, 40) + '\nLeft stick   ' + (p.axes[0] || 0).toFixed(2) + '  ' + (p.axes[1] || 0).toFixed(2) + '\nRight stick  ' + (p.axes[2] || 0).toFixed(2) + '  ' + (p.axes[3] || 0).toFixed(2) + '\nButtons down: ' + (on.join(', ') || 'none');
  testing.hold = on.includes(1) ? testing.hold + dt : 0; if (testing.hold > 1) { const f = testing.back; testing = null; f(); }
}
addEventListener('keydown', e => { if (testing && e.code === 'Escape') { const f = testing.back; testing = null; f(); } });
function soundTest() {
  let s = 0, m = 0; const S = Object.keys(Snd.SONGS), F = Snd.NAMES;
  show({ cls: 'side wide', title: 'Sound test', back: () => { Snd.music('title'); mainMenu(); }, items: [
    { label: 'Tune', val: () => Snd.SONGS[S[s]].name, step: d => { s = (s + d + S.length) % S.length; Snd.music(S[s]); }, act: () => Snd.music(S[s]), about: S.length + ' tunes.' },
    { label: 'Noise', val: () => F[m], step: d => { m = (m + d + F.length) % F.length; sfx(F[m]); }, act: () => sfx(F[m]), about: F.length + ' noises.' },
    { label: 'Done', act: () => { Snd.music('title'); mainMenu(); } }] });
}
const sum = t => [...t].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7);
function saveCode() {
  const data = JSON.stringify({ s: saved(), u: unlocked() }), code = btoa(data) + '.' + sum(data);
  let area;
  show({ cls: 'mid wide', title: 'Save code', back: mainMenu, sub: 'Copy this code, or paste one over it and choose Use this code.', body: b => { area = el('textarea', 'code', null, b); area.value = code; area.spellcheck = false; },
    items: [
      { label: 'Copy', act: () => { area.select(); (navigator.clipboard ? navigator.clipboard.writeText(area.value) : Promise.reject()).then(() => toast('Copied.'), () => toast('Select the text and copy it.')); } },
      { label: 'Use this code', act: () => { try { const [a, k] = area.value.trim().split('.'), t = atob(a); if (sum(t) !== +k) throw 0; const o = JSON.parse(t); if (o.s) disk.set('save', JSON.stringify(o.s)); disk.set('unlocked', Math.min(STAGES.length, o.u | 0 || 1)); toast('Progress loaded.'); mainMenu(); } catch (e) { sfx('no'); toast('That code did not work. Check it was copied whole.'); } } },
      { label: 'Done', act: mainMenu }] });
}
function credits(back) {
  Snd.music('credits'); state = 'credits';
  show({ cls: 'mid wide', sign: 'credits', title: 'Credits', back: () => { state = 'menu'; Snd.music('title'); back(); }, items: [{ label: 'Done', act: () => { state = 'menu'; Snd.music('title'); back(); } }], body: b => {
    for (const [a, t] of [['Produced by', PRODUCER.replace(/^Produced by /, '')], ['Game, toys, places and tunes', 'Made new for this game, in code, with Claude'], ['Stitched signs', 'Sewn by a script, one letter at a time'], ['Engine', 'three.js (MIT licence)'], ['Lettering', 'Gluten and Nunito (Open Font Licence)']]) { el('h3', '', a, b); el('p', '', t, b); }
  } });
}
/* ---------- pause, results, the end ---------- */
function pause() {
  if (state !== 'play') return; state = 'paused'; Snd.setPaused(true); touchShow();
  const resume = () => { show(null); state = 'play'; Snd.setPaused(false); G.players.forEach(p => { p.press = { attack: true, kick: true, jump: true, grab: true, special: true }; }); touchShow(); };
  const again = () => pauseMenu();
  const pauseMenu = () => show({ cls: 'mid', title: 'Paused', sub: G.S.place.name + ' ' + (G.S.si + 1) + ': ' + G.S.name, back: resume, items: [
    { label: 'Carry on', act: resume, first: true },
    { label: 'How to play', act: () => howTo(again) },
    { label: 'Settings', act: () => settings(again) },
    { label: 'Restart this stage', act: () => confirm('Start this stage again?', () => { Snd.setPaused(false); playStage(false); }, again) },
    { label: 'Leave for the title', act: () => confirm('Leave the fight? You can Continue from the start of this stage.', () => { Snd.setPaused(false); leave(); }, again) }] });
  pauseMenu();
}
function leave() { show(null); transition('stitch', 'day', () => { stageSet = -1; atTitle(); }); }
function results() {
  state = 'results'; touchShow(); $('hud').hidden = true;
  run.score = G.players.map(p => p.score); run.hp = G.players.map(p => Math.min(p.max, p.hp + p.max * .35)); run.continues = G.continues;
  const S = G.S, lastStage = run.stage >= STAGES.length - 1, broken = G.broken, bonus = broken * 100, players = G.players;
  const best = Math.max(...run.score); if (best > +(disk.get('best') || 0)) disk.set('best', best);
  run.stage = Math.min(STAGES.length - 1, run.stage + 1); if (!lastStage) save(); else disk.del('save');
  show({ cls: 'mid', sign: 'clear', title: 'Stage clear', back: null, items: [{ label: lastStage ? 'See the ending' : 'Onward', first: true, act: () => { if (lastStage) story([STORY.finale], () => transition('logo', 'eve', () => { stageSet = -1; atTitle(); credits(atTitle); })); else if (run.stage === PART2) story([STORY.ending], () => playStage(true)); else playStage(true); } }, ...(lastStage ? [] : [{ label: 'Leave for the title', act: leave }])], body: b => {
    el('p', '', S.place.name + ': ' + S.name, b);
    const row = (a, v) => { const r = el('div', 'tally', null, b); el('span', '', a, r); el('b', '', v, r); };
    row('Destruction bonus', broken + ' x 250 = ' + bonus); players.forEach(p => row(p.H.name, p.score)); row('Continues left', G.continues);
  } });
}
function gameOver() {
  state = 'over'; touchShow(); $('hud').hidden = true;
  const left = G.continues;
  show({ cls: 'mid', sign: 'over', title: 'Out of stuffing', items: [
    left > 0 && { label: 'Get up again', first: true, about: left + (left === 1 ? ' continue' : ' continues') + ' left.', act: () => { carryOn(G); show(null); state = 'play'; $('hud').hidden = false; Snd.music(G.foes.some(f => f.boss) ? 'boss' : G.S.place.theme); G.players.forEach(p => { p.press = { attack: true, kick: true, jump: true, grab: true, special: true }; }); touchShow(); } },
    { label: 'Try the stage again', about: left > 0 ? '' : 'With a full set of continues.', act: () => { run.hp = []; run.continues = undefined; playStage(false); } },
    { label: 'Leave for the title', act: leave }].filter(Boolean) });
}

/* ---------- fingers ---------- */
function touchShow(hide) { document.body.classList.toggle('touching', In.mode === 'touch'); document.body.classList.toggle('playing', state === 'play'); const t = $('touch'); if (t) t.hidden = hide === true || !(In.mode === 'touch' && state === 'play'); const s = $('s-skip'); if (s) s.textContent = In.mode === 'touch' ? 'Skip' : In.mode === 'pad' ? 'Skip: B' : 'Skip: Esc'; }
function initTouch() {
  const T = In.touch, stick = $('stick'), nub = $('nub'); let id = null;
  const at = e => { const r = stick.getBoundingClientRect(); let x = (e.clientX - r.left - r.width / 2) / (r.width * .36), y = (e.clientY - r.top - r.height / 2) / (r.height * .36); const d = Math.hypot(x, y); if (d > 1) { x /= d; y /= d; } T.x = Math.abs(x) < .18 ? 0 : x; T.y = Math.abs(y) < .18 ? 0 : y; nub.style.transform = `translate(${x * r.width * .28}px,${y * r.height * .28}px)`; };
  const up = () => { id = null; T.x = T.y = 0; nub.style.transform = ''; };
  stick.addEventListener('pointerdown', e => { id = e.pointerId; stick.setPointerCapture(id); at(e); e.preventDefault(); }); stick.addEventListener('pointermove', e => { if (e.pointerId === id) at(e); }); stick.addEventListener('pointerup', up); stick.addEventListener('pointercancel', up);
  document.querySelectorAll('[data-b]').forEach(b => { const k = b.dataset.b; const on = e => { T[k] = 1; b.classList.add('down'); e.preventDefault(); }, off = () => { T[k] = 0; b.classList.remove('down'); }; b.addEventListener('pointerdown', on); b.addEventListener('pointerup', off); b.addEventListener('pointercancel', off); b.addEventListener('pointerleave', off); });
  addEventListener('blur', () => { up(); for (const k of ['attack', 'kick', 'jump', 'grab', 'special', 'pause']) T[k] = 0; });
  document.addEventListener('contextmenu', e => { if (e.target.tagName !== 'TEXTAREA') e.preventDefault(); });
}

/* ---------- the loop ---------- */
function frame(t) {
  requestAnimationFrame(frame);
  const limit = [30, 60, 0][opt.get('fps')]; if (limit && t - last < 1000 / limit - 3) return;
  let dt = Math.min(.1, (t - last) / 1000); if (!(dt > 0)) return; last = t;
  if (window.LTTEST && window.LTTEST.freeze) return;
  tick(dt); draw();
}
function tick(dt) {
  if (state !== 'paused') clock += dt; U.uT.value = clock; In.pollPads(now()); padTestStep(dt); stepTrans(dt);
  if (G && (state === 'play' || state === 'won' || state === 'overwait')) simulate(dt);
  if (G && ['play', 'won', 'overwait', 'paused', 'results', 'over'].includes(state)) {
    const still = state === 'paused'; actors(still ? 0 : dt); follow(still ? 0 : dt); lights(cam.x, cam.z);
    const p = G.players[0]; fadeAround(p.x, p.y + .8, p.z); if (!still) { drawFx(dt); drawComic(dt, camera, G); } if (!$('hud').hidden) drawHud();
  } else if (state === 'story') { drawStory(dt); drawFx(dt); }
  else if (world && (state === 'title' || state === 'menu' || state === 'select' || state === 'credits')) { drawQuiet(dt); drawFx(dt); }
  if (flash > 0) flash -= dt; post.g.flash.value = opt.get('flash') ? 0 : Math.max(0, flash);
  /* frames: count them, and give up a little resolution when they run slow */
  frameN++; fpsT += dt; if (fpsT >= 1) { fps = frameN / fpsT; if (opt.get('showfps')) $('fps').textContent = fps.toFixed(0) + ' fps  ' + post.w + 'x' + post.h;
    if (opt.get('autores') && !document.hidden && !(window.LTTEST && window.LTTEST.still)) { const want = opt.get('fps') === 0 ? 30 : 55; if (fps < want * .8) slowT++; else if (fps > want * .98) slowT--; else slowT = 0; if (slowT >= 3 && scaleDrop > .55) { scaleDrop -= .12; size(); slowT = 0; } else if (slowT <= -6 && scaleDrop < 1) { scaleDrop = Math.min(1, scaleDrop + .12); size(); slowT = 0; } }
    frameN = 0; fpsT = 0; }
}
function draw() { if (world && LP.state !== 'shut') { post.glowK = 0; post.g.focus.value = camera.position.distanceTo(_p.set(cam.x, .8, cam.z - (state === 'play' ? 0 : 1.4))) + 1; post.g.range.value = 7; post.render(scene, camera); } }

/* ---------- start ---------- */
function start() {
  onProgress.fn = (d, n) => { if (LP.state === 'boot') LP.progress(.25 + .7 * d / Math.max(1, n)); };
  LP.progress(.15); LP.say('Threading the needle');
  setup(); initComic(); In.menuSink((k, rep) => {
    if (trans) return; if (state === 'story') { if (k === 'ok' && !rep) nextLine(); else if (k === 'back') skipStory(); return; }
    if (state === 'play') return; if (k === 'start') k = state === 'paused' && current() && current().title === 'Paused' ? 'back' : 'any'; menuKey(k, rep);
  });
  In.onMode(() => { touchShow(); if (current() && !current().key) reshow(); });
  $('story').onclick = e => { if (trans) return; if (e.target.id === 's-skip') skipStory(); else nextLine(); };
  initTouch();
  const wake = () => { if (Snd.wake()) { Snd.mix(); } };
  for (const ev of ['pointerdown', 'keydown', 'touchend']) addEventListener(ev, wake, { passive: true }); wake();
  document.addEventListener('visibilitychange', () => { Snd.setHidden(document.hidden); if (document.hidden && state === 'play') pause(); });
  addEventListener('gamepaddisconnected', () => { if (state === 'play' && In.mode === 'pad') { pause(); toast('Controller disconnected. Plug it in, or carry on with the keys.', 6000); } });
  Snd.music('title');
  atTitle(); show(null); state = 'title';
  allLoaded().then(() => new Promise(r => setTimeout(r, 60))).then(() => {
    drawQuiet(.016); post.render(scene, camera); LP.progress(1); document.body.classList.add('ready'); BOOT.ok();
    LP.splash(); LP.leave(); LP.held(); trans = { built: true, ready: true, build: () => { } }; atTitle(); requestAnimationFrame(frame);
  }).catch(fail);
}
/* for the test script: drive frames by hand */
window.LTTEST = { freeze: false, still: false, get state() { return state; }, get G() { return G; }, get run() { return run; },
  step(n = 1, dt = 1 / 60) { for (let i = 0; i < n; i++) tick(dt); draw(); }, tick(n = 1, dt = 1 / 60) { for (let i = 0; i < n; i++) tick(dt); }, draw,
  go(stage, heroes = ['pip'], diff = 'normal') { run = { heroes, difficulty: diff, stage, score: [], hp: [], continues: undefined }; show(null); trans = null; LP.state = 'idle'; document.getElementById('lp').style.visibility = 'hidden'; const w = document.getElementById('wrap'); w.style.cssText = ''; startStage(); state = 'play'; $('hud').hidden = false; $('story').hidden = true; touchShow(); return allLoaded(); },
  story(part) { trans = null; story([STORY[part]], mainMenu); }, menu: mainMenu, results, gameOver, pause, settings: () => settings(mainMenu), select: () => select(1, 'normal', []) };
try { start(); } catch (e) { fail(e); }
