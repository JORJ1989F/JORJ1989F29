'use strict';
/* Farm Beta: the cast whistle, the same as Post Beta's. Produced by Jack Orville Rose Jr.
   Blow it (the whistle by the Bag, the H key, or Settings, Cast) and the people of the valley swap between
   the original cast and the plush cast, and back. Everyone in the room changes where they stand; nothing else moves.
   The choice is kept with the settings. Sets that have no plush version yet stay as they are. */
const Whistle = { on: false };
(function () {
  if (typeof CAST_PLUSH === 'undefined' || typeof CAST_FRAMES === 'undefined' || !Cast.on) return;
  const F = CAST_FRAMES, ORIG = {}, P = CAST_PLUSH;
  for (const n in P) if (F[n]) ORIG[n] = F[n];
  const base = n => n.replace(/\.b$/, '');
  const apply = on => { Whistle.on = on; for (const n in ORIG) F[n] = on ? P[n] : ORIG[n]; };
  /* plush pictures live in cast/plush/; the picture cache keeps the two apart */
  const want0 = Cast.want; Cast.want = n => want0(Whistle.on && P[base(n)] ? '../plush/sheets/' + n : n);
  Cast.faceFile = n => `${Cast.dir}${Whistle.on && P[n] ? 'plush/' : ''}faces/${n}.webp`;
  const face0 = faceOf; faceOf = id => { const s = face0(id); return Whistle.on ? s.replace(/faces\/([^/]+)\.webp$/, (m, n) => P[n] ? 'plush/faces/' + n + '.webp' : m) : s; };
  apply(!!Opt.plush); FXU.uPlush.value = Whistle.on ? 1 : 0;
  const world = on => { const a = FXU.uPlush.value, b = on ? 1 : 0, t0 = performance.now(), step = () => { const k = Math.min(1, (performance.now() - t0) / 700); FXU.uPlush.value = a + (b - a) * k * k * (3 - 2 * k); if (k < 1) requestAnimationFrame(step); }; step(); };

  /* swap everyone standing in a scene, once their new pictures are in */
  const actors = () => { const out = []; for (const s of [W && W.scene, Bt && Bt.scene, Mi && Mi.scene, typeof Map3 !== 'undefined' && Map3.scene]) if (s) s.traverse(o => { const S = o.userData && o.userData.cast; if (S && S.n && ORIG[S.n]) out.push(S); }); return out; };
  let busy = false;
  Whistle.set = async on => {
    if (busy || on === Whistle.on) return; busy = true;
    Opt.plush = on ? 1 : 0; saveOpt(); apply(on); world(on);
    const list = actors(), tex = list.map(S => Cast.want(S.n));
    await Promise.race([Promise.all(tex.map(t => t.wait)), new Promise(r => setTimeout(r, 6000))]);
    list.forEach((S, i) => { if (!tex[i].ok) return; S.d = F[S.n]; S.tx = tex[i]; S.ty = null; S.b = 0; });
    const img = $('#faceImg'); if (img && img.src) img.src = img.src.replace(/(plush\/)?faces\/([^/?]+)\.webp/, (m, p, n) => (on && P[n] ? 'plush/' : '') + 'faces/' + n + '.webp');
    busy = false;
  };
  Whistle.blow = () => { Snd.wake(); Snd.play('chime'); const on = !Whistle.on; Whistle.set(on); if (typeof toast === 'function') toast(on ? 'Pheep! The plush cast steps in.' : 'Pheep! The original cast is back.', 2200); const b = $('#whistleBtn'); if (b) { b.classList.toggle('on', on); b.classList.remove('blow'); void b.offsetWidth; b.classList.add('blow'); } };

  /* the whistle itself, by the Bag */
  const hud = $('#hudr'), b = document.createElement('button'); b.id = 'whistleBtn'; b.title = 'Cast whistle (H): swap the original and plush casts'; b.setAttribute('aria-label', 'Cast whistle: swap the original and plush casts');
  b.innerHTML = '<svg viewBox="0 0 40 28" aria-hidden="true"><path d="M4 9h17a9 9 0 1 1-6.8 14.9L4 15z" fill="#f6b720" stroke="#15211e" stroke-width="2.4" stroke-linejoin="round"/><circle cx="24" cy="18" r="4.2" fill="#15211e"/><path d="M8 9V5h7v4" fill="none" stroke="#15211e" stroke-width="2.4"/><path d="M33 6l4-3M34 11h5M32 2l1-2" stroke="#c4622d" stroke-width="2" stroke-linecap="round" class="toot"/></svg><kbd>H</kbd>';
  b.classList.toggle('on', Whistle.on); b.addEventListener('click', e => { e.stopPropagation(); Whistle.blow(); }); b.addEventListener('pointerdown', e => e.stopPropagation());
  if (hud) hud.insertBefore(b, $('#menuBtn'));
  addEventListener('keydown', e => { if (e.code === 'KeyH' && !e.repeat && !e.ctrlKey && !e.metaKey && !e.altKey && (Mode === 'field' || Mode === 'map' || Mode === 'battle')) { e.preventDefault(); Whistle.blow(); } });
})();
