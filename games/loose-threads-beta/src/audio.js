/* Loose Threads Beta: every tune and sound is made here, in code. A toy band (pluck, whistle, tuba, brushes)
   or a music box. Produced by Jack Orville Rose Jr. */
import { opt } from './settings.js';
let C = null, out, bass, treble, comp, pan, merge, buses = {}, noise = null, song = null, nextT = 0, stepN = 0, heat = 0, amb = null, paused = false, hidden = false;
const hz = n => 440 * Math.pow(2, (n - 69) / 12);
export function wake(ctx) {
  if (!C) {
    const A = window.AudioContext || window.webkitAudioContext; if (!A) return false; C = ctx || window.LTAUDIO || new A();
    out = C.createGain(); bass = C.createBiquadFilter(); bass.type = 'lowshelf'; bass.frequency.value = 220; treble = C.createBiquadFilter(); treble.type = 'highshelf'; treble.frequency.value = 3200;
    comp = C.createDynamicsCompressor(); pan = C.createStereoPanner ? C.createStereoPanner() : C.createGain(); merge = C.createGain();
    const lift = C.createGain(), lim = C.createDynamicsCompressor(); lift.gain.value = 4.4; lim.threshold.value = -5; lim.knee.value = 3; lim.ratio.value = 20; lim.attack.value = .002; lim.release.value = .15;
    out.connect(bass); bass.connect(treble); treble.connect(comp); comp.connect(pan); pan.connect(merge); merge.connect(lift); lift.connect(lim); lim.connect(C.destination);
    for (const k of ['music', 'sfx', 'amb', 'voice', 'menu', 'steps', 'warn']) { buses[k] = C.createGain(); buses[k].connect(out); }
    noise = C.createBuffer(1, C.sampleRate * 2, C.sampleRate); const d = noise.getChannelData(0); let s = 1; for (let i = 0; i < d.length; i++) { s = (s * 48271) % 2147483647; d[i] = s / 1073741824 - 1; }
    mix(); setInterval(pump, 60);
  }
  if (C.state === 'suspended' && !hidden) C.resume().catch(() => { });
  return true;
}
export function mix() {
  if (!C) return; const t = C.currentTime, set = (p, v) => p.setTargetAtTime(v, t, .02);
  set(out.gain, opt.get('mute') || hidden && opt.get('bgmute') ? 0 : opt.vol('master') * .9);
  for (const k in buses) set(buses[k].gain, opt.vol(k) * (k === 'music' ? (paused && !opt.get('pausemus') ? 0 : paused ? .45 : .8) : 1) * (paused && (k === 'sfx' || k === 'amb' || k === 'warn') ? 0 : 1));
  set(bass.gain, (opt.get('bass') - 3) * 3); set(treble.gain, (opt.get('treble') - 3) * 3);
  comp.threshold.value = opt.get('night') ? -30 : -8; comp.ratio.value = opt.get('night') ? 8 : 3; comp.knee.value = 12; comp.attack.value = .004; comp.release.value = .2;
  merge.channelCount = opt.get('mono') ? 1 : 2; merge.channelCountMode = opt.get('mono') ? 'explicit' : 'max';
  if (pan.pan) set(pan.pan, (opt.get('bal') - 3) / 3 * .9);
}
export const setPaused = p => { paused = p; mix(); };
export const setHidden = h => { hidden = h; mix(); if (C) { if (h && opt.get('bgmute')) C.suspend().catch(() => { }); else C.resume().catch(() => { }); } };

/* one note: a tone with a shaped edge */
function tone(bus, f, t, dur, { type = 'triangle', g = .2, slide = 0, a = .006, x = 0 } = {}) {
  const o = C.createOscillator(), v = C.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (slide) o.frequency.exponentialRampToValueAtTime(Math.max(20, f * slide), t + dur);
  v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(g, t + a); v.gain.exponentialRampToValueAtTime(.001, t + dur); o.connect(v); place(v, buses[bus], x); o.start(t); o.stop(t + dur + .02);
}
function hiss(bus, t, dur, f, q, g, { slide = 0, x = 0, type = 'bandpass' } = {}) {
  const s = C.createBufferSource(), fl = C.createBiquadFilter(), v = C.createGain(); s.buffer = noise; s.loop = true; fl.type = type; fl.frequency.setValueAtTime(f, t); if (slide) fl.frequency.exponentialRampToValueAtTime(f * slide, t + dur); fl.Q.value = q;
  v.gain.setValueAtTime(g, t); v.gain.exponentialRampToValueAtTime(.001, t + dur); s.connect(fl); fl.connect(v); place(v, buses[bus], x); s.start(t, Math.random()); s.stop(t + dur + .02);
}
function place(node, dest, x) { if (x && C.createStereoPanner && !opt.get('mono')) { const p = C.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, x * [.35, .7, 1][opt.get('width')])); node.connect(p); p.connect(dest); } else node.connect(dest); }

/* ---------- effects: x is -1 left .. 1 right ---------- */
const FX = {
  swing: (t, x, v) => hiss('sfx', t, .13, 700 * v, 1.2, .25, { slide: 3, x }),
  hit: (t, x, v) => { tone('sfx', 150 * v, t, .12, { type: 'sine', g: .6, slide: .4, x }); hiss('sfx', t, .07, 1400 * v, .7, .35, { x }); },
  heavy: (t, x, v) => { tone('sfx', 105 * v, t, .24, { type: 'sine', g: .8, slide: .35, x }); hiss('sfx', t, .16, 800 * v, .5, .5, { x }); },
  block: (t, x) => { tone('sfx', 900, t, .08, { type: 'square', g: .12, x }); tone('sfx', 1350, t, .06, { type: 'square', g: .08, x }); },
  jump: (t, x, v) => tone('sfx', 300 * v, t, .16, { g: .2, slide: 2, x }),
  land: (t, x) => hiss('steps', t, .1, 300, .8, .3, { x, type: 'lowpass' }),
  grab: (t, x) => hiss('sfx', t, .1, 500, 2, .3, { x }),
  throw: (t, x) => hiss('sfx', t, .28, 400, 1, .3, { slide: 4, x }),
  special: (t, x) => { for (let i = 0; i < 4; i++) hiss('sfx', t + i * .09, .14, 500 + i * 250, 2, .3, { slide: 2.5, x }); },
  shot: (t, x, v) => tone('sfx', 720 * v, t, .1, { type: 'square', g: .15, slide: .5, x }),
  wood: (t, x, v) => { hiss('sfx', t, .28, 1500 * v, .6, .5, { slide: .3, x }); for (let i = 0; i < 4; i++) tone('sfx', (150 + i * 70) * v, t + i * .025, .07, { g: .28, x }); },
  metal: (t, x, v) => { hiss('sfx', t, .12, 3200, .5, .35, { x }); for (let i = 0; i < 4; i++) tone('sfx', (430 + i * 263) * v, t + i * .008, .34 - i * .05, { g: .13, x }); },
  clay: (t, x, v) => { hiss('sfx', t, .16, 2600 * v, .7, .5, { slide: .5, x }); for (let i = 0; i < 5; i++) tone('sfx', (900 + i * 190) * v, t + i * .03, .05, { g: .15, x }); },
  boom: (t, x, v) => { hiss('sfx', t, .7, 700, .4, .8, { slide: .15, x }); tone('sfx', 90 * v, t, .5, { g: .6, slide: .35, x }); },
  hazwarn: (t, x) => { for (let i = 0; i < 4; i++) tone('sfx', i % 2 ? 660 : 880, t + i * .17, .12, { g: .22, x }); },
  haz: (t, x) => { hiss('sfx', t, 1.1, 420, .8, .5, { slide: 2.2, x }); },
  break: (t, x, v) => { hiss('sfx', t, .3, 1800 * v, .6, .45, { slide: .3, x }); for (let i = 0; i < 3; i++) tone('sfx', (200 + i * 90) * v, t + i * .03, .09, { g: .25, x }); },
  thud: (t, x, v) => tone('sfx', 190 * v, t, .08, { g: .35, slide: .6, x }),
  take: (t, x) => { tone('sfx', hz(76), t, .09, { g: .25, x }); tone('sfx', hz(83), t + .07, .14, { g: .25, x }); },
  heal: (t, x) => [72, 76, 79, 84].forEach((n, i) => tone('sfx', hz(n), t + i * .06, .18, { type: 'sine', g: .22, x })),
  bonus: (t, x) => [84, 88, 91].forEach((n, i) => tone('sfx', hz(n), t + i * .05, .12, { type: 'square', g: .1, x })),
  defeat: (t, x, v) => tone('sfx', 520 * v, t, .35, { g: .25, slide: .25, x }),
  ko: (t) => [64, 60, 55, 48].forEach((n, i) => tone('sfx', hz(n), t + i * .14, .3, { g: .3 })),
  spawn: (t, x) => tone('sfx', 260, t, .2, { g: .15, slide: 1.9, x }),
  windup: (t, x) => { tone('warn', 620, t, .09, { type: 'square', g: .09, x }); tone('warn', 930, t + .08, .11, { type: 'square', g: .09, x }); },
  slam: (t, x) => { tone('sfx', 70, t, .5, { type: 'sine', g: .9, slide: .5, x }); hiss('sfx', t, .4, 250, .5, .7, { x, type: 'lowpass' }); },
  boss: (t) => [43, 46, 49, 52].forEach((n, i) => { tone('warn', hz(n), t + i * .18, .34, { type: 'sawtooth', g: .2 }); hiss('warn', t + i * .18, .1, 2000, 1, .12); }),
  summon: (t, x) => tone('warn', 300, t, .6, { type: 'sawtooth', g: .16, slide: 2.4, x }),
  go: (t) => [79, 84].forEach((n, i) => tone('menu', hz(n), t + i * .12, .2, { type: 'square', g: .14 })),
  clear: (t) => [72, 76, 79, 84, 79, 84].forEach((n, i) => tone('music', hz(n), t + i * .13, i === 5 ? .8 : .16, { g: .35 })),
  over: (t) => [67, 63, 60, 55].forEach((n, i) => tone('music', hz(n), t + i * .3, .6, { g: .35 })),
  step: (t, x, v, floor) => hiss('steps', t, .05, floor === 'metal' ? 2400 : floor === 'soft' ? 350 : floor === 'wood' ? 700 : 1200, floor === 'metal' ? 5 : 1, floor === 'soft' ? .28 : .16, { x }),
  beat: (t) => { tone('warn', 62, t, .14, { type: 'sine', g: .6, slide: .7 }); tone('warn', 58, t + .2, .14, { type: 'sine', g: .45, slide: .7 }); },
  move: (t) => tone('menu', 520, t, .05, { g: .2 }),
  ok: (t) => { tone('menu', 660, t, .07, { g: .25 }); tone('menu', 990, t + .05, .1, { g: .25 }); },
  back: (t) => tone('menu', 420, t, .1, { g: .22, slide: .6 }),
  no: (t) => tone('menu', 150, t, .16, { type: 'square', g: .12 }),
  talk: (t, x, v) => tone('voice', 300 * v * (1 + Math.random() * .25), t, .06, { type: 'square', g: .07, x })
};
export const NAMES = Object.keys(FX);
export function sfx(name, x = 0, v, floor) { if (!C || C.state !== 'running' || !FX[name]) return false; FX[name](C.currentTime, x, v || .92 + Math.random() * .16, floor); return true; }

/* ---------- songs: a key, a pace, four chords per part, and a tune grown from a seed ---------- */
export const SONGS = {
  title:  { name: 'Loose Threads', bpm: 108, root: 60, minor: 0, prog: [[0, 5, 3, 4], [5, 3, 0, 4]], seed: 11, swing: .12 },
  tower:  { name: 'Lift Music With Intent', bpm: 112, root: 57, minor: 1, prog: [[0, 5, 2, 6], [3, 0, 4, 0]], seed: 23, swing: .2 },
  market: { name: 'Button Market', bpm: 124, root: 62, minor: 0, prog: [[0, 3, 4, 0], [5, 1, 4, 0]], seed: 31, swing: .25 },
  park:   { name: 'Lanterns After Dark', bpm: 96, root: 55, minor: 1, prog: [[0, 3, 0, 4], [5, 2, 3, 4]], seed: 47, swing: .08 },
  under:  { name: 'Mind the Seam', bpm: 132, root: 52, minor: 1, prog: [[0, 0, 5, 6], [3, 3, 0, 4]], seed: 53, swing: 0 },
  docks:  { name: 'Ribbon Quay', bpm: 104, root: 58, minor: 0, prog: [[0, 4, 5, 3], [0, 3, 4, 4]], seed: 67, swing: .3 },
  rig:    { name: 'High Water', bpm: 128, root: 54, minor: 1, prog: [[0, 6, 5, 4], [0, 2, 6, 4]], seed: 71, swing: 0 },
  works:  { name: 'The Unpicking', bpm: 118, root: 50, minor: 1, prog: [[0, 1, 0, 6], [5, 4, 1, 4]], seed: 83, swing: .05 },
  bakery: { name: 'Proving Time', bpm: 116, root: 60, minor: 0, prog: [[0, 3, 1, 4], [5, 3, 4, 0]], seed: 131, swing: .28 },
  roofs:  { name: 'Over the Chimneys', bpm: 126, root: 57, minor: 1, prog: [[0, 6, 3, 4], [5, 6, 0, 4]], seed: 137, swing: .15 },
  frost:  { name: 'Delayed by Snow', bpm: 100, root: 64, minor: 0, prog: [[0, 2, 3, 4], [3, 0, 1, 4]], seed: 139, swing: .05 },
  fair:   { name: 'Roll Up', bpm: 138, root: 55, minor: 0, prog: [[0, 4, 0, 4], [3, 0, 4, 0]], seed: 149, swing: .22 },
  library:{ name: 'Quiet, Please', bpm: 92, root: 53, minor: 1, prog: [[0, 3, 6, 2], [5, 1, 4, 0]], seed: 151, swing: .3 },
  garden: { name: 'Keep Off the Grass', bpm: 108, root: 65, minor: 0, prog: [[0, 5, 1, 4], [0, 2, 3, 4]], seed: 157, swing: .18 },
  palace: { name: 'The Countess Receives', bpm: 122, root: 51, minor: 1, prog: [[0, 5, 1, 4], [3, 6, 4, 0]], seed: 163, swing: 0 },
  boss:   { name: 'Big Trouble, Small Stitches', bpm: 144, root: 52, minor: 1, prog: [[0, 5, 6, 4], [0, 1, 5, 4]], seed: 97, swing: 0 },
  win:    { name: 'Back Together', bpm: 92, root: 60, minor: 0, prog: [[0, 3, 4, 0], [5, 3, 4, 0]], seed: 101, swing: .1 },
  credits:{ name: 'Odd Socks', bpm: 100, root: 65, minor: 0, prog: [[0, 2, 3, 4], [5, 1, 4, 0]], seed: 113, swing: .18 },
  lose:   { name: 'Dropped a Stitch', bpm: 70, root: 57, minor: 1, prog: [[0, 3, 4, 0], [0, 3, 4, 0]], seed: 127, swing: 0 }
};
const MAJ = [0, 2, 4, 5, 7, 9, 11], MIN = [0, 2, 3, 5, 7, 8, 10];
function compose(S) {
  let s = S.seed; const r = () => (s = (s * 48271) % 2147483647) / 2147483647; const riff = () => { const a = []; let d = 4; for (let i = 0; i < 16; i++) { d = Math.max(0, Math.min(11, d + Math.floor(r() * 5) - 2)); a.push(i % 4 === 0 || r() < .42 ? d : -1); } return a; };
  const A = riff(), B = riff(), C2 = riff(), D = riff();
  /* 48 bars: A A' B A C B', so it takes well over a minute and a half to come round */
  return { bars: [[0, A], [0, B], [1, C2], [0, A], [1, D], [0, B]].flatMap(([p, line], part) => Array.from({ length: 8 }, (_, i) => ({ chord: S.prog[p][i % 4], line: i % 4 === 3 ? line.map((n, k) => k > 11 ? -1 : n) : line, part, i }))) };
}
export function music(name) { if (song && song.name === name) return; song = name ? { name, S: SONGS[name], c: compose(SONGS[name]) } : null; stepN = 0; if (C) nextT = C.currentTime + .08; }
export const playing = () => song && song.name;
export const intensity = v => { heat = v; };
export function ambience(place) {
  if (amb) { try { amb.s.stop(); } catch (e) { /* stopped */ } clearInterval(amb.i); amb = null; }
  if (!C || !place) return; const K = { tower: [180, .05, 1200], market: [500, .09, 2100], park: [300, .06, 3900], under: [110, .14, 800], docks: [380, .12, 1500], rig: [260, .17, 600], works: [150, .11, 2600], bakery: [210, .08, 1000], roofs: [330, .12, 1400], frost: [240, .15, 900], fair: [520, .1, 2300], library: [160, .035, 700], garden: [420, .06, 4200], palace: [130, .09, 1700] }[place];
  const s = C.createBufferSource(), f = C.createBiquadFilter(), g = C.createGain(); s.buffer = noise; s.loop = true; f.type = 'lowpass'; f.frequency.value = K[0]; g.gain.value = K[1]; s.connect(f); f.connect(g); g.connect(buses.amb); s.start();
  amb = { s, i: setInterval(() => { if (C.state === 'running' && !paused && Math.random() < .5) { const t = C.currentTime; for (let i = 0; i < (place === 'park' ? 3 : 1); i++) tone('amb', K[2] * (.9 + Math.random() * .25), t + i * .11, place === 'under' ? .5 : .09, { type: 'sine', g: .05, x: Math.random() * 2 - 1, slide: place === 'docks' ? .7 : 1 }); } }, 2300) };
}
function pump() {
  if (!C || C.state !== 'running' || !song) return; if (nextT < C.currentTime) nextT = C.currentTime + .05;
  const S = song.S, len = 60 / S.bpm / 4, box = opt.get('band') === 1, sc = S.minor ? MIN : MAJ, note = (deg, oct = 0) => S.root + sc[((deg % 7) + 7) % 7] + 12 * (Math.floor(deg / 7) + oct);
  while (nextT < C.currentTime + .18) {
    const bar = song.c.bars[Math.floor(stepN / 16) % song.c.bars.length], k = stepN % 16, t = nextT + (k % 2 ? len * S.swing : 0), ch = bar.chord, hot = opt.get('layers') ? heat : .4;
    const n = bar.line[k]; if (n >= 0 && !(bar.part === 0 && bar.i < 2)) { const f = hz(note(n, 1)); if (box) tone('music', f * 2, t, len * 5, { type: 'sine', g: .13 }); else { tone('music', f, t, len * 1.8, { type: bar.part % 3 === 2 ? 'square' : 'triangle', g: bar.part % 3 === 2 ? .07 : .17 }); if (bar.part > 2) tone('music', f * 2, t, len, { type: 'sine', g: .05 }); } }
    if (k % 4 === 0) tone('music', hz(note(ch + (k === 8 ? 4 : 0), -2)), t, len * (box ? 5 : 3), { type: box ? 'sine' : 'triangle', g: box ? .12 : .3 });
    if (k % 4 === 2) for (const d of [0, 2, 4]) tone('music', hz(note(ch + d, 0)), t + d * .004, len * (box ? 4 : 1.4), { type: box ? 'sine' : 'sawtooth', g: box ? .04 : .028 });
    if (!box) { if (k % 8 === 0) tone('music', 110, t, .14, { type: 'sine', g: .34, slide: .45 }); if (k % 8 === 4) hiss('music', t, .1, 1900, .8, .13); if (k % 2 === 0) hiss('music', t, .03, 7000, 1.5, .045);
      if (hot > .5) { if (k % 4 === 2) tone('music', 110, t, .1, { type: 'sine', g: .2, slide: .5 }); hiss('music', t, .02, 9000, 2, .03); if (k % 4 === 0) tone('music', hz(note(ch, -1)), t, len * 2, { type: 'sawtooth', g: .05 }); } }
    nextT += len; stepN++;
  }
}
export const state = () => C ? C.state : 'none';
