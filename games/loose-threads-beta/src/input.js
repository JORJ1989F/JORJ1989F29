/* Loose Threads Beta: keys, pads, mouse and fingers, all read the same way. Produced by Jack Orville Rose Jr. */
import { opt, disk } from './settings.js';
export const ACTIONS = ['attack', 'kick', 'jump', 'grab', 'special', 'pause'];
export const LABEL = { attack: 'Punch / use', kick: 'Kick / throw', jump: 'Jump', grab: 'Grab / drop', special: 'Spin attack', pause: 'Pause' };
const KEYS = [
  { up: 'KeyW', down: 'KeyS', left: 'KeyA', right: 'KeyD', attack: 'KeyJ', kick: 'KeyK', jump: 'Space', grab: 'KeyL', special: 'KeyI', pause: 'Escape' },
  { up: 'ArrowUp', down: 'ArrowDown', left: 'ArrowLeft', right: 'ArrowRight', attack: 'Numpad1', kick: 'Numpad2', jump: 'Numpad0', grab: 'Numpad3', special: 'Numpad5', pause: 'NumpadEnter' }
];
const PAD = { attack: 2, kick: 1, jump: 0, grab: 3, special: 5, pause: 9 };
let binds = { keys: KEYS.map(k => ({ ...k })), pad: { ...PAD } };
try { const s = JSON.parse(disk.get('binds') || 'null'); if (s) binds = { keys: KEYS.map((k, i) => Object.assign({ ...k }, s.keys && s.keys[i])), pad: Object.assign({ ...PAD }, s.pad) }; } catch (e) { /* defaults */ }
export const bindings = () => binds;
export function rebind(kind, player, action, code) { const t = kind === 'keys' ? binds.keys[player] : binds.pad; for (const a in t) if (t[a] === code) t[a] = t[action]; t[action] = code; disk.set('binds', JSON.stringify(binds)); }
export function resetBinds() { binds = { keys: KEYS.map(k => ({ ...k })), pad: { ...PAD } }; disk.del('binds'); }

export const down = new Set();
export let mode = matchMedia('(pointer:coarse)').matches ? 'touch' : 'keys';
export let padName = '';
const modeSubs = []; export const onMode = f => modeSubs.push(f);
function setMode(m) { if (m !== mode) { mode = m; modeSubs.forEach(f => f(m)); } }
export const touch = { x: 0, y: 0, attack: 0, kick: 0, jump: 0, grab: 0, special: 0, pause: 0 };

let onMenu = () => { }, capture = null;
export const menuSink = f => { onMenu = f; };
export const captureNext = f => { capture = f; };
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return; if (e.target && /TEXTAREA|INPUT/.test(e.target.tagName)) return;
  setMode('keys'); if (/^(Arrow|Space|Tab|Escape|Enter)/.test(e.code)) e.preventDefault();
  if (capture) { e.preventDefault(); const f = capture; capture = null; f('keys', e.code); return; }
  down.add(e.code);
  const m = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down', ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right', Enter: 'ok', NumpadEnter: 'ok', Space: 'ok', KeyJ: 'ok', Escape: 'back', Backspace: 'back', KeyK: 'back' }[e.code];
  onMenu(m || 'any', e.repeat);
});
addEventListener('keyup', e => down.delete(e.code));
addEventListener('blur', () => { down.clear(); });
addEventListener('pointerdown', e => setMode(e.pointerType === 'touch' ? 'touch' : 'keys'), true);

/* pads: the press that wakes one is never taken as a choice */
const prev = {}; let repeatT = 0, lastDir = '';
const dz = () => [.1, .18, .26, .35][opt.get('dead')];
export const pads = () => { try { return [...navigator.getGamepads()].filter(p => p && p.connected); } catch (e) { return []; } };
function stick(p) {
  const o = opt.get('swap') ? 2 : 0; let x = p.axes[o] || 0, y = p.axes[o + 1] || 0; const d = Math.hypot(x, y), z = dz();
  if (d < z) x = y = 0; else { const k = Math.pow(Math.min(1, (d - z) / (.92 - z)), [1.5, 1, .7][opt.get('sens')]) / d; x *= k; y *= k; }
  if (opt.get('invert')) y = -y;
  const b = i => p.buttons[i] && p.buttons[i].pressed; if (b(14)) x = -1; if (b(15)) x = 1; if (b(12)) y = -1; if (b(13)) y = 1;
  return { x, y };
}
export function pollPads(now) {
  for (const p of pads()) {
    const was = prev[p.index], cur = p.buttons.map(b => b.pressed); prev[p.index] = cur;
    if (!was) continue;
    padName = p.id;
    const hit = cur.findIndex((v, i) => v && !was[i]); const s = stick(p);
    if (hit >= 0 || Math.hypot(s.x, s.y) > .5) setMode('pad');
    if (capture) { if (hit >= 0) { const f = capture; capture = null; f('pad', hit); } continue; }
    if (hit === 0) onMenu('ok'); else if (hit === 1) onMenu('back'); else if (hit === 9) onMenu('start'); else if (hit === 4) onMenu('tabl'); else if (hit === 5) onMenu('tabr'); else if (hit >= 0 && hit < 12) onMenu('any');
    const dir = s.y < -.6 ? 'up' : s.y > .6 ? 'down' : s.x < -.6 ? 'left' : s.x > .6 ? 'right' : '';
    if (dir && (dir !== lastDir || now > repeatT)) { repeatT = now + (dir !== lastDir ? 330 : 130); lastDir = dir; onMenu(dir); } else if (!dir) lastDir = '';
  }
}
export function read(player, players) {
  const k = binds.keys[player], o = { x: 0, y: 0 }; const has = c => down.has(c);
  o.x = (has(k.right) ? 1 : 0) - (has(k.left) ? 1 : 0); o.y = (has(k.down) ? 1 : 0) - (has(k.up) ? 1 : 0);
  if (players === 1 && !o.x && !o.y) { o.x = (has('ArrowRight') ? 1 : 0) - (has('ArrowLeft') ? 1 : 0); o.y = (has('ArrowDown') ? 1 : 0) - (has('ArrowUp') ? 1 : 0); }
  for (const a of ACTIONS) o[a] = has(k[a]);
  const L = pads(), mine = players === 1 ? L : L[player] ? [L[player]] : [];
  for (const p of mine) { const s = stick(p); if (s.x || s.y) { o.x = s.x; o.y = s.y; } for (const a of ACTIONS) { const b = p.buttons[binds.pad[a]]; if (b && b.pressed) o[a] = true; } if (p.buttons[7] && p.buttons[7].value > .4) o.special = true; }
  if (player === 0) { if (touch.x || touch.y) { o.x = touch.x; o.y = touch.y; } for (const a of ACTIONS) if (touch[a]) o[a] = true; }
  return o;
}
export function rumble(strength, ms) {window.Rumble&&Rumble.phone(strength,ms);
  const r = opt.get('rumble'); if (!r || mode !== 'pad') return; for (const p of pads()) try { p.vibrationActuator && p.vibrationActuator.playEffect('dual-rumble', { duration: ms, strongMagnitude: strength * r / 2, weakMagnitude: strength * r / 3 }); } catch (e) { /* no motors */ }
}
