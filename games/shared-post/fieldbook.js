/* Field book: a panel beside a finished game bundle. It only reads the game's save.
   Each game passes its own story notes, next step, goals, daily tasks and cast. */
export function fieldbook(cfg) {
  const id = 'fb-' + cfg.id;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const read = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch { return null; } };
  const load = () => { try { return cfg.load(read) || {}; } catch { return {}; } };
  const dayKey = d => d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate();
  const ownKey = id + '.v1';
  let own = Object.assign({ day: '', slot: null, base: null, done: false, streak: 0, last: '' }, read(ownKey) || {});
  const keep = () => { try { localStorage.setItem(ownKey, JSON.stringify(own)); } catch { /* storage off */ } };

  const task = () => cfg.daily[Math.floor(new Date().setHours(12, 0, 0, 0) / 864e5) % cfg.daily.length];
  function tick() {
    const s = load(), [, stat, amount] = task(), today = dayKey(new Date()), slot = cfg.slot ? cfg.slot(read) : 0;
    let now = 0;
    try { now = +stat(s) || 0; } catch { /* no save yet */ }
    if (own.day !== today || own.slot !== slot || own.base == null || now < own.base) {
      if (own.day !== today) own.done = false;
      own.day = today; own.slot = slot; own.base = now;
    }
    const got = Math.max(0, now - own.base);
    if (!own.done && got >= amount) {
      const y = new Date(); y.setDate(y.getDate() - 1);
      own.streak = own.last === dayKey(y) ? own.streak + 1 : 1;
      own.last = today; own.done = true;
    }
    keep();
    return { s, got: own.done ? amount : got };
  }

  const css = document.createElement('style');
  css.textContent = `#${id}-b{position:fixed;left:10px;bottom:10px;z-index:2147482000;padding:8px 12px;border:2px solid #2a1c10;border-radius:0;background:#f2e2bd;color:#2a1c10;font:700 13px/1.2 system-ui,sans-serif;cursor:pointer}
#${id}{position:fixed;inset:0;z-index:2147483000;background:rgba(8,6,4,.86);overflow:auto;padding:22px 12px}#${id}[hidden],#${id}-b[hidden]{display:none}
#${id} .bx{max-width:620px;margin:0 auto;background:#f2e2bd;color:#2a1c10;padding:20px 22px 26px;font:15px/1.5 system-ui,sans-serif;position:relative;text-align:left;user-select:text}
#${id} h2{margin:0 0 8px;font-size:24px;color:#2a1c10}#${id} h3{margin:18px 0 6px;font-size:16px;color:#2a1c10;border-bottom:2px solid #2a1c10}
#${id} p{margin:5px 0}#${id} ul{list-style:none;margin:0;padding:0}#${id} li{margin:7px 0}
#${id} .x{position:absolute;top:12px;right:12px;padding:8px 14px;border:0;border-radius:0;background:#2a1c10;color:#f2e2bd;font-weight:700;cursor:pointer}
#${id} .fbm{height:8px;background:#d6c08d;margin-top:3px}#${id} .fbm i{display:block;height:100%;background:#7a3d12}`;
  document.head.appendChild(css);
  const btn = document.createElement('button'); btn.id = id + '-b'; btn.type = 'button'; btn.textContent = cfg.title + ' (L)';
  const panel = document.createElement('div'); panel.id = id; panel.hidden = true;
  document.body.append(btn, panel);

  const bar = (have, need) => `<div class="fbm"><i style="width:${Math.min(100, Math.round(have / need * 100))}%"></i></div>`;
  function draw() {
    const { s, got } = tick(), [text, , amount] = task();
    const notes = cfg.notes.filter(n => { try { return n[0](s); } catch { return false; } });
    const goals = (cfg.goals(s) || []).filter(g => g.have < g.need).sort((a, b) => b.have / b.need - a.have / a.need).slice(0, 3);
    const next = cfg.next(s) || [];
    const n = x => Math.floor(x).toLocaleString();
    panel.innerHTML = `<div class="bx" role="dialog" aria-modal="true" aria-label="${esc(cfg.title)}"><button type="button" class="x">Close</button><h2>${esc(cfg.title)}</h2>` +
      `<h3>Where next</h3><ul>${next.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` +
      `<h3>Today${own.streak ? ` · ${own.streak}-day streak` : ''}</h3><p>${own.done ? '✓ ' : ''}${esc(text)} (${n(got)} of ${n(amount)})</p>${bar(got, amount)}` +
      `<h3>Closest goals</h3>${goals.length ? '<ul>' + goals.map(g => `<li>${esc(g.t)} (${n(g.have)} of ${n(g.need)})${g.win ? ' · earns ' + esc(g.win) : ''}${bar(g.have, g.need)}</li>`).join('') + '</ul>' : '<p>Every goal here is done.</p>'}` +
      `<h3>The story so far</h3>${notes.length ? notes.slice().reverse().map(x => `<p><b>${esc(x[1])}.</b> ${esc(x[2])}</p>`).join('') : '<p>Nothing yet. Start a game and come back.</p>'}` +
      `<h3>Who’s who</h3><ul>${cfg.cast.map(c => `<li><b>${esc(c[0])}</b> ${esc(c[1])}</li>`).join('')}</ul></div>`;
    panel.querySelector('.x').onclick = close;
  }
  function open() { draw(); panel.hidden = false; panel.scrollTop = 0; panel.querySelector('.x').focus(); if (document.pointerLockElement) document.exitPointerLock(); }
  function close() { panel.hidden = true; }
  btn.addEventListener('click', e => { e.stopPropagation(); open(); });
  for (const t of ['pointerdown', 'mousedown', 'mouseup', 'click', 'touchstart']) { btn.addEventListener(t, e => e.stopPropagation()); panel.addEventListener(t, e => e.stopPropagation()); }
  addEventListener('keydown', e => {
    if (!panel.hidden) { if (e.code === 'Escape' || e.code === 'KeyL') close(); e.stopImmediatePropagation(); return; }
    if (e.code === 'KeyL' && !e.repeat && !btn.hidden && !/INPUT|TEXTAREA|SELECT/.test((e.target && e.target.tagName) || '')) { e.stopImmediatePropagation(); open(); }
  }, true);
  /* the button only shows while the game is on a menu */
  setInterval(() => { let on = true; try { on = cfg.onMenu ? !!cfg.onMenu() : true; } catch { /* show it */ } btn.hidden = !on; tick(); }, 800);
  tick();
  return { open, close };
}
