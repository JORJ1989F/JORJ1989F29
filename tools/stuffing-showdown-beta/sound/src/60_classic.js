// ------------------------------------------------------------------
// 9. CLASSIC SOUND   the tunes and beeps of the first game, kept just as they were
// ------------------------------------------------------------------
const midi = n => 440 * Math.pow(2, (n - 69) / 12), clamp = (v, a, b) => v < a ? a : v > b ? b : v, fin = v => Number.isFinite(+v) ? +v : 0;
const PENTA = [0, 2, 4, 7, 9];
const SONGS = {
  menu: { bpm: 100, bars: [[48, [64, 67, 71]], [45, [60, 64, 67]], [50, [65, 69, 72]], [43, [62, 65, 71]]], mel: [76, 0, 79, 0, 81, 0, 79, 76, 74, 0, 72, 0, 74, 0, 0, 0, 72, 0, 76, 0, 79, 0, 84, 0, 83, 0, 79, 0, 74, 0, 0, 0], lead: 'triangle', base: 3 },
  match: { bpm: 124, bars: [[48, [64, 67, 72]], [53, [65, 69, 72]], [45, [64, 67, 72]], [43, [62, 67, 71]]], mel: [72, 0, 74, 76, 0, 79, 0, 76, 81, 0, 79, 0, 76, 74, 72, 0, 74, 0, 76, 0, 79, 81, 0, 79, 76, 0, 74, 0, 72, 0, 67, 0], lead: 'square', base: 1 },
  boss: { bpm: 138, bars: [[45, [60, 64, 69]], [41, [60, 65, 69]], [40, [59, 64, 68]], [45, [60, 64, 69]]], mel: [69, 0, 72, 0, 76, 0, 75, 76, 0, 72, 0, 69, 71, 0, 68, 0, 69, 0, 72, 76, 0, 79, 0, 77, 76, 0, 75, 0, 76, 0, 0, 0], lead: 'sawtooth', base: 3 },
  results: { bpm: 112, bars: [[48, [64, 67, 72]], [41, [65, 69, 72]], [43, [62, 67, 71]], [48, [64, 67, 72]]], mel: [79, 0, 76, 0, 79, 0, 81, 0, 79, 0, 76, 0, 72, 0, 0, 0, 74, 0, 76, 0, 79, 0, 76, 0, 74, 0, 72, 0, 72, 0, 0, 0], lead: 'triangle', base: 3 }
};
class ClassicSound {
  note(f, t, dur, type, vol, dest, slide) {
    const c = this.ctx, o = c.createOscillator(), g = c.createGain();
    o.type = type; o.frequency.setValueAtTime(Math.max(20, f), t);
    if (slide) o.frequency.exponentialRampToValueAtTime(Math.max(20, slide), t + dur);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(Math.max(.0002, vol), t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    o.connect(g); g.connect(dest || this.sfxG); o.start(t); o.stop(t + dur + .03);
  }
  tone(f, dur, o = {}) { if (!this.ok) return; this.note(f, this.ctx.currentTime + (o.delay || 0), dur, o.type || 'square', o.vol ?? .12, o.dest, o.slide); }
  noise(dur, o = {}) {
    if (!this.ok) return; const c = this.ctx, t = c.currentTime + (o.delay || 0);
    const s = c.createBufferSource(); s.buffer = this.noiseBuf; const f = c.createBiquadFilter(); f.type = o.f || 'bandpass';
    f.frequency.setValueAtTime(o.freq || 1000, t); if (o.slide) f.frequency.exponentialRampToValueAtTime(o.slide, t + dur); f.Q.value = o.q || 1;
    const g = c.createGain(); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(Math.max(.0002, o.vol ?? .2), t + .005); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    s.connect(f); f.connect(g); g.connect(o.dest || this.sfxG); s.start(t, Math.random() * .5); s.stop(t + dur + .03);
  }
  sfxClassic(n) {
    const p = 1 + (Math.random() - .5) * .14;
    switch (n) {
      case 'hit': this.noise(.08, { freq: 900 * p, q: .8, vol: .3 }); this.tone(190 * p, .12, { type: 'sine', slide: 70, vol: .28 }); break;
      case 'squeak': if (this.chicken) { this.sfxClassic('squawk'); break; } this.tone(900 * p, .09, { type: 'sine', slide: 1600 * p, vol: .1 }); this.tone(1400 * p, .07, { type: 'sine', slide: 900, delay: .08, vol: .07 }); break;
      case 'squawk': this.tone(600 * p, .25, { type: 'sawtooth', slide: 1300, vol: .09 }); this.noise(.2, { freq: 1800, q: 3, vol: .1 }); break;
      case 'bonk': this.tone(320 * p, .15, { type: 'triangle', slide: 120, vol: .28 }); break;
      case 'whoosh': this.noise(.18, { freq: 500 * p, slide: 2600, q: 1.2, vol: .14 }); break;
      case 'splat': this.noise(.18, { f: 'lowpass', freq: 1500, slide: 200, vol: .3 }); this.tone(160 * p, .1, { type: 'sine', slide: 60, vol: .18 }); break;
      case 'pop': this.tone(500 * p, .07, { type: 'sine', slide: 1300, vol: .18 }); break;
      case 'ding': this.tone(1320 * p, .4, { type: 'sine', vol: .13 }); this.tone(1980 * p, .3, { type: 'sine', vol: .06 }); break;
      case 'chime': [1047, 1319, 1568].forEach((f, i) => this.tone(f * p, .25, { type: 'sine', vol: .1, delay: i * .05 })); break;
      case 'warn': this.tone(440, .3, { type: 'square', slide: 880, vol: .06 }); this.tone(660, .25, { type: 'square', slide: 1100, vol: .04, delay: .3 }); break;
      case 'siren': this.tone(500, .4, { type: 'sawtooth', slide: 1000, vol: .06 }); this.tone(1000, .4, { type: 'sawtooth', slide: 500, vol: .06, delay: .4 }); break;
      case 'sizzle': this.noise(.6, { f: 'highpass', freq: 3000, vol: .1 }); break;
      case 'poof': this.noise(.3, { f: 'lowpass', freq: 2200, slide: 300, vol: .28 }); this.tone(420, .2, { type: 'sine', slide: 100, vol: .14 }); break;
      case 'trombone': [[392, 370], [370, 349], [349, 330], [330, 247]].forEach((q, i) => this.tone(q[0], i === 3 ? .9 : .34, { type: 'triangle', slide: q[1], vol: .16, delay: i * .36 })); break;
      case 'dong': this.tone(220, .7, { type: 'sine', vol: .22 }); this.tone(333, .5, { type: 'triangle', vol: .08 }); break;
      case 'cymbal': this.noise(.5, { f: 'highpass', freq: 5000, vol: .2 }); break;
      case 'boing': this.tone(150 * p, .3, { type: 'sine', slide: 620, vol: .22 }); break;
      case 'whoopee': this.tone(115, .55, { type: 'sawtooth', slide: 70, vol: .12 }); this.noise(.5, { f: 'lowpass', freq: 400, vol: .14 }); break;
      case 'sneeze': this.noise(.08, { freq: 1600, vol: .08 }); this.noise(.25, { freq: 2600, q: .6, vol: .2, delay: .14 }); break;
      case 'freeze': this.tone(2000, .3, { type: 'sine', slide: 4000, vol: .07 }); this.noise(.3, { f: 'highpass', freq: 6000, vol: .08 }); break;
      case 'fire': this.noise(.3, { f: 'lowpass', freq: 800, vol: .16 }); break;
      case 'select': this.tone(660 * p, .06, { type: 'square', vol: .05 }); this.tone(990 * p, .06, { type: 'square', vol: .04, delay: .04 }); break;
      case 'move': this.tone(520, .04, { type: 'square', vol: .035 }); break;
      case 'back': this.tone(440, .08, { type: 'square', slide: 300, vol: .05 }); break;
      case 'count': this.tone(660, .15, { type: 'square', vol: .09 }); break;
      case 'go': this.tone(990, .4, { type: 'square', vol: .1 }); this.tone(1320, .4, { type: 'square', vol: .07, delay: .05 }); break;
      case 'snore': this.noise(1.0, { f: 'lowpass', freq: 300, vol: .3 }); this.tone(70, 1, { type: 'sawtooth', vol: .05 }); break;
      case 'roar': this.noise(.6, { f: 'lowpass', freq: 700, slide: 200, vol: .3 }); this.tone(120, .6, { type: 'sawtooth', slide: 60, vol: .1 }); break;
      case 'slam': this.tone(90, .4, { type: 'sine', slide: 40, vol: .35 }); this.noise(.3, { f: 'lowpass', freq: 500, vol: .26 }); break;
      case 'bell': this.tone(1760, .5, { type: 'sine', vol: .1 }); this.tone(2637, .4, { type: 'sine', vol: .05 }); break;
      case 'coin': this.tone(988, .08, { type: 'square', vol: .06 }); this.tone(1319, .22, { type: 'square', vol: .06, delay: .08 }); break;
      case 'ach': [784, 988, 1175, 1568].forEach((f, i) => this.tone(f, .3, { type: 'triangle', vol: .1, delay: i * .07 })); break;
      case 'crash': this.noise(.3, { f: 'lowpass', freq: 1200, vol: .3 }); this.tone(260, .15, { type: 'triangle', slide: 90, vol: .2 }); break;
      case 'zap': this.tone(1200, .12, { type: 'sawtooth', slide: 300, vol: .06 }); break;
      case 'teleport': [0, 1, 2].forEach(i => this.tone(1500, .08, { type: 'square', vol: .05, delay: i * .1 })); break;
      case 'blorp': this.tone(200 * p, .2, { type: 'sine', slide: 520, vol: .18 }); break;
      case 'tick': this.tone(1800, .03, { type: 'square', vol: .03 }); break;
    }
  }
  jingleClassic(kind) {
    if (!this.ok) return; this.songKey = null; this.song = null; const t = this.ctx.currentTime + .05;
    const seq = kind === 'victory' ? [[72, 0], [76, .12], [79, .24], [84, .36], [79, .6], [84, .72]] : [[67, 0], [66, .3], [65, .6], [64, .9]];
    for (const [n, d] of seq) this.note(midi(n), t + d, kind === 'victory' ? .3 : .4, 'square', .08, this.mus);
    if (kind === 'victory') for (const n of [60, 64, 67, 72]) this.note(midi(n), t + .72, 1, 'triangle', .06, this.mus);
  }
  updateClassic(ahead) {
    if (!this.ok || !this.song) return; const c = this.ctx, sp = 60 / this.song.bpm / 4;
    if (this.next < c.currentTime - .5) this.next = c.currentTime + .05;
    while (this.next < c.currentTime + ahead) { try { this.playStep(this.step, this.next, sp); } catch (e) { } this.step++; this.next += sp; }
  }
  playStep(i, t, sp) {
    const s = this.song, bar = Math.floor(i / 16) % s.bars.length, st = i % 16, [root, ch] = s.bars[bar];
    const L = clamp(s.base + Math.floor(this.tension * 3.2), 1, 4), m = this.mus;
    if (st === 0 || st === 8 || (L >= 4 && st === 11)) { this.note(150, t, .16, 'sine', .22, m, 45); }
    if (st % 2 === 0) this.noiseAt(t, .035, st % 4 === 2 ? .035 : .018, 7000, 'highpass');
    if (L >= 3 && (st === 4 || st === 12)) this.noiseAt(t, .12, .08, 1800, 'bandpass');
    if ([0, 3, 6, 8, 11, 14].includes(st)) this.note(midi(root - 12 + (st === 6 || st === 14 ? 12 : 0)), t, sp * 1.7, 'triangle', .16, m);
    if (L >= 2 && (st === 4 || st === 12 || (L >= 3 && st === 10))) for (const n of ch) this.note(midi(n), t, sp * 1.2, 'triangle', .035, m);
    const mel = s.mel[i % 32]; if (mel && (L >= 2 || this.song === SONGS.menu)) this.note(midi(mel), t, sp * 1.8, s.lead, s.lead === 'sawtooth' ? .03 : .045, m);
    if (L >= 4 && st % 2 === 1) this.note(midi(ch[(st >> 1) % 3] + 12), t, sp, 'sine', .03, m);
  }
  noiseAt(t, dur, vol, freq, type) {
    const c = this.ctx, s = c.createBufferSource(); s.buffer = this.noiseBuf; const f = c.createBiquadFilter(); f.type = type; f.frequency.value = freq;
    const g = c.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + dur); s.connect(f); f.connect(g); g.connect(this.mus); s.start(t, Math.random() * .5); s.stop(t + dur + .02);
  }
}
