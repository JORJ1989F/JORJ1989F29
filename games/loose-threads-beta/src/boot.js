/* Loose Threads Beta: first page. Checks the device, offers the graphics cards before anything large is
   fetched, then brings in the game. Produced by Jack Orville Rose Jr. */
import { opt, disk } from './settings.js';
const $ = id => document.getElementById(id);
const fail = (msg, more) => { $('err').style.display = 'flex'; if (msg) $('errtext').textContent = msg; $('errmsg').textContent = more || ''; };
window.LTFAIL = more => { fail(null, more); const again = e => { if (e.type !== 'keydown' || e.code === 'KeyR') location.reload(); }; addEventListener('pointerdown', again); addEventListener('keydown', again); };
addEventListener('error', e => { if (!window.LTUP) window.LTFAIL(e.message); });
const coarse = matchMedia('(pointer:coarse)').matches;
function recommend() { return 0; // Quick for everybody
  const cores = navigator.hardwareConcurrency || 4, mem = navigator.deviceMemory || (coarse ? 4 : 8);
  if (cores <= 2 || mem <= 2) return 0;
  if (coarse || cores <= 4 || mem <= 4) return 1;
  return 2;
}
const CARDS = [['Quick', 'Small download, smooth on modest devices.'], ['Medium', 'More light and leaves.'], ['High', 'Soft shadows, glow and deep fur.'], ['4K Ultra', 'For strong machines and big screens.'], ['Auto', 'Picks for this device and adjusts as you play.']];
function go(failedLast) {
  const rec = recommend(), p = opt.get('preset'), eff = p === 4 ? rec : p === 5 ? Math.min(2, opt.get('res') > 1 ? 2 : 1) : p;
  disk.set('starting', '1');
  window.LTBOOT = { tier: ['low', 'medium', 'high', 'high'][eff], ultra: eff === 3, ok() { window.LTUP = true; disk.del('starting'); if (failedLast) setTimeout(() => { const t = $('toast'); t.textContent = 'The last start did not finish, so this one uses Quick graphics. Change it in Settings.'; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 7000); }, 500); } };
  import('./main.js').catch(e => window.LTFAIL(String(e && e.stack || e)));
}
function chooser() {
  const rec = recommend(), box = $('choose'), row = $('cards'); box.hidden = false; let at = rec, dont = !opt.get('ask');
  const cards = CARDS.map(([n, t], i) => { const c = document.createElement('div'); c.className = 'card c' + i; c.setAttribute('role', 'button'); c.innerHTML = '<i></i><b></b><span></span>'; c.querySelector('b').textContent = n; c.querySelector('span').textContent = t; if (i === rec) { const m = document.createElement('em'); m.textContent = 'Recommended'; c.appendChild(m); } row.appendChild(c); c.onclick = () => pick(i); c.onpointerenter = e => { if (e.pointerType === 'mouse') mark(i); }; return c; });
  const tick = $('dont'); const draw = () => { tick.classList.toggle('on', dont); cards.forEach((c, i) => c.classList.toggle('sel', i === at)); tick.classList.toggle('sel', at === 5); };
  const mark = i => { at = (i + 6) % 6; draw(); };
  tick.onclick = () => { dont = !dont; draw(); };
  function pick(i) {
    try { const A = window.AudioContext || window.webkitAudioContext; if (A && !window.LTAUDIO) { window.LTAUDIO = new A(); window.LTAUDIO.resume(); } } catch (e) { /* silent */ }
    opt.set('preset', i, true); opt.set('ask', dont ? 0 : 1, true); box.hidden = true; removeEventListener('keydown', key); clearInterval(poll); go(false);
  }
  const act = () => { if (at === 5) tick.onclick(); else pick(at); };
  const key = e => { if (/Arrow(Right|Down)|KeyD|KeyS/.test(e.code)) mark(at + 1); else if (/Arrow(Left|Up)|KeyA|KeyW/.test(e.code)) mark(at - 1); else if (e.code === 'Enter' || e.code === 'Space' || e.code === 'KeyJ') act(); else return; e.preventDefault(); };
  addEventListener('keydown', key);
  /* pads: the press that wakes the pad is not a choice */
  const prev = {}; const poll = setInterval(() => { let L = []; try { L = [...navigator.getGamepads()].filter(Boolean); } catch (e) { return; }
    for (const p of L) { const was = prev[p.index], cur = { b: p.buttons.map(b => b.pressed), x: Math.abs(p.axes[0]) > .6 ? Math.sign(p.axes[0]) : 0 }; prev[p.index] = cur; if (!was) continue; const hit = i => cur.b[i] && !was.b[i];
      if (hit(15) || hit(13) || cur.x > 0 && was.x <= 0) mark(at + 1); else if (hit(14) || hit(12) || cur.x < 0 && was.x >= 0) mark(at - 1); else if (hit(0)) act(); } }, 50);
  draw();
}
let gl2 = false; try { gl2 = !!document.createElement('canvas').getContext('webgl2'); } catch (e) { gl2 = false; }
if (!gl2) fail('This game needs 3D graphics (WebGL 2), which this browser does not offer. Try a current Chrome, Edge, Firefox or Safari.');
else {
  const failedLast = disk.get('starting') === '1';
  if (failedLast) { opt.set('preset', 0, true); go(true); }
  else if (disk.get('opts') && !opt.get('ask') || /[?&]quick/.test(location.search)) go(false);
  else chooser();
}
