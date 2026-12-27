/* Loose Threads Beta: the menus, drawn as linen labels and felt patches. One list at a time, driven by
   keys, pad, mouse or finger. Produced by Jack Orville Rose Jr. */
import { sfx } from './audio.js';
import { mode, bindings, menuSink } from './input.js';
import { opt } from './settings.js';
export const $ = id => document.getElementById(id);
export function el(tag, cls, text, parent) { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined && text !== null) e.textContent = text; if (parent) parent.appendChild(e); return e; }

/* ---------- button prompts ---------- */
const PADN = { letters: ['A', 'B', 'X', 'Y', 'LB', 'RB', 'LT', 'RT', 'View', 'Start', 'L3', 'R3', 'Up', 'Down', 'Left', 'Right'], shapes: ['cross', 'circle', 'square', 'tri', 'L1', 'R1', 'L2', 'R2', 'Share', 'Options', 'L3', 'R3', 'Up', 'Down', 'Left', 'Right'] };
const SHAPE = { cross: '<path d="M5 5l10 10M15 5L5 15"/>', circle: '<circle cx="10" cy="10" r="6"/>', square: '<rect x="4.5" y="4.5" width="11" height="11"/>', tri: '<path d="M10 3.5L17 15.5H3z"/>' };
export const keyName = c => ({ Space: 'Space', Escape: 'Esc', ArrowUp: 'Up', ArrowDown: 'Down', ArrowLeft: 'Left', ArrowRight: 'Right', Enter: 'Enter', NumpadEnter: 'Num Enter', ShiftLeft: 'L Shift', ShiftRight: 'R Shift' }[c] || c.replace(/^Key|^Digit/, '').replace(/^Numpad/, 'Num '));
export function padStyle(name) { const g = opt.get('glyph'); if (g === 1) return 'letters'; if (g === 2) return 'shapes'; return /054c|sony|dualsense|dualshock|playstation/i.test(name || '') ? 'shapes' : 'letters'; }
export function glyph(action, padName, player = 0, forced) {
  const m = forced || (opt.get('glyph') === 3 ? 'keys' : opt.get('glyph') === 1 || opt.get('glyph') === 2 ? 'pad' : mode), s = el('span', 'gl');
  if (m === 'pad') { const i = action === 'ok' ? 0 : action === 'back' ? 1 : bindings().pad[action], n = PADN[padStyle(padName)][i] || 'B' + i; s.classList.add('gl-pad'); if (SHAPE[n]) s.innerHTML = '<svg viewBox="0 0 20 20" aria-label="' + n + '">' + SHAPE[n] + '</svg>'; else s.textContent = n; }
  else if (m === 'touch') { s.classList.add('gl-touch'); s.textContent = { ok: 'Tap', back: 'Back', attack: 'Punch', kick: 'Kick', jump: 'Jump', grab: 'Grab', special: 'Spin', pause: 'Pause' }[action] || action; }
  else { s.classList.add('gl-key'); s.textContent = action === 'ok' ? 'Enter' : action === 'back' ? 'Esc' : keyName(bindings().keys[player][action]); }
  return s;
}

/* ---------- screens ---------- */
let cur = null, rows = [], at = 0;
export const layer = () => $('ui');
export const current = () => cur;
/* scr: { cls, title, sign, sub, items: [{label, act, val(), step(d), about, off, swatch}] | fn, back, body(el), hint } */
export function show(scr, keep) {
  const L = layer(), prev = cur; cur = scr; L.innerHTML = ''; if (!scr) { L.className = ''; return; }
  L.className = 'on ' + (scr.cls || '');
  const box = el('div', 'panel', null, L); if (scr.sign) { const i = el('img', 'sign', null, box); i.src = 'art/load/' + scr.sign + '.webp'; i.alt = scr.title || ''; }
  else if (scr.title) el('h2', '', scr.title, box);
  if (scr.sub) el('p', 'sub', scr.sub, box);
  if (scr.tabs) { const t = el('div', 'tabs', null, box); scr.tabs.forEach((n, i) => { const b = el('div', 'tab' + (i === scr.tab ? ' on' : ''), n, t); b.onclick = () => { sfx('move'); scr.pick(i); }; }); }
  if (scr.body) scr.body(el('div', 'body', null, box));
  const list = el('div', 'list', null, box), items = typeof scr.items === 'function' ? scr.items() : scr.items || []; rows = [];
  const about = el('p', 'about', '', box);
  items.forEach((it, i) => {
    const row = el('div', 'row' + (it.val ? ' value' : '') + (it.off ? ' off' : ''), null, list); row.setAttribute('role', 'button'); row.tabIndex = -1;
    el('span', 'lab', it.label, row);
    if (it.val) { const v = el('span', 'val', null, row), l = el('i', 'arr l', null, v), t = el('b', '', it.val(), v), r = el('i', 'arr r', null, v); const turn = d => { if (it.off) return sfx('no'); it.step(d); sfx('move'); t.textContent = it.val(); refresh(); };
      l.onclick = e => { e.stopPropagation(); focus(i); turn(-1); }; r.onclick = e => { e.stopPropagation(); focus(i); turn(1); }; row.turn = turn; }
    row.onclick = () => { focus(i, true); activate(); }; row.onpointerenter = e => { if (e.pointerType === 'mouse') focus(i, true); };
    rows.push({ row, it, about });
  });
  if (!scr.nohint) { const h = el('div', 'hint', null, box); if (mode !== 'touch') { h.append(glyph('ok'), ' choose'); if (scr.back) h.append('   ', glyph('back'), ' back'); if (items.some(i => i.val)) h.append('   left and right to change'); } if (scr.back) { const b = el('div', 'backbtn', 'Back', box); b.onclick = () => back(); } }
  const i = keep && prev ? Math.min(at, rows.length - 1) : Math.max(0, items.findIndex(i => i.first));
  focus(i < 0 ? 0 : i, false, true); if (scr.shown) scr.shown(box);
}
function refresh() { for (const r of rows) if (r.it.val) r.row.querySelector('b').textContent = r.it.val(); }
export function focus(i, quiet, first) {
  if (!rows.length) return; i = (i + rows.length) % rows.length; const moved = i !== at; at = i;
  rows.forEach((r, k) => r.row.classList.toggle('sel', k === i)); const r = rows[i]; r.about.textContent = r.it.about || ''; r.row.scrollIntoView({ block: 'nearest' });
  if (cur && cur.focused && (moved || first)) cur.focused(i); if (moved && !quiet && !first) sfx('move');
}
function activate() { const r = rows[at]; if (!r) return; if (r.it.off) return sfx('no'); if (r.it.act) { sfx('ok'); r.it.act(); } else if (r.row.turn) r.row.turn(1); }
export function back() { if (cur && cur.back) { sfx('back'); cur.back(); } }
export function menuKey(k, repeat) {
  if (!cur) return; if (cur.key && cur.key(k)) return;
  if (k === 'up') focus(at - 1); else if (k === 'down') focus(at + 1); else if ((k === 'left' || k === 'right') && rows[at]) { if (rows[at].row.turn) rows[at].row.turn(k === 'left' ? -1 : 1); else if (cur.across) focus(at + (k === 'left' ? -1 : 1)); }
  else if (k === 'ok' && !repeat) activate(); else if (k === 'back' && !repeat) back();
}
export const reshow = () => { if (cur) show(cur, true); };
export function toast(text, ms = 2200) { const t = $('toast'); t.textContent = text; t.classList.add('on'); clearTimeout(t.h); t.h = setTimeout(() => t.classList.remove('on'), ms); }
export function confirm(question, yes, no) { show({ cls: 'mid', title: question, items: [{ label: 'No, go back', act: no, first: true }, { label: 'Yes', act: yes }], back: no }); }
