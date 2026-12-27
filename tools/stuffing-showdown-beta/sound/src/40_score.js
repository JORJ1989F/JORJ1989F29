// ------------------------------------------------------------------
// 6. FROM WRITTEN TUNE TO PLAYED NOTES
// ------------------------------------------------------------------
const PC = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 };
const QU = { '': [0, 4, 7], m: [0, 3, 7], 7: [0, 4, 7, 10], m7: [0, 3, 7, 10], M7: [0, 4, 7, 11], 6: [0, 4, 7, 9], m6: [0, 3, 7, 9], dim: [0, 3, 6], dim7: [0, 3, 6, 9], m7b5: [0, 3, 6, 10], sus4: [0, 5, 7], aug: [0, 4, 8] };
const SCALES = { major: [0, 2, 4, 5, 7, 9, 11], minor: [0, 2, 3, 5, 7, 8, 10], hmin: [0, 2, 3, 5, 7, 8, 11], dorian: [0, 2, 3, 5, 7, 9, 10], mixo: [0, 2, 4, 5, 7, 9, 10], hijaz: [0, 1, 4, 5, 7, 8, 10] };
const VEL = { X: 1, x: .82, o: .55, g: .32 };
const rng = seed => { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const hash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; };
const _ch = {};
function chord(s) { // 'Am7/E' -> { r: root, q: notes above the root, b: bass note }
  if (_ch[s]) return _ch[s]; const m = /^([A-G])(#?)([^/]*)(?:\/([A-G])(#?))?$/.exec(s); if (!m || !QU[m[3]]) throw new Error('chord ' + s);
  const r = (PC[m[1].toLowerCase()] + (m[2] ? 1 : 0)) % 12; return _ch[s] = { r, q: QU[m[3]], b: m[4] ? (PC[m[4].toLowerCase()] + (m[5] ? 1 : 0)) % 12 : r };
}
function tune(s, m) { // one line of music -> bars of [beat, length, note]
  return s.split('|').map(bar => {
    const tk = bar.trim().split(/\s+/), n = tk.length, u = m / n, out = []; let last = null;
    tk.forEach((k, i) => {
      if (k === '-') { if (last) last[1] += u; else out.push(last = [i * u, u, null]); return; } if (k === '.') { last = null; return; }
      const q = /^([a-g])(#?)('*|,*)$/.exec(k); if (!q) throw new Error('note ' + k); let v = 72 + PC[q[1]] + (q[2] ? 1 : 0); v += q[3][0] === ',' ? -12 * q[3].length : 12 * q[3].length; out.push(last = [i * u, u, v]);
    });
    out.n = n; return out;
  });
}
function voicing(ch, mid, prev) { // chord notes close to the last chord, so hands move little
  let best = null, bs = 1e9; const pcs = ch.q.map(x => (x + ch.r) % 12).sort((a, b) => a - b);
  for (let i = 0; i < pcs.length; i++) for (const o of [-12, 0]) { let n = pcs[i] + Math.floor(mid / 12) * 12 + o; const v = [n]; for (let j = 1; j < pcs.length; j++) { let p = pcs[(i + j) % pcs.length]; while (p <= v[j - 1] % 12 && false); let q = v[j - 1] + ((p - v[j - 1]) % 12 + 12) % 12; v.push(q === v[j - 1] ? q + 12 : q); } const av = v.reduce((a, b) => a + b, 0) / v.length; let s = Math.abs(av - mid) * 1.2; if (prev) s += Math.abs(av - prev) * .8; if (s < bs) { bs = s; best = v; } }
  return best;
}
const _part = {};
function part(s) { if (_part[s]) return _part[s]; const k = s.trim().split(/\s+/), o = { i: k[0], t: k[1], p: k[2], v: .5, l: 0 }; for (const e of k.slice(3)) { const q = e.split('='); o[q[0]] = q[0] === 's' ? q[1] : +q[1]; } return _part[s] = o; }
const themeOf = (key, room) => key === 'match' ? (RM[room] || RM.night).split(' ')[0] : key;
function roomSpec(room) { const r = RM[room]; if (!r) return null; const k = r.split('|')[0].trim().split(/\s+/); return { fam: k[0], key: +k[1], tempo: +k[2], ld: k[3].split(','), rot: +k[4], sub: k[5], swap: k[6] ? Object.fromEntries(k[6].split(',').map(x => x.split(':'))) : {} }; }
/** Writes out a whole piece. Returns { bpm, m, key, bars: [{ n: [[beat, player, note, length, loudness, level, part]] , head }] } */
function compose(id, room) {
  const th = TH[id], rs = roomSpec(room), use = rs && rs.fam === id ? rs : null, R = rng(hash(id + (use ? room : ''))), m = th.m, key = th.key + (use ? use.key : 0), bpm = th.bpm * (use ? use.tempo : 1);
  const ld = use ? use.ld : th.ld, sub = SUBS[use ? use.sub : '-'], swap = use ? use.swap : {}, kit = KIT[th.kit], sc = SCALES[th.sc].map(x => (x + PC[th.t.toLowerCase()]) % 12), sw = th.sw || 0;
  let form = th.form; if (use && use.rot) { const i = use.rot % form.length; form = form.slice(i) + form.slice(0, i); }
  const warp = b => { if (!sw) return b; const f = b - Math.floor(b), i = Math.floor(b); return i + (f < .5 ? f * 2 * sw : sw + (f - .5) * 2 * (1 - sw)); }; // swing
  const inSc = n => sc.includes(((n % 12) + 12) % 12), bars = [], cnt = {}, S = {}; for (const L of 'ABC') if (th[L]) S[L] = { c: th[L][0].split(/\s+/).map(b => b.split(',').map(chord)), t: tune(th[L][1], m) };
  const all = []; [...form].forEach((L, si) => S[L].c.forEach((c, bi) => all.push({ L, si, bi, nb: S[L].c.length, c, t: S[L].t[bi] }))); const N = all.length, prev = {}; let guide = 0;
  const parts = th.p.map(part).map((p, pi) => ({ ...p, i: swap[p.i] || p.i, id: pi })), secs = [...form].map((L, si) => { // who leads in this section
    const p = cnt[L] = (cnt[L] ?? -1) + 1, off = { A: 0, B: 1, C: 2 }[L], a = ld[(p + off) % ld.length], b = ld[(p + off + 1) % ld.length], mode = (p + (L === 'C' ? 1 : 0)) % 4;
    const fit = (ins, extra = 0) => { const I = IN[ins], ns = [].concat(...S[L].t).filter(n => n[2] != null).map(n => n[2] + key), av = ns.reduce((x, y) => x + y, 0) / ns.length, hi = Math.max(...ns), lo = Math.min(...ns); let o = Math.round((I.c + extra - av) / 12) * 12; while (hi + o > I.hi + 2) o -= 12; while (lo + o < I.lo - 3 && hi + o + 12 <= I.hi + 3) o += 12; return o; };
    return { a, b, mode, fa: fit(a), fb: fit(b), p, g: a === 'glock' || a === 'whistle' ? 'celesta' : 'glock', fg: fit(a === 'glock' || a === 'whistle' ? 'celesta' : 'glock') };
  });
  all.forEach((B, x) => {
    const ev = [], sec = secs[B.si], nx = all[(x + 1) % N], cs = B.c, cAt = b => cs[Math.min(cs.length - 1, Math.floor(b / m * cs.length + 1e-6))], nxr = nx.c[0].b, last = B.bi === B.nb - 1, fill = last ? kit.f[(B.si + (use ? use.rot : 0)) % kit.f.length] : null;
    const add = (b, i, n, d, v, l, pt) => ev.push([warp(b), i, n, Math.max(.05, warp(b + d) - warp(b)), v, l, pt]);
    // drums
    const drum = (i, p, l, cut, tr) => { const n = p.length; for (let s = 0; s < n; s++) { const v = VEL[p[s]]; if (!v || (cut && s >= n / 2)) continue; const b = s / n * m, tri = sw && n % 3 === 0; const e = [tri ? b : warp(b), sub[i] || i, 0, 0, v * (s % (n / Math.round(m) || 1) ? .86 : 1), l, 'd']; ev.push(e); } };
    for (const q of kit.d) { const [i, p, l] = q.trim().split(/\s+/); if (+l > 4) continue; drum(i, p, +l, fill && +l >= 1 && !/ride|hat|shaker|kick/.test(i)); }
    if (fill) for (const q of fill) { const [i, p] = q.split(/\s+/); drum(i, p, 1); }
    if (B.bi === 0 && B.si && !/tea|soft|hush|bossa|creep/.test(th.kit)) ev.push([0, B.si % 2 ? 'splash' : 'crash', 0, 0, .7, 1, 'd']);
    // band
    for (const P of parts) {
      if (P.s && !P.s.includes(B.L)) continue; const I = IN[P.i], pn = 'p' + P.id, pt = P.p, n = pt.length, lv = P.x ? 4 : P.l, tri = sw && n % 3 === 0, at = tri ? b => b : warp;
      const put = (b, nn, d, v) => ev.push([at(b), P.i, nn, Math.max(.05, at(b + d) - at(b)), v, lv, pn]);
      if (P.t === 'b') {
        const low = I.lo, bn = (c, iv) => { let q = low + (((c.b + key + (iv || 0) - low) % 12) + 12) % 12; if (P.i !== 'timpani' && q - low > 9 && iv) q -= 12; if (q < low) q += 12; return q; };
        if (pt === 'walk') {
          const nn = []; for (let k = 0; k < m; k++) { const c = cAt(k), c0 = k && cAt(k - 1) === c; let q; if (!c0) q = bn(c); else if (k === m - 1) { q = bn({ b: nxr }) + (R() < .5 ? 1 : -1); } else { const o = c.q[R() < .5 ? 1 : 2]; q = bn(c, o); if (Math.abs(q - nn[k - 1]) > 7) q = q > nn[k - 1] ? Math.max(low, q - 12) : q + 12; if (q === nn[k - 1]) q = bn(c, c.q[c.q.length - 1]); } nn.push(q); put(k, q, .92, k % 2 ? .78 : .86); if (R() < .12 && k < m - 1) ev.push([k + (sw || .5), P.i, q, .25, .5, lv, pn]); }
        } else for (let s = 0; s < n; s++) { const k = pt[s]; if (k === '.' || k === '-') continue; let e = s + 1; while (e < n && pt[e] === '-') e++; const b = s / n * m, c = cAt(b), q = k === 'R' ? bn(c) : k === '5' ? bn(c, c.q[2] === 6 ? 6 : c.q[2]) : k === '3' ? bn(c, c.q[1]) : k === '8' ? bn(c) + 12 : k === 'a' ? bn({ b: nxr }) + (R() < .6 ? -1 : 1) : bn(c); put(b, q, (e - s) / n * m * (e - s > 1 ? 1 : .88), s === 0 ? .9 : .78); }
      } else if (P.t === 'c' || P.t === 'p') {
        const mid = Math.max(I.lo + 7, Math.min(I.hi - 7, P.i === 'strings' || P.i === 'choir' || P.i === 'pad' || P.i === 'organ' ? 62 : P.i === 'brass' ? 60 : P.i === 'glass' ? 70 : I.c - 3)) + (P.o || 0) * 12;
        const hitC = (b, d, v, c) => { const vo = prev[pn + (c.r + c.q.join())] || (prev[pn + (c.r + c.q.join())] = voicing({ r: (c.r + key + 120) % 12, q: c.q }, mid, prev[pn])); prev[pn] = vo.reduce((p, q) => p + q, 0) / vo.length; vo.forEach((q, i) => ev.push([at(b), P.i, q, Math.max(.05, at(b + d) - at(b)), v * (vo.length > 3 ? .9 : 1), lv, pn, i])); };
        if (P.t === 'p' && pt === 'x') { cs.forEach((c, i) => hitC(i * m / cs.length, m / cs.length * 1.02, .7, c)); }
        else for (let s = 0; s < n; s++) { const v = VEL[pt[s]]; if (!v) continue; let e = s + 1; while (e < n && pt[e] === '-') e++; const b = s / n * m; hitC(b, (e - s) / n * m * (e - s > 1 ? .98 : .6), v, cAt(b)); }
      } else if (P.t === 'a') {
        const mid = Math.max(I.lo + 6, I.c - 7) + (P.o || 0) * 12; for (let s = 0; s < n; s++) { const k = +pt[s]; if (!(k >= 0)) continue; let e = s + 1; while (e < n && (pt[e] === '-')) e++; const b = s / n * m, c = cAt(b), kk = pn + (c.r + c.q.join()), vo = prev[kk] || (prev[kk] = voicing({ r: (c.r + key + 120) % 12, q: c.q }, mid, null)); let q = vo[k % vo.length] + 12 * Math.floor(k / vo.length); while (q > I.hi) q -= 12; put(b, q, Math.max(.5, (e - s) / n * m * 1.6), s % 4 ? .68 : .84); }
      }
    }
    // the tune, and a second player who answers, joins in harmony or doubles
    const T = B.t, lead = (i, f, v, l, tr) => { for (const nt of T) { if (nt[2] == null) continue; let q = tr ? tr(nt[2] + key) : nt[2] + key; while (q + f > IN[i].hi + 4) q -= 12; while (q + f < IN[i].lo - 5) q += 12; const b = nt[0], acc = Math.abs(b - Math.round(b)) < .01 ? .92 : .8; let g = b;
      if (i === sec.a && sec.p && nt[1] >= 1 && R() < .22 && !/organ|choir|strings|glass/.test(i)) { let s = q - 1; if (!inSc(s - key)) s--; add(Math.max(0, b - .001), i, s + f, .1, .5, l, l ? 'l' + l : i === sec.a ? 'La' : 'Lb'); g = b + .11; }
      ev.push([warp(g), i, q + f, Math.max(.06, (warp(b + nt[1]) - warp(g)) * (IN[i].h ? .96 : 1)), v * acc * (1 + .06 * Math.sin(Math.PI * B.bi / B.nb)), l, l ? 'l' + l : i === sec.a ? 'La' : 'Lb', 0, 1]); } };
    const below = q => { const c = cs[0]; for (let d = 3; d <= 9; d++) { const pc = (((q - d - key) % 12) + 12) % 12; if (c.q.some(z => (z + c.r) % 12 === pc)) return q - d; } return q - 4; };
    lead(sec.a, sec.fa, 1, 0);
    if (sec.mode === 2) lead(sec.b, sec.fa - (sec.fa + 72 + key - 6 < IN[sec.b].lo ? -12 : 0) + (IN[sec.b].c > IN[sec.a].c + 8 ? 12 : 0), .55, 0, below); else if (sec.mode === 3) lead(sec.b, sec.fb, .55, 0); else lead(sec.b, sec.fb, .5, 2, sec.mode === 0 ? below : null);
    if (sec.mode === 1 || sec.mode === 3) { // slow answering line through the middle of the chords
      const i = sec.mode === 1 ? sec.b : 'strings', I = IN[i], k = m >= 4 ? 2 : 1, mid = Math.min(I.c, 67); for (let j = 0; j < k; j++) { const b = j * m / k + (B.bi % 2 && m >= 4 ? .5 * (j ? 1 : 0) : 0), c = cAt(b), op = [c.q[1], c.q[c.q.length - 1], c.q[2]].map(z => { let q = c.r + key + z; const g = guide || mid; while (q < g - 6) q += 12; while (q > g + 6) q -= 12; return q; }).filter(q => q !== guide).sort((a, z) => Math.abs(a - (guide || mid)) + Math.abs(a - mid) * .4 - Math.abs(z - (guide || mid)) - Math.abs(z - mid) * .4); let q = op[0]; while (q < I.lo) q += 12; while (q > I.hi) q -= 12; guide = q; add(b, i, q, m / k * .95, .42, sec.mode === 1 ? 0 : 1, 'G'); }
    }
    if (B.L !== 'C') lead(sec.g, sec.fg, .3, 3); // bells double the tune in the last seconds
    ev.sort((a, b) => a[0] - b[0]); bars.push({ ev, L: B.L, si: B.si, bi: B.bi });
  });
  return { id, room, bpm, m, key, bars, rv: th.rv, once: !!th.once, secs: N * m * 60 / bpm, name: th.n };
}
