/* Loose Threads Beta: comic-book effects for the fights. Word bursts, speed lines, puffs and dizzy stars,
   drawn over the picture in the page. Produced by Jack Orville Rose Jr. */
import * as THREE from '../vendor/three.module.min.js';

const WORDS = {
  heavy: ['POW!', 'BAM!', 'WHAM!', 'BIFF!', 'SOCK!', 'THWACK!'], light: ['bop', 'thip', 'paf', 'tup'], block: ['TINK!'],
  break: ['CRASH!', 'KRAK!', 'SMASH!'], boom: ['KABOOM!'], slam: ['THOOM!'], defeat: ['POOF!', 'K.O.!'], windup: ['!?'], roll: ['VRRM!'], slide: ['SWOOSH!'], charge: ['GRRR!'], butt: ['BONK!'], pounce: ['BOING!'], foeDive: ['SWOOP!'], special: ['WHIRL!'], throw: ['FWIP!']
};
const LOOKS = { heavy: ['#ffe23a', '#e0302a', 1.15], light: ['#fff6e8', '#5a3a2a', .62], block: ['#bfe8ff', '#1c5a8a', .8], break: ['#ffb03a', '#5a1c10', 1.05], boom: ['#ff6a2a', '#fff6d8', 1.7], slam: ['#d8c8ff', '#3a2060', 1.3], defeat: ['#ffffff', '#c82a6a', 1.1], call: ['#fff6e8', '#2a2038', .8] };

let layer, lines, words = [], dizzy = [], at = 0, lastWord = 0;
const v = new THREE.Vector3();
export function initComic() {
  if (layer) return;
  layer = document.createElement('div'); layer.id = 'comic';
  lines = document.createElement('i'); lines.className = 'speed'; layer.appendChild(lines);
  for (let i = 0; i < 8; i++) { const e = document.createElement('b'), s = document.createElement('span'); e.className = 'pow'; e.appendChild(s); e.hidden = true; layer.appendChild(e); words.push({ e, s, t: 0, life: 0, x: 0, y: 0, z: 0 }); }
  for (let i = 0; i < 8; i++) { const e = document.createElement('u'); e.innerHTML = '<s>\u2605</s><s>\u2605</s><s>\u2605</s>'; e.hidden = true; layer.appendChild(e); dizzy.push(e); }
  const wrap = document.getElementById('wrap'), hud = document.getElementById('hud'); wrap.insertBefore(layer, hud);
}
function word(kind, x, y, z, look, now) {
  const list = WORDS[kind]; if (!list) return;
  const w = words[at = (at + 1) % words.length], [fill, ink, size] = LOOKS[look];
  w.s.textContent = list[Math.random() * list.length | 0]; w.e.style.setProperty('--fill', fill); w.e.style.setProperty('--ink2', ink); w.e.style.setProperty('--size', size);
  w.e.style.setProperty('--tilt', (Math.random() * 28 - 14).toFixed(0) + 'deg'); w.e.className = 'pow' + (look === 'light' || look === 'call' ? ' soft' : '');
  w.x = x + (Math.random() - .5) * .7; w.y = y + .45 + Math.random() * .3; w.z = z; w.t = 0; w.life = look === 'light' ? .4 : look === 'boom' ? 1 : .65; w.e.hidden = false; lastWord = now;
  w.e.style.animation = 'none'; void w.e.offsetWidth; w.e.style.animation = '';
}
function rush(flash) { lines.classList.remove('on'); if (flash) return; void lines.offsetWidth; lines.classList.add('on'); }

/* one game event. calm is true when the player asked for less motion or no flashes */
export function comicEvent(e, calm) {
  if (!layer) return; const now = performance.now();
  if (e.t === 'hit') { if (e.heavy) { word('heavy', e.x, e.y, e.z, 'heavy', now); rush(calm); } else if (now - lastWord > 420) word('light', e.x, e.y, e.z, 'light', now); }
  else if (e.t === 'block') word('block', e.x, e.y, e.z, 'block', now);
  else if (e.t === 'break') word('break', e.x, e.y, e.z, 'break', now);
  else if (e.t === 'boom') { word('boom', e.x, 1.2, e.z, 'boom', now); rush(calm); }
  else if (e.t === 'slam') { word('slam', e.x, .7, e.z, 'slam', now); rush(calm); }
  else if (e.t === 'defeat' || e.t === 'bossDown') word('defeat', e.x, e.y + .7, e.z, 'defeat', now);
  else if (e.t === 'windup' && WORDS[e.move]) word(e.move, e.x, 1.5, e.z, 'call', now);
  else if (e.t === 'special') word('special', e.x, 1.4, e.z, 'call', now);
}
export function clearComic() { for (const w of words) { w.life = 0; w.e.hidden = true; } for (const d of dizzy) d.hidden = true; if (lines) lines.classList.remove('on'); }
export function drawComic(dt, camera, G) {
  if (!layer) return; const W = innerWidth, H = innerHeight;
  const place = (el, x, y, z) => { v.set(x, y, z).project(camera); if (v.z > 1) return false; el.style.translate = ((v.x + 1) * W / 2).toFixed(0) + 'px ' + Math.max(40, (1 - v.y) * H / 2).toFixed(0) + 'px'; return true; };
  for (const w of words) { if (w.life <= 0) continue; w.t += dt; if (w.t >= w.life || !place(w.e, w.x, w.y + w.t * .5, w.z)) { w.life = 0; w.e.hidden = true; } }
  let n = 0;
  if (G) for (const o of [...G.players, ...G.foes]) { if (n >= dizzy.length) break; if (o.st !== 'down' && !(o.st === 'hurt' && o.F && o.F.heavy)) continue; if (place(dizzy[n], o.x, .75 * (o.scale || 1), o.z)) dizzy[n++].hidden = false; }
  for (; n < dizzy.length; n++) dizzy[n].hidden = true;
}
