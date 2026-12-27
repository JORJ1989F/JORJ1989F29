'use strict';
/* Farm Beta 0.9. Produced by Jack Orville Rose Jr.
   The graphics chooser. It shows before the game itself downloads, asks which picture level to start in,
   and then loads the game's scripts in order. Only Auto changes level by itself.
   Saved as farm-beta-gfx: { pick: 0..4, ask: 1|0, tried: 1 while a start is under way, ok: 1 once the title opened }.
   Levels: 0 Quick, 1 Medium, 2 High, 3 4K Ultra, 4 Auto. */
(function () {
  const KEY = 'farm-beta-gfx', root = document.getElementById('gfxpick');
  let G = { pick: 4, ask: 1 }; try { Object.assign(G, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) { }
  const keep = () => { try { localStorage.setItem(KEY, JSON.stringify(G)); } catch (e) { } };
  window.BetaGfx = { get: () => G, set: o => { Object.assign(G, o); keep(); }, ready: () => { G.tried = 0; G.ok = 1; keep(); } };

  /* ---------- what this device can do ---------- */
  const touch = matchMedia('(pointer:coarse)').matches || 'ontouchstart' in window, mem = navigator.deviceMemory || 0, cores = navigator.hardwareConcurrency || 4;
  const sw = Math.max(screen.width, screen.height) * (devicePixelRatio || 1), sh = Math.min(screen.width, screen.height) * (devicePixelRatio || 1);
  let gl2 = false, maxTex = 0, maxRb = 0, soft = false, gl = null;
  try { const c = document.createElement('canvas'); gl = c.getContext('webgl2'); gl2 = !!gl; if (!gl) gl = c.getContext('webgl') || c.getContext('experimental-webgl'); if (gl) { maxTex = gl.getParameter(gl.MAX_TEXTURE_SIZE); maxRb = gl.getParameter(gl.MAX_RENDERBUFFER_SIZE); const e = gl.getExtension('WEBGL_debug_renderer_info'), n = String(gl.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : gl.RENDERER)); soft = /swiftshader|llvmpipe|software|basic render/i.test(n); const l = gl.getExtension('WEBGL_lose_context'); if (l) l.loseContext(); } } catch (e) { }
  const no = [null, null, null, null, null];
  if (!gl) no[0] = no[1] = no[2] = no[3] = no[4] = 'This browser has 3D graphics switched off.';
  else { if (maxRb < 3840 || maxTex < 4096) no[3] = 'This graphics card cannot draw a picture 3840 wide.'; if (soft) no[2] = no[3] = 'The browser is drawing without a graphics card.'; }
  let rec = touch ? (mem && mem <= 3 ? 0 : 1) : soft ? 0 : (sw >= 3800 && cores >= 8 && !no[3]) ? 3 : 2;
  const failed = G.tried && !G.ok; if (failed) rec = 0;
  /* a start that never reached the title, or a lost picture last time, brings Quick forward */
  let focus = failed ? 0 : (G.pick != null && !no[G.pick] ? G.pick : rec); if (no[focus]) focus = no.findIndex(x => !x);

  const LEVELS = [
    ['Quick', 'Every wall, prop and light, drawn up to 1280 by 720 with lighter grass and weather.', 'Older laptops, most phones'],
    ['Medium', 'Up to 1920 by 1080, with grass at three quarters and full weather.', 'Ordinary laptops, recent phones'],
    ['High', 'The full picture: every effect on, up to 2560 by 1440.', 'Most laptops and desktops'],
    ['4K Ultra', 'The full picture up to 3840 by 2160, with the finest shadows.', 'A strong graphics card and a 4K screen'],
    ['Auto', 'Starts at the full picture and steps down only if frames run slow, as the original did.', 'Any device']
  ];
  const DL = 'About 7 MB to the title screen, the same on every level. Each stop then brings its own music and pictures.';

  /* ---------- the card ---------- */
  if (!G.ask && !failed && !no[G.pick]) return go(G.pick, true);
  if (!gl) {   /* nothing can be drawn here: say so plainly, and still let the player try */
    root.innerHTML = '<div class="card" role="dialog" aria-labelledby="gpH"><h2 id="gpH">This browser has 3D switched off</h2><p class="why">Farm Beta draws its valley in 3D, and this browser is not letting the page use the graphics card. Turning on hardware acceleration in the browser\'s settings, or opening the game in another browser, usually fixes it.</p><div class="rows"><button class="lv at" data-i="0"><b>Try anyway</b><span>Loads the Quick level. If 3D stays off, the game says so and nothing is lost.</span><small>Your saves are kept either way</small></button></div></div>';
    root.classList.remove('hide'); const b = root.querySelector('.lv'); b.onclick = () => { root.querySelector('.card').classList.add('going'); go(0, false); }; setTimeout(() => b.focus(), 30);
    addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); b.click(); } }, { once: true }); return;
  }
  const why = failed ? '<p class="why">The last start did not reach the title, so Quick is chosen for you. Any level can still be picked.</p>' : '';
  root.innerHTML = '<div class="card" role="dialog" aria-labelledby="gpH"><h2 id="gpH">How should the farm look?</h2>' + why +
    '<div class="rows" role="listbox" aria-labelledby="gpH">' + LEVELS.map((l, i) => '<button class="lv" role="option" data-i="' + i + '"' + (no[i] ? ' aria-disabled="true"' : '') + '><b>' + l[0] + (i === rec ? '<em>Recommended</em>' : '') + '</b><span>' + (no[i] ? 'Not on this device. ' + no[i] : l[1]) + '</span><small>' + l[2] + '</small></button>').join('') + '</div>' +
    '<p class="dl">' + DL + '</p><div class="foot"><button class="stay" aria-pressed="' + (!G.ask) + '"><i></i>Don\'t ask again</button><small>You can change this later in Settings, under Picture.</small></div></div>';
  root.classList.remove('hide');
  const bs = [...root.querySelectorAll('.lv')], stay = root.querySelector('.stay');
  const mark = () => bs.forEach((b, i) => b.classList.toggle('at', i === focus));
  const move = d => { let i = focus; for (let k = 0; k < 5; k++) { i = (i + d + 5) % 5; if (!no[i]) break; } focus = i; mark(); bs[i].focus({ preventScroll: true }); };
  bs.forEach((b, i) => { b.onclick = () => { if (!no[i]) choose(i); }; b.onpointerenter = () => { if (!no[i]) { focus = i; mark(); } }; });
  stay.onclick = () => { G.ask = G.ask ? 0 : 1; stay.setAttribute('aria-pressed', !G.ask); keep(); };
  mark(); setTimeout(() => bs[focus] && bs[focus].focus({ preventScroll: true }), 30);
  const key = e => { const k = e.key; if (k === 'ArrowDown' || k === 'ArrowRight' || k === 's' || k === 'd') { e.preventDefault(); move(1); } else if (k === 'ArrowUp' || k === 'ArrowLeft' || k === 'w' || k === 'a') { e.preventDefault(); move(-1); } else if (k === 'Enter' || k === ' ' || k === 'z') { e.preventDefault(); if (document.activeElement === stay) return stay.click(); choose(focus); } };
  addEventListener('keydown', key, true);
  /* a controller: the first press only wakes it, later presses choose */
  const seen = new Set(); let held = {}, pad = 0;
  const poll = () => { if (done) return; pad = requestAnimationFrame(poll); for (const p of (navigator.getGamepads ? navigator.getGamepads() : [])) { if (!p) continue; const was = seen.has(p.index), b = i => p.buttons[i] && p.buttons[i].pressed, now = { a: b(0), x: b(2), up: b(12) || p.axes[1] < -.6, dn: b(13) || p.axes[1] > .6 }; if (!was) { seen.add(p.index); held[p.index] = now; continue; } const h = held[p.index] || {}; if (now.dn && !h.dn) move(1); if (now.up && !h.up) move(-1); if (now.x && !h.x) stay.click(); if (now.a && !h.a) choose(focus); held[p.index] = now; } };
  pad = requestAnimationFrame(poll);

  let done = false;
  function choose(i) {
    if (done || no[i]) return; done = true; cancelAnimationFrame(pad); removeEventListener('keydown', key, true);
    /* this press starts the sound: a context made now is allowed to play, and the game's own is made the same way after loading */
    try { const A = window.AudioContext || window.webkitAudioContext; if (A) { const c = new A(), o = c.createOscillator(), g = c.createGain(); g.gain.value = 0; o.connect(g); g.connect(c.destination); o.start(); o.stop(c.currentTime + .02); setTimeout(() => c.close(), 200); } } catch (e) { }
    root.querySelector('.card').classList.add('going'); go(i, false);
  }

  /* ---------- load the game in order, with a real count ---------- */
  function go(i, quiet) {
    G.pick = i; G.tried = 1; G.ok = 0; keep(); window.BETA_PICK = i;
    const L = ['../shared-post/truelight.js|look', 'vendor/three.min.js', 'engine/clock.js', 'engine/core.js', 'engine/sound.js', 'engine/look.js', 'engine/light.js', 'engine/models.js', 'engine/beasts.js', 'engine/post.js', 'engine/land.js', 'engine/world.js', 'engine/scenery.js', 'engine/life.js', 'engine/alive.js', 'engine/trimmings.js', 'engine/builders.js', 'engine/party.js', 'engine/battle.js', 'engine/sets.js', 'engine/spells.js', 'engine/dressing.js', 'engine/acting.js', 'engine/bosses.js', 'engine/mini.js', '../post-beta/cast/frames.js', '../post-beta/cast/plush/frames.js', '../post-beta/cast/names.js', 'engine/bestiary.js', 'engine/growth.js', 'engine/recruits.js', 'engine/wares.js', 'engine/cast.js', 'engine/whistle.js', 'engine/castpage.js', 'engine/fray.js', 'js/data.js', 'js/state.js', 'js/plot.js', 'js/hand.js', 'js/stock.js', 'engine/weather.js', 'js/places.js', 'js/people.js', 'js/folk.js', 'js/fest.js', 'js/shop.js', 'js/ui.js', 'js/demo.js', 'engine/beta.js', 'js/main.js', 'engine/pause.js'];
    const bar = document.getElementById('load'), all = L.length + 1; let n = 0;
    const tell = () => { if (bar) bar.textContent = 'Opening the gate... ' + Math.round(n / all * 100) + '%'; const p = root.querySelector('.going .dl'); if (p) p.innerHTML = '<span class="bar"><i style="width:' + Math.round(n / all * 100) + '%"></i></span>Loading ' + LEVELS[i][0] + '... ' + Math.round(n / all * 100) + '%'; };
    if (quiet) root.classList.add('hide'); tell();
    const one = s => new Promise(ok => { const [src, look] = s.split('|'), e = document.createElement('script'); e.src = src; e.async = false; if (look) e.dataset.look = document.getElementById('gfxpick').dataset.look; e.onload = e.onerror = () => { n++; tell(); ok(); }; document.body.appendChild(e); });
    L.forEach(s => one(s)); /* async=false keeps the order while they download side by side */
    Promise.all([]).then(() => { const m = document.createElement('script'); m.type = 'module'; m.src = './field.js?v=1'; document.body.appendChild(m); });
    const gone = () => { if (n >= L.length) { n = all; tell(); setTimeout(() => root.classList.add('hide'), 250); if (typeof THREE === 'undefined') stuck('Part of the game did not load. Check the connection, then load it again.'); else boot(); } else setTimeout(gone, 120); }; gone();
  }
})();
