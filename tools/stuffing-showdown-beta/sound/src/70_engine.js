// ------------------------------------------------------------------
// 10. THE SOUND MACHINE
// ------------------------------------------------------------------
const dB = x => Math.pow(10, x / 20), OLDM = .45 * 6, HITL = -13, AHEAD = .2, MENUISH = { title: 1, lobby: 1, map: 1, cutscene: 1, results: 1, credits: 1 }, ALIAS = { menu: 'title', select: 'lobby', story: 'map', chapters: 'map' };
const OLD = { title: 'menu', menu: 'menu', lobby: 'menu', select: 'menu', map: 'menu', story: 'menu', chapters: 'menu', cutscene: 'menu', credits: 'menu', match: 'match', boss: 'boss', results: 'results' };
const ORDER = Object.keys(RM), chapterOf = r => { if (typeof r === 'number') return clamp(r | 0, 0, 4); const m = /^c([0-4])/.exec(r || ''); if (m) return +m[1]; const i = ORDER.indexOf(r) - ORDER.indexOf('cottage'); return i < 0 ? 0 : Math.floor(i % 50 / 10); };
const LV = { La: .95, Lb: .8, G: .8, l2: .7, l3: .6 }, LP = { La: -.1, Lb: .3, G: .25, l2: .34, l3: -.36 }, STEPS = [-7, -5, -3, 0, 0, 2, 4];
class SSAudio extends ClassicSound {
  constructor(getSettings) {
    super(); this.get = typeof getSettings === 'function' ? getSettings : () => ({});
    this.ctx = null; this.ok = false; this.chicken = false; this.onCaption = null;
    this.songKey = null; this.roomKey = null; this.song = null; this.step = 0; this.next = 0; this.tension = 0; this.lastSfx = {};
    this.sg = null; this.dying = []; this.lift = false; this.paused = false; this.bd = null; this.bedKey = null; this.act = []; this.takes = {}; this.lastTake = {}; this.heartT = 0; this.man = null; this.bin = {}; this.buf = {}; this.grp = {}; this.state = 0; this.mode = '';
    this._onVis = () => this.visible();
    if (typeof document !== 'undefined' && document.addEventListener) { document.addEventListener('visibilitychange', this._onVis); const w = () => { if (this.ctx && this.ctx.state !== 'running' && !this.away()) this.wake(); }; for (const e of ['pointerup', 'touchend', 'keydown']) document.addEventListener(e, w, { passive: true, capture: true }); }
  }
  /** one setting, with its normal value when it was never saved */
  S(k) { let s; try { s = this.get(); } catch (e) { } const v = s ? s[k] : undefined, d = DEF[k]; if (v === undefined || v === null) return d; if (typeof d === 'number') { const n = +v; return Number.isFinite(n) ? n : d; } return v; }
  away() { return typeof document !== 'undefined' && document.hidden && !!this.S('muteHidden'); }
  wake() { const c = this.ctx; if (c && c.resume && c.state !== 'running' && c.state !== 'closed') { try { const p = c.resume(); if (p && p.catch) p.catch(() => { }); } catch (e) { } } }
  visible() { // the player looked away or came back
    if (!this.ok) return; clearInterval(this._bg); this._bg = 0;
    if (document.hidden) { if (this.S('muteHidden')) { try { const p = this.ctx.suspend(); if (p && p.catch) p.catch(() => { }); } catch (e) { } } else this._bg = setInterval(() => this.pump(this.ctx.currentTime + 2.4), 700); } else this.wake();
  }
  init(given) {
    if (this.ctx) { if (this.ctx.state !== 'running' && !this.away()) this.wake(); return; }
    const AC = typeof window !== 'undefined' && (window.AudioContext || window.webkitAudioContext); if (!given && !AC) return;
    try {
      const c = this.ctx = given || new AC(), G = (v = 1) => { const g = c.createGain(); g.gain.value = v; return g; }, F = (t, f, q) => { const b = c.createBiquadFilter(); b.type = t; b.frequency.value = f; if (q) b.Q.value = q; return b; };
      // last stage: tone, loud and quiet, left and right, safety, total volume
      this.master = G(0); this.master.connect(c.destination);
      this.clip = c.createWaveShaper(); const N = 4097, cv = new Float32Array(N); for (let i = 0; i < N; i++) { const x = (i / (N - 1) * 2 - 1) * 2.5, a = Math.abs(x); cv[i] = Math.sign(x) * (a < .58 ? a : .58 + .205 * Math.tanh((a - .58) / .205)); } this.clip.curve = cv; this.clip.oversample = '2x';
      const pre = G(1 / 2.5); pre.connect(this.clip); this.clip.connect(this.master);
      this.lim = c.createDynamicsCompressor(); this.limOut = G(); this.lim.connect(this.limOut); this.limOut.connect(pre); this.lim.knee.value = 0; this.lim.attack.value = .001; this.lim.release.value = .09;
      const sp = c.createChannelSplitter(2), mg = c.createChannelMerger(2); this.mx = [G(), G(0), G(0), G()]; sp.connect(this.mx[0], 0); sp.connect(this.mx[1], 1); sp.connect(this.mx[2], 0); sp.connect(this.mx[3], 1); this.mx[0].connect(mg, 0, 0); this.mx[1].connect(mg, 0, 0); this.mx[2].connect(mg, 0, 1); this.mx[3].connect(mg, 0, 1); mg.connect(this.lim);
      const st = G(); st.channelCount = 2; st.channelCountMode = 'explicit'; st.connect(sp);
      this.dyn = c.createDynamicsCompressor(); this.dynOut = G(); this.dyn.knee.value = 0; this.dyn.connect(this.dynOut); this.dynOut.connect(st);
      this.hi = F('highshelf', 4200); this.lo = F('lowshelf', 150); this.lo.connect(this.hi); this.hi.connect(this.dyn); const mix = this.mix = this.lo;
      // groups
      this.mus = G(0); this.mus.connect(mix); this.sfxG = G(0); this.sfxG.connect(mix); // classic
      this.pauseF = F('lowpass', 20000, .5); this.pauseG = G(); this.pauseF.connect(this.pauseG); this.pauseG.connect(mix); this.duckG = G(); this.duckG.connect(this.pauseF); this.band = G(0); this.band.connect(this.duckG);
      this.weight = F('lowshelf', 135); this.fxG = G(0); this.fxG.connect(this.weight); this.weight.connect(mix); this.stepG = G(0); this.stepG.connect(this.fxG);
      this.warnG = G(0); this.uiG = G(0); this.voiceG = G(0); this.crowdG = G(0); this.ambG = G(0); this.ambP = G(); for (const g of [this.warnG, this.uiG, this.voiceG, this.crowdG]) g.connect(mix); this.ambG.connect(this.ambP); this.ambP.connect(mix);
      this.group = { s: this.fxG, w: this.warnG, u: this.uiG, v: this.voiceG, c: this.crowdG, t: this.stepG };
      // echo
      this.irs = {}; this.rev = c.createConvolver(); this.revG = G(0); this.rev.connect(this.revG); this.revG.connect(mix); this.bandSend = G(0); this.bandSend.connect(this.rev); this.fxSend = G(0); this.fxSend.connect(this.rev); this.echo('room');
      const len = c.sampleRate | 0, b = c.createBuffer(1, len, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1; this.noiseBuf = b;
      this.ok = true; this.next = c.currentTime + .1; this.mute0 = true; this.mode = this.want(); this.menuOn = !!this.S('menuMusic'); if ('onstatechange' in c) c.onstatechange = () => { if (c.state === 'running') this.apply(); };
      if (c.state === 'suspended' && !given) this.wake(); this.apply(); if (this.state === 2) this.arrived(); else this.restart(); if (this.bedKey) { const k = this.bedKey; this.bedKey = null; this.bed(k); }
    } catch (e) { this.ok = false; }
  }
  echo(kind) { // make the ring of a room, a hall or a cave
    if (this.irk === kind) return; const c = this.ctx; let b = this.irs[kind];
    if (!b) { const [len, t60, dull, gap] = { room: [.8, .75, .45, .006], hall: [2.0, 1.9, .5, .018], cave: [2.5, 2.4, .7, .030] }[kind], n = c.sampleRate * len | 0, R = rng(hash(kind)); b = c.createBuffer(2, n, c.sampleRate); for (let ch = 0; ch < 2; ch++) { const d = b.getChannelData(ch); let lp = 0; for (let i = 0; i < n; i++) { const t = i / c.sampleRate, k = Math.min(.96, dull + .4 * t / len); lp = lp * k + (R() * 2 - 1) * (1 - k); d[i] = t < gap ? 0 : lp * Math.pow(10, -3 * t / t60) * Math.min(1, (t - gap) / .004); } for (let e = 0; e < 7; e++) d[(gap * .5 + R() * .05) * c.sampleRate | 0] += (R() - .5) * .5; } this.irs[kind] = b; }
    this.irk = kind; if (!this.mute0 && !this.paused) this.revG.gain.setTargetAtTime(this.ring(), c.currentTime, .1); try { this.rev.buffer = b; } catch (e) { const r = c.createConvolver(); r.buffer = b; r.connect(this.revG); this.bandSend.disconnect(); this.fxSend.disconnect(); this.bandSend.connect(r); this.fxSend.connect(r); this.rev.disconnect(); this.rev = r; }
  }
  ring() { return clamp(this.S('reverb'), 0, 1.5) * REVL * ({ room: 1, hall: .68, cave: .58 }[this.irk] || 1); }
  /** read all settings now */
  apply() {
    if (!this.ok) return; const S = k => this.S(k), t = this.ctx.currentTime, set = (p, v, k = .03) => { if (this.mute0) p.setValueAtTime(v, t); else p.setTargetAtTime(v, t, k); }, at = (k, top = 1) => clamp(S(k), 0, top) / DEF[k];
    set(this.master.gain, S('mute') ? 0 : clamp(S('master'), 0, 1), .02);
    set(this.mus.gain, clamp(S('music'), 0, 1) * OLDM, .05); set(this.sfxG.gain, clamp(S('sfx'), 0, 1) * 3.5, .02); // the old sound was very quiet: turned up to sit beside the new one
    const m = at('music') * 1.25, f = at('sfx') * 1.25; set(this.band.gain, m); set(this.bandSend.gain, m); this.sendV = m; set(this.fxG.gain, f); set(this.fxSend.gain, .5 * f); set(this.warnG.gain, at('warnVol', 1.5) * 1.25); set(this.uiG.gain, at('uiVol') * 1.25); set(this.voiceG.gain, at('voiceVol') * 1.25); set(this.crowdG.gain, at('crowdVol') * 1.25); set(this.stepG.gain, at('stepVol')); set(this.ambG.gain, at('ambVol') * 1.25, .1);
    set(this.revG.gain, this.ring()); set(this.lo.gain, clamp(S('bass'), -1, 1) * 7); set(this.hi.gain, clamp(S('treble'), -1, 1) * 7); set(this.weight.gain, clamp(S('hitBass'), 0, 1) * 9);
    const [th, ra, a, r, up] = { full: [0, 1, .01, .2, 0], tv: [-16, 1.7, .012, .22, 1.2], night: [-34, 4.5, .006, .35, 17] }[S('dynamics')] || [0, 1, .01, .2, 0], fix = (th - th / ra) * .6;
    this.dyn.threshold.setValueAtTime(th, t); this.dyn.ratio.setValueAtTime(ra, t); this.dyn.attack.setValueAtTime(a, t); this.dyn.release.setValueAtTime(r, t); set(this.dynOut.gain, dB(fix + up), .01);
    const L = S('limiter') ? [-3, 20] : [0, 1]; this.lim.threshold.setValueAtTime(L[0], t); this.lim.ratio.setValueAtTime(L[1], t); set(this.limOut.gain, dB((L[0] - L[0] / L[1]) * .6), .01);
    const w = S('mono') ? 0 : clamp(S('width'), 0, 1.5), b = clamp(S('balance'), -1, 1), gl = Math.min(1, 1 - b), gr = Math.min(1, 1 + b), k = w > 1 ? 1 / Math.sqrt((1 + w * w) / 2) : 1; set(this.mx[0].gain, (1 + w) / 2 * gl * k); set(this.mx[1].gain, (1 - w) / 2 * gl * k); set(this.mx[2].gain, (1 - w) / 2 * gr * k); set(this.mx[3].gain, (1 + w) / 2 * gr * k);
    this.mute0 = false; this.pauseSet(); const mm = !!S('menuMusic'); if (this.want() !== this.mode || mm !== this.menuOn) { this.menuOn = mm; if (this.want() !== this.mode || this.quiet || !this.sg || MENUISH[this.sg.id]) this.restart(); }
    if (typeof document !== 'undefined' && !document.hidden && this._bg) { clearInterval(this._bg); this._bg = 0; }
  }
  // ---------------- sound files ----------------
  /** Loads data/snd. base is the game folder ('' or 'https://.../game/') or the data/snd/ folder itself. Never throws. */
  load(base = '', onprogress) {
    if (this.loading) { if (onprogress) this.loading.then(() => onprogress(1)); return this.loading; }
    let u = String(base || ''); if (u && !u.endsWith('/')) u += '/'; if (!/snd\/$/.test(u)) u += 'data/snd/';
    const tell = v => { try { if (onprogress) onprogress(Math.min(1, v)); } catch (e) { } }, get = (n, json, at, share) => new Promise((ok, no) => { const x = new XMLHttpRequest(); x.open('GET', u + n); x.responseType = json ? 'text' : 'arraybuffer'; x.onprogress = e => { if (e.lengthComputable) tell(at + share * e.loaded / e.total); }; x.onload = () => { if ((x.status === 200 || x.status === 0) && x.response && (json || x.response.byteLength)) { tell(at + share); ok(json ? JSON.parse(x.responseText) : new Uint8Array(x.response)); } else no(new Error(n)); }; x.onerror = x.ontimeout = () => no(new Error(n)); x.send(); }), twice = (...a) => get(...a).catch(() => get(...a));
    this.state = 1;
    this.loading = (async () => {
      try {
        const man = await twice('snd.json', 1, 0, .02); this.bin.fx = await twice('fx.bin', 0, .02, .23);
        for (const n in man.f) { const g = n.replace(/\d+$/, ''); (this.grp[g] || (this.grp[g] = [])).push(n); } this.man = man;
        this.bin.ins = await twice('ins.bin', 0, .25, .75); this.state = 2; tell(1); this.arrived(); return true;
      } catch (e) { this.state = 3; tell(1); if (this.ok) this.restart(); return false; }
    })(); return this.loading;
  }
  arrived() { if (!this.ok) return; this.restart(); if (this.bedKey) { const k = this.bedKey; this.bedKey = null; this.bed(k); } }
  unpack(w, e) { // small file -> sound
    const [off, n, sr, st, m, ls, ll, lk] = e, B = this.bin[w], b = this.ctx.createBuffer(1, n, sr), d = b.getChannelData(0);
    if (st < 0) for (let i = 0; i < n; i++) { const v = B[off + i] / 127.5 - 1; d[i] = Math.sign(v) * (Math.pow(256, Math.abs(v)) - 1) / 255; }
    else { let p = 0, ix = st; for (let i = 0; i < n; i++) { const c = i & 1 ? B[off + (i >> 1)] >> 4 : B[off + (i >> 1)] & 15, s = AST[ix]; let q = s >> 3; if (c & 4) q += s; if (c & 2) q += s >> 1; if (c & 1) q += s >> 2; p = c & 8 ? p - q : p + q; p = p > 32767 ? 32767 : p < -32768 ? -32768 : p; ix += AIT[c & 7]; ix = ix < 0 ? 0 : ix > 88 ? 88 : ix; d[i] = p / 32768; } }
    return { b, m, ls: ls / sr, le: (ls + ll) / sr, ll, lk, d: n / sr };
  }
  one(kind, n) { const k = kind + n; if (this.buf[k] !== undefined) return this.buf[k]; const e = this.man && this.man[kind][n]; if (!e || !this.bin[kind === 'f' ? 'fx' : 'ins']) return null; return this.buf[k] = this.unpack(kind === 'f' ? 'fx' : 'ins', e); }
  ins(n) { const k = 'i' + n; if (this.buf[k]) return this.buf[k]; const e = this.man && this.man.i[n]; if (!e || !this.bin.ins) return null; return this.buf[k] = e.map(x => this.unpack('ins', x)); }
  // ---------------- music ----------------
  want() { return this.S('soundtrack') === 'classic' || this.state === 0 || this.state === 3 ? 'old' : 'new'; }
  resolve(key, room) { key = ALIAS[key] || key; if (key === 'boss') return ['boss' + chapterOf(room), null]; if (key === 'match') { room = RM[room] ? room : 'night'; return [themeOf('match', room), room]; } if (RM[key] && !TH[key]) return [themeOf('match', key), key]; return TH[key] ? [key, RM[room] ? room : null] : [null, null]; }
  play(key, room) { room = room === undefined ? null : room; if (key === 'match' && (room === null || typeof room !== 'string')) room = room && room.key || 'night'; if (this.songKey === key && this.roomKey === room) return; this.songKey = key; this.roomKey = room; this.lift = false; if (this.ok) this.restart(); else this.song = SONGS[OLD[key]] || null; }
  restart() { // start the wanted tune again on the wanted soundtrack
    if (!this.ok) return; const m = this.mode = this.want(), t = this.ctx.currentTime; this.endSong(this.sg && this.sg.once ? .05 : .5); this.song = null; if (!this.songKey) return;
    const [id, room] = this.resolve(this.songKey, this.roomKey); this.quiet = (id ? MENUISH[id] : OLD[this.songKey] !== 'match') && !this.S('menuMusic'); if (this.quiet) return;
    if (m === 'old') { this.song = SONGS[OLD[this.songKey] || (id && /^boss/.test(id) ? 'boss' : id && !MENUISH[id] ? 'match' : 'menu')] || null; this.step = 0; this.next = t + .08; return; }
    if (this.state === 2 && id) this.sg = this.newSong(id, room, t + (this.dying.length ? .35 : .08), 0);
  }
  newSong(id, room, t, shift) {
    const c = this.ctx, sc = compose(id, room), G = v => { const g = c.createGain(); g.gain.value = v; return g; }, tr = TRIM[id] || [0, 0, 0, 0], rt = room && RTRIM[room] || 0, L = this.level(sc.id, 0);
    const out = G(1), send = G(1), bus = [0, 1, 2, 3, 4].map(k => { const g = G(this.on(k, L)); g.connect(out); const s = G(this.on(k, L)); s.connect(send); return [g, s]; }); out.connect(this.band); send.connect(this.bandSend); out.gain.value = send.gain.value = dB(tr[L] + rt); this.echo(sc.rv);
    return { sc, out, send, bus, L, pL: L, tr, rt, bar: 0, barT: t, i: 0, began: false, strips: {}, shift, k: shift, once: sc.once, R: rng(Date.now() & 0xffffff), spb: 60 / sc.bpm, lift: false, id, room };
  }
  on(k, L) { return k === 4 ? (L === 0 ? 1 : 0) : k <= L ? 1 : 0; }
  level(id, now) { if (TH[id].lv !== undefined) return TH[id].lv; if (this.force !== undefined) return this.force; if (!this.S('musicLayers')) return 1; if (this.lift) return 3; const h = now === undefined ? 0 : .04, t = this.tension; if (t < .3 - (now > 0 ? h : 0)) return 0; return t < .62 - (now > 1 ? h : 0) ? 1 : 2; }
  endSong(f = .5) { const s = this.sg; this.sg = null; if (!s) return; const t = this.ctx.currentTime; for (const g of [s.out, s.send]) { g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(0, t, f / 4); } s.dead = t + f + .3; this.dying.push(s); }
  strip(s, name, part, l) { // one player's place on the stage
    const key = part + name + l; let p = s.strips[key]; if (p) return p; const c = this.ctx, g = c.createGain(); let v, pan, snd;
    if (part === 'd') { const d = DR[name] || [.5, 0]; v = d[0] * .85; pan = d[1]; snd = /kick|boom|dum/.test(name) ? .02 : /snare|clap|rim|tom|pot|lid|glass|ice|tri|wood|clave|spoon/.test(name) ? .16 : .08; }
    else { const I = IN[name], q = part[0] === 'p' ? part_(s.sc.id, +part.slice(1)) : null; v = I.v * (q ? q.v * (q.t === 'b' ? 1 : 1.2) : LV[part] || .7); pan = q ? q.pan || 0 : LP[part] || 0; snd = I.s; }
    g.gain.value = v; let o = g; if (pan && c.createStereoPanner) { const w = c.createStereoPanner(); w.pan.value = clamp(pan * 1.7, -.85, .85); g.connect(w); o = w; } o.connect(s.bus[l][0]); const z = c.createGain(); z.gain.value = snd; o.connect(z); z.connect(s.bus[l][1]); return s.strips[key] = g;
  }
  startBar(s) {
    const t = s.barT, L = this.level(s.id, s.L), up = !!(this.lift && this.S('musicRush') && this.S('musicLayers') && TH[s.id].lv === undefined); s.spb = 60 / (s.sc.bpm * (up ? 1.09 : 1)); s.k = s.shift + (up ? 2 : 0); s.pL = s.L;
    if (L !== s.L) { const bar = s.sc.m * s.spb; for (let k = 0; k < 5; k++) { const a = this.on(k, s.L), b = this.on(k, L); if (a !== b) for (const g of s.bus[k]) { g.gain.setValueAtTime(a, t); g.gain.linearRampToValueAtTime(b, t + (b ? .06 : bar * .6)); } } for (const g of [s.out, s.send]) { g.gain.setValueAtTime(dB(s.tr[s.L] + s.rt), t); g.gain.linearRampToValueAtTime(dB(s.tr[L] + s.rt), t + .3); } s.L = L; }
    s.began = true;
  }
  songPump(s, until) {
    const now = this.ctx.currentTime; if (s.barT + (s.sc.bars[s.bar] ? (s.sc.bars[s.bar].ev[s.i] || [s.sc.m])[0] : 0) * s.spb < now - .5) { s.barT = now + .06 - ((s.sc.bars[s.bar].ev[s.i] || [0])[0]) * s.spb; } // came back after a long stop
    for (let guard = 0; guard < 20000; guard++) {
      if (!s.began) { if (s.barT >= until) return; this.startBar(s); }
      const B = s.sc.bars[s.bar], top = Math.max(s.L, s.pL);
      while (s.i < B.ev.length) { const e = B.ev[s.i], t = s.barT + e[0] * s.spb; if (t >= until) return; s.i++; const l = e[5]; if (l === 4 ? Math.min(s.L, s.pL) > 0 : l > top) continue; try { this.noteOn(s, e, t); } catch (er) { } }
      s.barT += s.sc.m * s.spb; s.i = 0; s.began = false; s.bar++; if (s.bar >= s.sc.bars.length) { if (s.once) { s.done = s.barT; this.sg = null; s.dead = s.barT + 2.5; this.dying.push(s); return; } s.bar = 0; }
    }
  }
  noteOn(s, e, t) {
    const c = this.ctx, R = s.R, [, i, n, d, v, l, part, st] = e; t = Math.max(c.currentTime, t + (R() - .5) * (part === 'd' ? .005 : .010));
    const g = c.createGain(), b = c.createBufferSource(), dest = this.strip(s, i, part, l), vel = v * (1 + (R() - .5) * .14);
    if (part === 'd') { const k = this.one('k', i); if (!k) return; b.buffer = k.b; b.playbackRate.value = 1 + (R() - .5) * .04; g.gain.value = vel * dB(-17 - k.lk) * 1; b.connect(g); g.connect(dest); b.start(t); return; }
    const I = IN[i], z = this.ins(i); if (!z) return; const m = n + s.k; let q = z[0]; for (const x of z) if (Math.abs(x.m - m) < Math.abs(q.m - m)) q = x;
    if (st && I.st) t += st * I.st; const a = Math.pow(vel, 1.25) * dB(-20 - q.lk), len = d * s.spb, G = g.gain; b.buffer = q.b; b.playbackRate.value = Math.pow(2, (m - q.m) / 12);
    if (q.ll) { b.loop = true; b.loopStart = q.ls; b.loopEnd = q.le; const at = /strings|choir|pad|glass/.test(i) ? Math.min(.12, len * .3) : .012, h = Math.max(at + .005, len - .02); G.setValueAtTime(.0001, t); G.linearRampToValueAtTime(a * (len > .5 ? .88 : 1), t + at); if (len > .5) G.linearRampToValueAtTime(a, t + len * .55); G.setValueAtTime(a * .97, t + h); G.setTargetAtTime(0, t + h, I.r); b.start(t); b.stop(t + h + I.r * 6); }
    else { G.setValueAtTime(a, t); if (len < q.d / b.playbackRate.value) { G.setValueAtTime(a, t + len); G.setTargetAtTime(0, t + len, I.r); } b.start(t); b.stop(t + Math.min(len + I.r * 6, q.d / b.playbackRate.value + .05)); }
    b.connect(g); g.connect(dest);
  }
  setTension(t) { this.tension = clamp(fin(t), 0, 1); }
  /** true when someone is nearly out, or in the last 20 seconds. why: 'health' (heartbeat too) or 'time' (only the music lifts) */
  setDanger(on, why = 'health') { this.lift = !!on; this.near = !!on && why !== 'time'; if (!on) this.heartT = 0; }
  jingle(kind) {
    if (!this.ok) return; const win = kind === 'victory'; if (this.want() === 'old' || this.state !== 2) { this.endSong(.2); this.mode = this.want(); this.jingleClassic(kind); return; }
    let k = this.sg ? ((this.sg.sc.key + this.sg.k) % 12 + 12) % 12 : 0; if (k > 6) k -= 12; this.endSong(.15); this.songKey = null; this.roomKey = null; this.song = null; this.lift = this.near = false; this.sg = this.newSong(win ? 'victory' : 'defeat', null, this.ctx.currentTime + .12, k); for (const g of [this.sg.out, this.sg.send]) g.gain.value = dB(this.sg.tr[this.sg.L]);
  }
  duck(deep = 1, hold = .9) { if (!this.ok) return; const t = this.ctx.currentTime, d = 1 - clamp(this.S('duckAmt'), 0, 1) * deep * .92; for (const [p, v] of [[this.duckG.gain, 1], [this.bandSend.gain, this.sendV || 1]]) { p.cancelScheduledValues(t); p.setTargetAtTime(v * d, t, .05); p.setTargetAtTime(v, t + hold, .3); } const g = this.mus.gain, m = clamp(this.S('music'), 0, 1) * OLDM; g.cancelScheduledValues(t); g.setTargetAtTime(m * d, t, .05); g.setTargetAtTime(m, t + hold, .3); }
  pause(on) { this.paused = !!on; this.pauseSet(); }
  pauseSet() { if (!this.ok) return; const t = this.ctx.currentTime, k = this.S('pauseMusic'), p = this.paused; this.pauseF.frequency.setTargetAtTime(p && k === 'soft' ? 480 : 20000, t, .12); this.pauseG.gain.setTargetAtTime(p ? k === 'off' ? 0 : k === 'soft' ? .7 : 1 : 1, t, .1); this.revG.gain.setTargetAtTime(p && k !== 'full' ? 0 : this.ring(), t, .1); this.ambP.gain.setTargetAtTime(p ? .45 : 1, t, .15); }
  // ---------------- effects ----------------
  free(pri, name) { // keep the number of sounds sane: the least important one goes first
    const t = this.ctx.currentTime; this.act = this.act.filter(a => a.end > t); const same = this.act.filter(a => a.n === name); let k = null; if (same.length >= 4) k = same[0]; else if (this.act.length >= 26) { k = this.act.reduce((a, b) => b.pri < a.pri ? b : a); if (k.pri > pri) return false; }
    if (k) { try { k.g.gain.cancelScheduledValues(t); k.g.gain.setTargetAtTime(0, t, .012); k.s.stop(t + .08); } catch (e) { } this.act.splice(this.act.indexOf(k), 1); } return true;
  }
  shot(q, o) { // one sample into one group
    const c = this.ctx, t = Math.max(c.currentTime, o.t || 0), b = c.createBufferSource(), g = c.createGain(); b.buffer = q.b; b.playbackRate.value = o.rate || 1; g.gain.value = o.g; b.connect(g); let e = g; if (o.x && c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = clamp(o.x, -1, 1); g.connect(p); e = p; } e.connect(o.to); if (o.echo) { const z = c.createGain(); z.gain.value = o.echo; e.connect(z); z.connect(this.fxSend); } b.start(t); return { s: b, g, end: t + q.d / (o.rate || 1) };
  }
  sfx(n, o) {
    if (!this.ok) return; const now = this.ctx.currentTime; if (this.lastSfx[n] && now - this.lastSfx[n] < .03 && !(o && o.force)) return; this.lastSfx[n] = now; if (n === 'squeak' && this.chicken) n = 'squawk'; const F = FX[n]; o = o || {};
    if (F && F[5] && this.onCaption && this.S('soundCaptions')) { try { this.onCaption(F[5], o.x || 0, n); } catch (e) { } }
    const list = this.grp[n]; if (!F || !list || this.S('fxStyle') === 'classic') { const f = FALL[n]; if (f === 0) return; if (f || !F || !(n in FALL)) this.sfxClassic(f || n); return; }
    if (!this.free(F[1], n)) return; const vary = this.S('sfxVary'); let k = 0; if (vary && list.length > 1) { do k = Math.random() * list.length | 0; while (k === this.lastTake[n]); this.lastTake[n] = k; }
    const q = this.one('f', list[k]); if (!q) return; let r = (o.rate || 1) * (vary ? 1 + (Math.random() - .5) * 2 * F[3] : 1); if (KEYED[n] && this.sg) { let s = ((this.sg.sc.key + this.sg.k) % 12 + 12) % 12; if (s > 6) s -= 12; r *= Math.pow(2, s / 12); }
    const a = this.shot(q, { g: dB(Math.min(4, HITL + F[0] - q.lk)) * (o.vol === undefined ? 1 : Math.max(0, +o.vol || 0)), rate: clamp(r, .25, 4), x: this.S('spatial') ? o.x : 0, to: this.group[F[2]], echo: F[2] === 'u' ? 0 : .12 }); a.n = n; a.pri = F[1]; this.act.push(a);
    if (n === 'ko') this.duck(.75, .8); else if (n === 'warn' || n === 'siren' || n === 'go') this.duck(.4, .45);
  }
  /** little toy talk: n sounds, base is how high */
  voice(n, base = 1) {
    if (!this.ok || (n === 1 && base === 1 && !this.S('narrBeeps'))) return; const L = this.grp[this.chicken ? 'bawk' : 'babble'], t = this.ctx.currentTime; n = clamp(n | 0, 0, 12);
    if (!L || this.S('fxStyle') === 'classic') { for (let i = 0; i < n; i++) { const f = midi(72 + PENTA[Math.floor(Math.random() * 5)] + (Math.random() < .3 ? 12 : 0)) * base; this.tone(this.chicken ? f * .6 : f, .055, { type: this.chicken ? 'sawtooth' : 'square', vol: .035, delay: i * .065 }); } return; }
    for (let i = 0; i < n; i++) { if (!this.free(3, 'voice')) return; let k; do k = Math.random() * L.length | 0; while (k === this.lastTake.v); this.lastTake.v = k; const q = this.one('f', L[k]), a = this.shot(q, { t: t + i * .088, g: dB(HITL - 11 - q.lk), rate: clamp(base * Math.pow(2, (STEPS[Math.random() * 7 | 0]) / 12), .3, 3), to: this.voiceG, echo: .06 }); a.n = 'voice'; a.pri = 3; this.act.push(a); }
  }
  // ---------------- sounds of the room ----------------
  /** background of a room, 'menu', or null for none */
  bed(room) {
    if (room && typeof room === 'object') room = room.key; room = room || null; if (room === this.bedKey) return; this.bedKey = room; if (!this.ok) return; const c = this.ctx, t = c.currentTime;
    if (this.bd) { const b = this.bd; this.bd = null; b.g.gain.cancelScheduledValues(t); b.g.gain.setTargetAtTime(0, t, .3); for (const s of b.src) try { s.stop(t + 1.8); } catch (e) { } this.dying.push({ out: b.g, dead: t + 2 }); }
    if (!room) return; const rec = String(room).startsWith('bed:') ? room.slice(4) : null, list = rec ? [rec] : RM[room] ? RM[room].split('|')[1].trim().split('+') : BD[room] ? [room] : null; if (!list) return;
    const R = rng(hash(room)), G = c.createGain(), src = [], ev = [], tk = []; G.gain.value = 0; G.gain.setTargetAtTime(dB(BTRIM[room] || 0), t, .5); G.connect(this.ambG);
    if (!this.nb) { this.nb = c.createBuffer(2, c.sampleRate * 3 | 0, c.sampleRate); for (let k = 0; k < 2; k++) { const d = this.nb.getChannelData(k); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } }
    const lfo = (p, base, rate, dep) => { p.value = base * (1 - dep / 2); const o = c.createOscillator(), g = c.createGain(); o.frequency.value = rate * (.85 + R() * .3); g.gain.value = base * dep / 2; o.connect(g); g.connect(p); o.start(t); src.push(o); };
    list.forEach((k, li) => { const B = BD[k]; if (!B) return; const w = li ? .8 : 1;
      for (const [ty, f, q, v, r, d] of B.n || []) { const s = c.createBufferSource(), b = c.createBiquadFilter(), g = c.createGain(); s.buffer = this.nb; s.loop = true; b.type = ty; b.frequency.value = f * (.88 + R() * .24); b.Q.value = q; s.connect(b); b.connect(g); g.connect(G); lfo(g.gain, v * w * .42 * (.85 + R() * .3), r, d); s.start(t, R() * 2.5); src.push(s); }
      for (const [f, v, h] of B.h || []) { const s = c.createOscillator(), g = c.createGain(), re = new Float32Array(h + 2), im = new Float32Array(h + 2); for (let i = 1; i <= h; i++) im[i] = 1 / i; s.setPeriodicWave(c.createPeriodicWave(re, im)); s.frequency.value = f * (.96 + R() * .08); s.connect(g); g.connect(G); lfo(g.gain, v * w * .6, .13, .25); s.start(t); src.push(s); }
      for (const [n, v, r] of B.l || []) { const q = this.one('f', n); if (!q) continue; const s = c.createBufferSource(), g = c.createGain(); s.buffer = q.b; s.loop = true; s.loopStart = q.ls; s.loopEnd = q.le; s.playbackRate.value = r * (.96 + R() * .08); g.gain.value = v * w * dB(-14 - q.lk); s.connect(g); g.connect(G); s.start(t, R() * q.d * .8); src.push(s); }
      for (const [e, n, v] of B.t || []) tk.push({ e, n, v, i: 0, at: t + .3 + R() * e }); for (const e of B.e || []) ev.push({ e, w, at: t + .4 + R() * e[2] * .7 }); });
    this.bd = { g: G, src, ev, tk, room };
  }
  small(n, v, r, t, to) { let q; if (n[1] === ':') q = this.one('k', n.slice(2)); else { const L = this.grp[n]; q = L ? this.one('f', L[Math.random() * L.length | 0]) : this.one('f', n); } if (q) this.shot(q, { t, g: v * dB(Math.min(3, -10 - q.lk)), rate: r, x: Math.random() * 1.5 - .75, to }); }
  bedPump(until) {
    const b = this.bd, now = this.ctx.currentTime; if (!b || !this.man) return;
    for (const k of b.tk) { if (k.at < now - .5) k.at = now + .05; while (k.at < until) { this.small(k.n[k.i++ % k.n.length], k.v, 1, k.at, b.g); k.at += k.e; } }
    for (const k of b.ev) { const [n, a, z, v, r0, r1] = k.e; if (k.at < now - .5) k.at = now + Math.random() * a; while (k.at < until) { this.small(n, v * k.w * (.7 + Math.random() * .5), r0 + Math.random() * (r1 - r0), k.at, b.g); k.at += a + Math.random() * (z - a); } }
  }
  // ---------------- every frame ----------------
  pump(until) { if (this.sg) this.songPump(this.sg, until); if (this.song) this.updateClassic(until - this.ctx.currentTime); this.bedPump(until); }
  update() {
    if (!this.ok) return; const c = this.ctx, t = c.currentTime; if (c.state && c.state !== 'running') return; this.pump(t + AHEAD);
    if (this.dying.length && this.dying[0].dead < t) { for (const s of this.dying.filter(s => s.dead < t)) for (const g of [s.out, s.send]) if (g) try { g.disconnect(); } catch (e) { } this.dying = this.dying.filter(s => s.dead >= t); }
    if (this.near && !this.paused && this.songKey && !MENUISH[ALIAS[this.songKey] || this.songKey] && this.S('heartbeat') && t > this.heartT) { this.heartT = t + .92; this.sfx('heart'); }
  }
  /** For the sound test screen: a track key, 'room:cave', an effect name or 'bed:storm'. test(null) goes back to what was playing. */
  test(name) {
    if (!name) { const s = this.saved; this.saved = null; this.force = undefined; if (s) { this.songKey = null; this.endSong(.2); this.song = null; if (s[0]) this.play(s[0], s[1]); this.bed(s[2]); } return true; }
    if (FX[name]) { this.sfx(name, { force: 1 }); return true; } if (!this.saved) this.saved = [this.songKey, this.roomKey, this.bedKey];
    if (name.startsWith('bed:')) { this.endSong(.3); this.song = null; this.songKey = null; this.bed(BD[name.slice(4)] ? name : name.slice(4)); return true; }
    if (name === 'victory' || name === 'defeat') { this.jingle(name); return true; } if (name.startsWith('room:')) { this.force = 1; this.songKey = null; this.play('match', name.slice(5)); return true; }
    if (!TH[name]) return false; this.force = /^boss/.test(name) ? 2 : 1; this.songKey = null; this.play(name); return true;
  }
}
const part_ = (id, i) => part(TH[id].p[i]);
const AIT = [-1, -1, -1, -1, 2, 4, 6, 8], AST = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767];
SSAudio.TRACKS = Object.entries(TH).map(([key, t]) => ({ key, name: t.n, family: t.f }));
SSAudio.EFFECTS = Object.entries(FX).map(([name, f]) => ({ name, desc: f[4], group: { s: 'Fight', w: 'Danger', u: 'Menus', v: 'Voices', c: 'Crowd', t: 'Steps' }[f[2]], caption: f[5] }));
SSAudio.BEDS = Object.keys(BNAME).map(k => ({ key: 'bed:' + k, name: BNAME[k] }));
SSAudio.SETTINGS = SETTINGS; SSAudio.ROOMS = Object.fromEntries(ORDER.map(r => [r, { theme: roomSpec(r).fam, bed: RM[r].split('|')[1].trim() }]));
SSAudio.parts = { IN, TH, RM, BD, FX, compose, themeOf };
window.SSAudio = SSAudio;
})();
