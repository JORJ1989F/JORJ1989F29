// Builds a room from its recipe: floor, walls, furniture, windows, lights, weather.
import { THREE, TAU, T, clamp, lerp, rng, hashS, noise3, GB } from './kit.js';
import * as DR from './dress.js';
import { build as raise } from './arch.js';
import { Life } from './life.js';
import * as PR from './props.js';
import { FINE, surf, plane, wallGeo, boxGeo, skyCard, liquid, tex, texReady, texFree, BOX, MEAN } from './surf.js';
const WZ0 = -3.42, WX0 = 7.0, WH0 = 3.3;
export const setExposure = ex => { PR.U.uEx.value = clamp(.42 / ex, .10, 1.5); };
export const TABLES = [[-3.48, -1.31], [3.48, -1.31], [-3.48, 1.31], [3.48, 1.31]];
/* key: colour, strength, direction | dome: top, middle, ground, strength | en: how much the room lights itself | aim: how bright the picture should be */
export const LIGHT = {
  day: { key: ['#fff0da', 3.3, -.5, 1, .62], dome: ['#eef4ff', '#d9dfe6', '#8d7c68', 1.0], en: 1.0, aim: 0.50 },
  morning: { key: ['#ffdfb4', 3.7, -.85, .95, .5], dome: ['#e2edff', '#e8dccb', '#8a7660', .95], en: 1.0, aim: 0.50 },
  golden: { key: ['#ffbf7d', 4.0, -1.0, .8, .45], dome: ['#bcd0f2', '#f0c79a', '#7a5a44', .8], en: 1.0, aim: 0.46 },
  sun: { key: ['#fff2dd', 4.6, -.55, 1, .45], dome: ['#8fbcf4', '#cfe2f6', '#8a8a6a', 1.0], en: 1.0, aim: 0.54 },
  noon: { key: ['#fff0d4', 5.0, -.35, 1, .4], dome: ['#86b6f0', '#e8dcc0', '#b09a70', 1.0], en: 1.0, aim: 0.56 },
  overcast: { key: ['#e8eef6', 2.2, -.4, 1, .5], dome: ['#c8d2de', '#b4bcc6', '#6a6a66', 1.0], en: 1.0, aim: 0.45 },
  cosy: { key: ['#ffd2a0', 2.6, -.35, 1, .55], dome: ['#5a5f86', '#7a6a62', '#4a3a30', .62], en: 1.05, aim: .455 },
  night: { key: ['#b4c8ff', 2.0, -.6, 1, .35], dome: ['#26365f', '#2c3558', '#1c1c26', .7], en: 1.0, aim: .36 },
  spooky: { key: ['#c0b2ee', 1.8, .55, 1, .35], dome: ['#2e2848', '#38304e', '#1c1824', .75], en: 1.0, aim: .35 },
  candle: { key: ['#ffc890', 2.0, -.3, 1, .5], dome: ['#3a2c34', '#4c3830', '#2a1d18', .7], en: 1.1, aim: .38 },
  neon: { key: ['#a8aef0', 1.6, -.4, 1, .5], dome: ['#241c48', '#2e2350', '#141022', .8], en: 1.1, aim: .36 },
  clean: { key: ['#f6f9ff', 2.9, -.4, 1, .6], dome: ['#f4f8ff', '#dfe6ee', '#8f959e', 1.0], en: 1.0, aim: 0.50 },
  cold: { key: ['#e2efff', 3.0, -.5, 1, .55], dome: ['#d6e8fa', '#c2d8ec', '#8aa0b4', 1.0], en: 1.0, aim: 0.53 },
  sea: { key: ['#c4f0ff', 3.0, -.2, 1, .35], dome: ['#4ab4c8', '#1f6f8c', '#1a4652', 1.0], en: 1.0, aim: .45 },
  lava: { key: ['#ffc09a', 1.9, -.45, 1, .5], dome: ['#3a1c1c', '#5a2818', '#6a2008', .8], en: 1.1, aim: .36 },
  show: { key: ['#ffe2b8', 2.8, -.3, 1, .6], dome: ['#4a3a40', '#5c4840', '#3a2820', .8], en: 1.05, aim: .44 },
  space: { key: ['#eef3ff', 3.2, -.7, .9, .4], dome: ['#2a3044', '#8d99b0', '#4a5060', .8], en: 1.0, aim: .44 }
};
// how much each level of the picture may spend
export const LVL = { q: 2, pts: 5, art: 2048, small: false, lit: 1, yard: 1, beam: 1, env: 128, air: 1, calm: 0 };
const SHADE = { off: [0, 16, 16], low: [.9, 1024, 512], medium: [1, 2048, 1024], high: [1, 4096, 2048], ultra: [1, 8192, 4096] };
/* what glows, and the light it throws: height of the lamp in the model, colour, strength, reach, flicker, and the size of its cone in the air */
export const GLOW = { lampdome: [-.28, '#ffb060', 3, 8, 0, 1], lampcage: [-.25, '#ffb868', 2.8, 8, 0, .8], lampbulb: [-.3, '#ffb458', 2.6, 7, 0, .7], lampglobe: [-.25, '#ffd9a0', 2.8, 8, 0, .7], lamppaper: [-.25, '#ff8a48', 2.6, 7], lamppaperw: [-.25, '#ffe2b8', 2.6, 7], lamptube: [-.1, '#d8ecff', 2.8, 8, 0, .8], saucerlamp: [-.2, '#8affd8', 2.8, 8, 0, 1], moroclamp: [-.25, '#ffa850', 2.4, 6], chandelier: [.1, '#ffbe78', 3.4, 8, .08], lantern: [-.12, '#ffb050', 2.6, 6, .1], lanternpost: [1.6, '#ffb050', 3, 7, .08], streetlamp: [2.2, '#ffd090', 3.2, 9], floorlamp: [1.5, '#ffc070', 2.6, 6], brasslamp: [.4, '#ffc070', 1.8, 4], candle: [.2, '#ff9c40', 1.3, 3.5, .25], candelabra: [1.3, '#ff9c40', 2.4, 5, .2], torch: [1.5, '#ff7a28', 3.2, 6, .3], walltorch: [.3, '#ff7a28', 3, 6, .3], fireplace: [.5, '#ff7024', 3.6, 6, .3], brickoven: [.9, '#ff7a2c', 2.6, 5, .25], campfire: [.4, '#ff6a20', 4.2, 7, .3], jackol: [.25, '#ff8a20', 1.8, 3.5, .25], cauldron: [.7, '#6aff50', 1.8, 4, .15], toadglow: [.3, '#6affc0', 1.4, 3.5], crystal: [.4, '#8ad8ff', 1.3, 3.5], crystalp: [.4, '#c08aff', 1.4, 3.5], alienpod: [.6, '#40ffb0', 1.6, 4], arcade0: [1.3, '#ff5ac8', 1.6, 4], arcade1: [1.3, '#5ac8ff', 1.6, 4], arcade2: [1.3, '#ffd05a', 1.6, 4], vending: [1.1, '#ff9a90', 1.6, 4], vendblue: [1.1, '#90c8ff', 1.6, 4], jukebox: [.8, '#ff8ad0', 1.8, 4], slot: [1.2, '#ffc050', 1.4, 3.5], slotg: [1.2, '#8affa0', 1.4, 3.5], pinball: [1.3, '#ff8ae0', 1.4, 3.5], discoball: [0, '#ffffff', 1.5, 6], neonbar: [0, '#ff5ab0', 2.2, 5], neoneat: [0, '#ff6a90', 2.2, 5], neonopen: [0, '#6ad8ff', 2.0, 5], neonpizza: [0, '#ff7a50', 2.2, 5], neondiner: [0, '#ff6aa0', 2.2, 5], neonburger: [0, '#ffb040', 2.2, 5], neondonut: [0, '#ff8ad0', 2.2, 5], neonbbq: [0, '#ff7a30', 2.2, 5], teslacoil: [1.4, '#a0b8ff', 1.6, 4, .4], consoled: [.9, '#70c8ff', 1.2, 3.5], djbooth: [1, '#c070ff', 1.8, 4], stringlights: [0, '#ffc880', 1.8, 5], stringcolor: [0, '#ffb0a0', 1.6, 5], smoker: [.7, '#ff7a30', 1.4, 3.5, .3] };
const HOT = { fireplace: [.35, .16, 1.3], campfire: [.25, 0, 1.4], torch: [1.5, 0, .7], walltorch: [.32, .1, .7], brickoven: [.95, .3, .8] };
const TOP = { stove: .915, stovesteel: .915, steeltable: .905, shjars: .6 };
const isWin = k => /^(win|roundwin|porthole|ovalwin)/.test(k);
const rotM = (x, y, z, r, s = 1, sy = s) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), r), new THREE.Vector3(s, sy, s));
// 'name*3#ff0000^top/also' -> { k, n, dye, top, also }
function tok(s) { const m = /^([A-Za-z_0-9]+)(?:\*(\d+))?(?:(#+[0-9a-f]{6}))?(.*)$/.exec(s); if (!m) throw new Error('bad token ' + s); const o = { k: m[1], n: +(m[2] || 1), top: null, also: null, dye: null, at: null }; if (m[3]) { const h = '#' + m[3].replace(/#/g, ''); o.dye = m[3].startsWith('##') ? { '*': h } : { paint: h, gloss: h }; } let r = m[4]; const g = (c, f) => { const q = new RegExp('\\' + c + '([^/^@]+)').exec(r); if (q) f(q[1]); }; g('^', v => { if (v !== '-') o.top = v; }); g('/', v => o.also = v); g('@', v => o.at = v.split(',').map(Number)); return o; }
let fontsP = null; const fonts = () => fontsP = fontsP || Promise.all([['Dough', 'dough'], ['Crumb', 'crumb'], ['CrumbB', 'crumb-bold']].map(([n, f]) => { if ([...document.fonts].some(q => q.family === n && q.status === 'loaded')) return 0; const q = new FontFace(n, `url(${new URL('../../fonts/' + f + '.woff2', import.meta.url)})`); document.fonts.add(q); return q.load().catch(() => 0); }));
const YARD = { day: ['lawn', 'bush*7 flowersy*6 flowersw*5 tree*2 grass*16'], morning: ['lawn', 'bush*7 flowersp*8 tree*2 grass*16'], night: ['grass', 'bush*6 pine*3 grass*12 ruralfence*2'], dusk: ['grassd', 'bush*5 treeautumn*3 grassdry*16 ruralfence*2'], snow: ['snow', 'pinesnow*5 snowdrift*6'], spooky: ['dead', 'bare*4 tomb0*2 tomb1*2 grassdry*12'], city: ['road', 'streetlamp*2 postbox*1 bins*0'], sea: ['sea', ''], space: ['', ''] }, yardOf = d => YARD[d.sky || 'day'] || ['lawn', 'bush*6'], hasWin = d => d.w && / ?(win|roundwin|porthole|ovalwin)\w*@/.test(d.W || '');
const words = s => s ? s.trim().split(/\s+/) : [];
export function namesIn(d) { const N = new Set(); const add = t => { if (t[0] === '_') return; const o = tok(t); N.add(o.k); if (o.top) N.add(o.top); if (o.also) N.add(o.also); }; for (const k of ['B', 'L', 'R', 'W', 'H', 'P', 'S']) words(d[k]).forEach(add); for (const m of d.move || []) N.add(m.k); if (d.lm) N.add(d.lm); if (hasWin(d) && LVL.yard) words(d.yard || yardOf(d)[1]).forEach(add); if (d.t) { N.add('i_' + d.t); N.add('t_' + d.t); } words(d.top || 'chop mixbowl').forEach(k => k !== '-' && N.add(k)); return [...N]; }
function wallHoles(w, h, d, holes) {
  const s = new THREE.Shape([[-w / 2, 0], [w / 2, 0], [w / 2, h], [-w / 2, h]].map(p => new THREE.Vector2(...p))); let out = s; for (const q of holes) { const p = new THREE.Path(); if (q.r) p.absellipse(q.x, q.y, q.r, q.r * q.k, 0, TAU, true); else { const a = q.x - q.w / 2, b = q.x + q.w / 2, y0 = q.arch !== undefined ? .001 : q.y - q.h / 2, y1 = q.y + q.h / 2; p.moveTo(a, y0); if (q.arch) { const r = Math.min(q.w / 2, .55); p.lineTo(a, y1 - r); p.quadraticCurveTo(a, y1, a + r, y1); p.lineTo(b - r, y1); p.quadraticCurveTo(b, y1, b, y1 - r); } else { p.lineTo(a, y1); p.lineTo(b, y1); } p.lineTo(b, y0); p.closePath(); } out.holes.push(p); }
  const g = new THREE.ExtrudeGeometry(out, { depth: d, bevelEnabled: false, curveSegments: 12 }), P = g.attributes.position, N = g.attributes.normal, U = g.attributes.uv; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); Math.abs(N.getZ(i)) > .5 ? U.setXY(i, x, y) : Math.abs(N.getX(i)) > .5 ? U.setXY(i, z, y) : U.setXY(i, x, z); } return g;
}
export class World {
  constructor(scene) {
    this.scene = scene; this.g = null; this.key = new THREE.DirectionalLight('#fff', 1); this.key.castShadow = true; this.dyn = new THREE.DirectionalLight('#000', 1e-4); this.dyn.castShadow = true;
    for (const [L, s] of [[this.key, 4096], [this.dyn, 2048]]) { L.shadow.mapSize.set(s, s); L.shadow.autoUpdate = false; L.shadow.bias = -.0006; L.shadow.normalBias = .012; scene.add(L, L.target); }
    this.pts = []; this.lamps(LVL.pts); this.sway = []; this.live = []; this.life = new Life(this);
    this.dome = new THREE.Mesh(new THREE.SphereGeometry(60, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, c: { value: new THREE.Color() }, s: { value: 1 }, k: { value: new THREE.Vector3(0, 1, 0) }, kc: { value: new THREE.Color() }, ind: { value: 0 } }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;uniform vec3 a,b,c,k,kc;uniform float s,ind;void main(){vec3 n=normalize(d);vec3 q=n.y>0.?mix(b,a,pow(n.y,.55)):mix(b,c,pow(-n.y,.4));q*=s;q+=kc*(pow(max(0.,dot(n,k)),ind>.5?22.:160.)*(ind>.5?1.6:9.));if(ind>.5&&n.y>.35){vec2 p=n.xz/n.y;vec2 g=abs(p-vec2(.75,-.3));q+=mix(a,vec3(1.),.4)*s*5.*smoothstep(.42,.36,g.x)*smoothstep(.16,.12,g.y);g=abs(p-vec2(-.9,.5));q+=mix(a,vec3(1.),.4)*s*4.*smoothstep(.16,.12,g.x)*smoothstep(.40,.34,g.y);}gl_FragColor=vec4(q,1.);}` })); scene.add(this.dome); this.dome.frustumCulled = false;
  }
  // how many lamps may shine at once
  lamps(n) { while (this.pts.length > n) this.pts.pop().removeFromParent(); while (this.pts.length < n) { const p = new THREE.PointLight('#fff', 0, 9, 1.8); this.scene.add(p); this.pts.push(p); } }
  // sharper or softer shadows; returns true when the still shadows must be drawn again
  shade(level, max) { const [k, a, b] = SHADE[level] || SHADE.high; let ch = false; for (const [L, s0] of [[this.key, a], [this.dyn, b]]) { const s = Math.min(s0, max || 4096), m = L.shadow; m.intensity = k; if (m.mapSize.x !== s) { m.mapSize.set(s, s); if (m.map) { m.map.dispose(); m.map = null; } ch = true; } } return ch; }
  clutter(k) { if (this.lit) for (const m of this.lit.children) { m.userData.n = m.userData.n ?? m.count; m.count = Math.round(m.userData.n * k); m.visible = m.count > 0; } }
  drift(k) { if (this.g) for (const o of this.g.children) if (o.isPoints) { const n = o.geometry.attributes.position.count; o.geometry.setDrawRange(0, Math.round(n * k)); o.visible = k > 0; } }
  async settle(key) { const d = this.def; await this.life.build({ ...d, emit: [...(d.emit || []), ...(d.le || []).map(e => [e[0], this.lm.x + e[1], this.lm.y + e[2], this.lm.z + e[3], ...e.slice(4)]), ...this.hot] }, this.seats, key); }
  async load(def) { await Promise.all([fonts(), this.life.load(def), PR.need(namesIn(def)), PR.loadSheet(LVL.small)]); }
  clear() { if (!this.g) return; this.g.traverse(o => { if (o.isMesh || o.isPoints) { if (!o.userData.keep) o.geometry.dispose(); if (o.material.userData && o.material.userData.U || o.isPoints || o.userData.beam) o.material.dispose(); } }); this.g.removeFromParent(); this.g = null; this.live = []; for (const t of this.own || []) t.dispose(); this.own = []; }
  build(def, th, key) { this.holes = []; this.alc = null;
    this.clear(); this.def = def; const WH = def.wh || WH0; this.th = th; const G = this.g = new THREE.Group(), R = rng(hashS(key)), B = new PR.Batch(), B2 = new PR.Batch(), B3 = new PR.Batch(), out = !def.w, L = this.L = { ...LIGHT[typeof def.lt === 'string' ? def.lt : def.lt?.[0] || 'day'], ...(Array.isArray(def.lt) ? def.lt[1] : {}) }; this.scene.add(G); this.live = [];
    const boxes = this.boxes = [], glow = [], seats = []; this.own = []; const SZ = k => PR.size(k), mesh = (g, m, c, r = true) => { const x = new THREE.Mesh(g, m); x.castShadow = !!c; x.receiveShadow = r; G.add(x); return x; };
    let to = B; const put = (o, x, y, z, r, s = 1, uo) => { const dye = o.dye || (def.dye && /^(cab|i_|t_|show|booth|stall|chair|bench|door|win|bath|console)/.test(o.k) ? def.dye : null); to.add(o.k, rotM(x, y, z, r, s), { dye, uo: uo ?? R() * 3 });
      const q = PR.ext(o.k), c = Math.abs(Math.cos(r)), n = Math.abs(Math.sin(r)), hw = (q.hi[0] - q.lo[0]) * s / 2, hd = (q.hi[2] - q.lo[2]) * s / 2, X = x + ((q.lo[0] + q.hi[0]) * Math.cos(r) + (q.lo[2] + q.hi[2]) * Math.sin(r)) * s / 2, Z = z + ((q.lo[2] + q.hi[2]) * Math.cos(r) - (q.lo[0] + q.hi[0]) * Math.sin(r)) * s / 2; if (y < .3 && y + q.lo[1] * s < .3 && Math.abs(Z) < 4.2 && !/^(rug|papel)/.test(o.k)) boxes.push([X, Z, hw * c + hd * n, hw * n + hd * c, q.hi[1] * s > .3 ? .62 : .35]);
      const g = GLOW[o.k]; if (g) glow.push({ x, y: y + g[0] * s, z: z + (/^(neon|walltorch|fireplace|brick|arcade|vend|slot)/.test(o.k) ? .45 : 0) * Math.cos(r), g, k: o.k, r, s }); const h = q.hi[1] * s; if (to === B && y < .2 && h > .35 && h < 1.05 && hw > .22 && !o.top && !/LM|sack|crate|barrel|plant|chair|toad|jbean|gumdrop|cauldron|sink|stove|bush|flower|coral|rock|hay|pumpkin|jackol|tomb|snow|cloudpuff|podium|chest|bubbles|cactus/.test(o.k) && !(o.also)) seats.push([X, y + h, Z + .02]); };
    const lm = this.lm = def.lm ? (() => { const e = PR.ext(def.lm), sc = def.lms || 1, w = (e.hi[0] - e.lo[0]) * sc, d = (e.hi[2] - e.lo[2]) * sc; return { x: clamp(def.x || 0, -5.2, 5.2), w, h: e.hi[1] * sc, d, e, sc, off: -(e.lo[0] + e.hi[0]) / 2 * sc }; })() : null; const hid = (x, w = 0) => lm && Math.abs(x - lm.x) < lm.w / 2 + w;
    /* ----- floor ----- */
    const fo = { floor: 1, ...def.f }; const AW = LVL.art; if (def.fl) { const P = new DR.Paint(AW, Math.round(AW * DR.FD / DR.FW), DR.FX0, DR.FZ0, DR.FW, hashS(key)); P.floor = 1; def.fl(P, this); const t = new THREE.CanvasTexture(P.cv); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = LVL.q ? 8 : 2; t.minFilter = THREE.LinearMipmapLinearFilter; fo.art = t; this.own.push(t); } fo.box = [DR.FX0, DR.FZ0, 1 / DR.FW, 1 / DR.FD]; const mk0 = fo.mask = new THREE.DataTexture(new Uint8Array([255, 0, 0, 0]), 1, 1); mk0.needsUpdate = true; fo.du = def.du; if (def.f.cr === undefined) fo.cr = .02; for (const c of ['a', 'b']) if (fo[c] === undefined && fo.k !== 1 && fo.p) fo[c] = th[c]; if (!fo.p && fo.k !== undefined && fo.k < 1 && !fo.a) fo.a = /oak|herring|planks/.test(fo.t) ? '#' + new THREE.Color(th.a).lerp(new THREE.Color('#b26d34'), .62).getHexString() : th.a;
    if (def.sun) { fo.sunC = L.key[0]; fo.sun = [0, 1, 2].map(i => { const s = def.sun[i]; return s ? new THREE.Vector4(...s) : new THREE.Vector4(); }); }
    BOX.on.value = out ? 0 : 1; const gy = def.gy ?? -.06; this.floorM = surf(fo); if (def.sun) this.floorM.userData.U.uSunC.value.multiplyScalar(def.sunK ?? 2.2);
    if (!out && !def.slab) this.floor = mesh(plane(WX0 * 2 + 14, 13.4, 0, WZ0 + 4.9), this.floorM);
    else if (def.gy === 0) { this.floorM.dispose(); this.floor = null; } else { const [sw, sd] = def.slab || [12.3, 5.75], sh = Math.max(.05, -gy); this.floor = mesh(plane(sw, sd, 0, .02), this.floorM); const e = boxGeo(sw, sh, sd); e.translate(0, -sh / 2 - .002, .02); const em = def.edge ? surf({ ...def.edge }) : this.floorM; mesh(e, em, true); }
    if (def.g) { const m = mesh(plane(60, 40, 0, -6), surf({ floor: 1, ...def.g })); m.position.y = gy; this.ground = m; if (!this.floor) { this.floor = m; this.floorM = m.material; } }
    if (def.pool) { const q = def.pool, k = typeof q === 'string' ? q : q[0], m = mesh(plane(60, 44, 0, -6, 1), liquid(k)); m.position.y = Array.isArray(q) ? q[1] : gy; this.pool = m; }
    /* ----- walls ----- */
    if (!out) { const w = { ...def.w }; if (w.a === undefined && w.k !== 1) { w.a = th.wall; w.b = th.wall2; } const m = surf(w); let mb = m; if (def.wl) { const W0 = 14.4, P = new DR.Paint(AW, Math.round(AW * WH / W0), -W0 / 2, 0, W0, hashS(key) + 3); P.WH = WH; def.wl(P, this); const t = new THREE.CanvasTexture(P.cv); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = LVL.q ? 8 : 2; this.own.push(t); mb = surf({ ...w, art: t, box: [-W0 / 2, 0, 1 / W0, 1 / WH] }); }
      const holes = []; for (const t of words(def.W)) { const o = tok(t), [x, y, sc = 1, sd = 0] = o.at || [0, 0]; if (!sd && hid(x, SZ(o.k)[0] * sc / 2 - .05)) continue; if (!sd && isWin(o.k) && LVL.yard) { const e = PR.ext(o.k), W1 = (e.hi[0] - e.lo[0]) * sc, H1 = (e.hi[1] - e.lo[1]) * sc, rd = /round|port|oval/.test(o.k); holes.push(rd ? { x, y: y + (e.lo[1] + e.hi[1]) / 2 * sc, r: W1 * .39, k: H1 / W1 } : { x, y: y + (e.lo[1] + e.hi[1]) / 2 * sc, w: W1 * .84, h: H1 * .84 }); } }
      let alc = def.alc || null; if (def.lm && !alc && lm.d > .86) { const e = PR.ext(def.lm), sc = def.lms || 1; alc = { w: (e.hi[0] - e.lo[0]) * sc + .34, h: Math.min(WH - .12, e.hi[1] * sc + .3), d: Math.max(.3, lm.d - .60) }; } this.alc = alc; if (alc && alc.x === undefined) alc.x = lm.x; if (alc) holes.push({ x: alc.x, y: alc.h / 2, w: alc.w, h: alc.h, arch: alc.arch ?? 1 });
      const g = wallHoles(WX0 * 2 + .4, WH, .2, holes), b = mesh(g, mb, false); b.position.z = WZ0 - .2; this.holes = holes.filter(h => !h.arch);
      if (alc) { const D = alc.d + .02, bk = boxGeo(alc.w + .5, alc.h + .3, .1); bk.translate(0, alc.h / 2, 0); const q = mesh(bk, m, false); q.position.set(alc.x, 0, WZ0 - .2 - D - .05); for (const s of [-1, 1]) { const f = boxGeo(.12, alc.h + .3, D); f.translate(0, alc.h / 2, 0); mesh(f, m, false).position.set(alc.x + s * (alc.w / 2 + .06), 0, WZ0 - .2 - D / 2); } }
      const sd = boxGeo(.2, WH, 9.4, 4.1); sd.translate(0, WH / 2, 0); for (let i = 0, u = sd.attributes.uv; i < u.count; i++) u.setY(i, u.getY(i) + WH / 2); for (const s of [-1, 1]) { const q = mesh(sd, m, false); q.position.set(s * (WX0 + .1), 0, WZ0 + 4.7); }
      if (def.wa !== 0) { const wa = def.wa || {}, h = wa.h || .12, tm = surf({ t: 'plaster', p: 'plain', a: def.trim || '#efe6d6', r: .42, n: .3, dirt: .06, ...wa }), sh = boxGeo(.05, h, 9.3); const p = (g, x, y, z) => { mesh(g, tm).position.set(x, y, z); }; const cut = (h, d) => { if (!alc) return [[0, WX0 * 2]]; const a = alc.x - alc.w / 2, b = alc.x + alc.w / 2; return [[(-WX0 + a) / 2, a + WX0], [(WX0 + b) / 2, WX0 - b]]; }; for (const [x, w] of cut()) if (w > .05) p(boxGeo(w, h, .05), x, h / 2, WZ0 + .025); p(sh, -WX0 + .025, h / 2, WZ0 + 4.65); p(sh, WX0 - .025, h / 2, WZ0 + 4.65); const ch = boxGeo(WX0 * 2, .1, .09), cs = boxGeo(.09, .1, 9.3); if (h < .5) { p(ch, 0, WH - .05, WZ0 + .045); p(cs, -WX0 + .045, WH - .05, WZ0 + 4.65); p(cs, WX0 - .045, WH - .05, WZ0 + 4.65); } else { for (const [x, w] of cut()) if (w > .05) p(boxGeo(w, .05, .08), x, h + .02, WZ0 + .04); const rs = boxGeo(.08, .05, 9.3); p(rs, -WX0 + .04, h + .02, WZ0 + 4.65); p(rs, WX0 - .04, h + .02, WZ0 + 4.65); } } }
    try { raise(this, def, key, G, WH, out ? gy : 0, 1); } catch (e) { console.warn('arch', key, e); }
    /* ----- rows of furniture ----- */
    const taken = [];
    const row = (str, len, place) => { const it = [], T0 = words(str); let sum = 0, flex = 0; for (const t of T0) { if (t[0] === '_') { const v = parseFloat(t.slice(1)); if (v) { it.push({ gap: v }); sum += v; } else { it.push({ gap: 0, fx: 1 }); flex++; } } else { const o = tok(t); for (let i = 0; i < o.n; i++) { const w = SZ(o.k)[0]; it.push({ o, w }); sum += w; } } }
      const sc = sum > len ? len / sum : 1, ex = flex ? Math.max(0, len - sum) / flex : 0; let x = flex ? -len / 2 : -sum * sc / 2; for (const i of it) { if (i.o) { place(i.o, x + i.w * sc / 2, sc); x += i.w * sc; } else x += i.gap * sc + (i.fx ? ex : 0); } };
    const three = (o, x, y, z, r, sc) => { put(o, x, y, z, r, sc); if (o.also) put({ k: o.also }, x, y, z, r, sc); if (o.top) { const h = (TOP[o.k] || SZ(o.k)[1]) * sc; put({ k: o.top }, x + (R() - .5) * .06, y + h, z, r + (R() - .5) * .3, 1); } };
    const by = k => { const d = PR.ext(k); return d; }; const zb = def.zb ?? 0;
    const back = (o, x, sc) => three(o, x, def.by || (out ? gy : 0), WZ0 + .04 + zb - PR.ext(o.k).lo[2] * sc, 0, sc);
    if (!lm) row(def.B, def.bw || 13.4, back); else { // the centrepiece takes its place first, the furniture closes up on both sides of it
      const it = []; const cut = words(def.cut); for (const t of words(def.B)) if (t[0] !== '_') { const o = tok(t); if (cut.includes(o.k)) continue; for (let i = 0; i < o.n; i++) it.push([o, SZ(o.k)[0]]); } const hf = (def.bw || 13.4) / 2, pad = this.alc ? .24 : .1, fill = (a, L, sg) => { const list = [], cap = sg < 0 ? L - a : a - L; let sum = 0; while (it.length) { const q = sg < 0 ? it[0] : it[it.length - 1]; if (sum + q[1] > cap + .02) break; sum += q[1]; list.push(q); sg < 0 ? it.shift() : it.pop(); } const k = list.length ? Math.min(1.14, cap / sum) : 1, gap = list.length ? (cap - sum * k) / list.length : 0; let x = a; for (const [o, w] of list) { back(o, x - sg * w * k / 2, k); taken.push([x - sg * w * k / 2, WZ0 + .4 + zb, w * .5]); x -= sg * (w * k + gap); } };
      fill(-hf, lm.x - lm.w / 2 - pad, -1); fill(hf, lm.x + lm.w / 2 + pad, 1); const y = (out ? gy : 0) + (def.lmy || 0), z = WZ0 + .04 + zb - lm.e.lo[2] * lm.sc - (out ? Math.max(0, lm.d - .8) : this.alc ? lm.d - .56 : 0); put({ k: def.lm }, lm.x + lm.off, y, z, 0, lm.sc); lm.y = y; lm.z = z; taken.push([lm.x, z, lm.w * .55]); }
    const side = (str, sg) => { let z = WZ0 + .75; for (const t of words(str)) { if (t[0] === '_') continue; const o = tok(t); for (let i = 0; i < o.n; i++) { const w = SZ(o.k)[0]; if (z + w > 1.6) return; three(o, sg * (WX0 - .04 + PR.ext(o.k).lo[2] + (out ? .75 : 0)), out ? gy : 0, z + w / 2, -sg * Math.PI / 2, 1); if (out) taken.push([sg * (WX0 + .3), z + w / 2, w * .5]); z += w + .04; } } };
    side(def.L, -1); side(def.R, 1);
    /* ----- on the wall, hanging, and anywhere ----- */
    const card = (k, x, y, z, r, s) => { const [w, h] = SZ(k), rd = /round|port|oval/.test(k), g = rd ? new THREE.CircleGeometry(.5, 40) : new THREE.PlaneGeometry(1, 1), m = mesh(g, skyCard(def.sky || 'day'), 0, false); m.scale.set(w * s * (rd ? .8 : .94), h * s * (rd ? .8 : .94), 1); const n = new THREE.Vector3(Math.sin(r), 0, Math.cos(r)); m.position.set(x, y, z).addScaledVector(n, .0); m.rotation.y = r; };
    for (const t of words(def.W)) { const o = tok(t), [x, y, s = 1, side = 0, r = 0] = o.at; if (!side && !/cobweb|valance/.test(o.k) && hid(x, SZ(o.k)[0] * s / 2 - .05)) continue; const d = PR.ext(o.k), dp = .02 - d.lo[2] * s; if (side) { to = B2; const X = side < 0 ? -WX0 + dp : WX0 - dp, rr = side < 0 ? Math.PI / 2 : -Math.PI / 2; put(o, X, y, x, rr, s); if (isWin(o.k)) card(o.k, side < 0 ? -WX0 + .015 : WX0 - .015, y + (d.lo[1] + d.hi[1]) / 2 * s, x, rr, s); to = B; } else { put(o, x, y, WZ0 + dp, 0, s); if (isWin(o.k) && !(this.holes || []).some(h => h.x === x)) card(o.k, x, y + (d.lo[1] + d.hi[1]) / 2 * s, WZ0 + .015, 0, s); } }
    for (const t of words(def.H)) { const o = tok(t); let [x, z = -2.3, y = 2.35, s = 1, r = 0] = o.at; if (hid(x, .25) && y < 2.62) { if (!/^(lamp|lantern|moroc|chand|saucer|spot)/.test(o.k)) continue; x = lm.x + (x < lm.x || x === lm.x && lm.x > 0 ? -1 : 1) * (lm.w / 2 + .42); if (Math.abs(x) > 6.3) continue; } put(o, x, y, z, r * Math.PI / 180, s); }
    for (const t of words(def.P)) { const o = tok(t), [x, z, r = 0, s = 1, y = 0] = o.at; if (z < -2.3 && hid(x, .3) || def.fl && /^rug(blue)?$/.test(o.k)) continue; three(o, x, y, z, r * Math.PI / 180, s); }
    /* ----- nature, thrown about where nobody plays ----- */
    for (const t of words(def.P)) { const o = tok(t), [x, z, r = 0, s = 1] = o.at, q = SZ(o.k); taken.push([x, z, Math.max(q[0], q[2]) * s * .5]); }
    if (out && !lm) { const mark = (o, x, z) => { const q = SZ(o.k); taken.push([x, z, Math.max(q[0], q[2]) * .55]); }; row(def.B, def.bw || 13.4, (o, x) => mark(o, x, WZ0 + .4 + zb)); }
    for (const t of words(def.S)) { const o = tok(t), q = SZ(o.k), small = q[0] < .9 && q[1] < .75, r0 = Math.max(q[0], q[2]) * (small ? .5 : .40); let n = o.n; for (let tr = 0; tr < o.n * 30 && n; tr++) { const s = lerp(.82, 1.22, R()); const rr = r0 * s; let x, z; const a = R(); if (a < .6) { x = lerp(-11, 11, R()); z = lerp(-9.5, -3.0 - rr * (small ? .6 : 1.1), Math.sqrt(R())); } else if (a < .92) { x = (R() < .5 ? -1 : 1) * lerp(6.5 + rr * (small ? .5 : 1), 11.5, R()); z = lerp(-3.4, 3.2, R()); } else { if (q[1] > .7) continue; x = lerp(-9, 9, R()); z = lerp(3.15 + rr, 4.6, R()); }
        if (taken.some(p => Math.hypot(p[0] - x, p[1] - z) < (p[2] + rr) * (small ? .8 : .92))) continue; if (!small) taken.push([x, z, rr]); else if (R() < .6) taken.push([x, z, rr * .5]); put(o, x, gy - .01, z, /^(stall|tent|tomb|fence|ruralfence|hedge|ironfence)/.test(o.k) ? (R() - .5) * .5 : R() * TAU, s); n--; } }
    /* ----- the island and four tables ----- */
    const tp = words(def.top || 'chop mixbowl'); if (def.t) { to = B3; put({ k: 'i_' + def.t }, 0, 0, 0, 0); TABLES.forEach(([x, z]) => put({ k: 't_' + def.t }, x, 0, z, 0)); const h = .553; const dc = (k, x, z, r) => { if (!k || k === '-') return; const q = SZ(k), s = Math.min(1, .40 / q[1], .50 / q[0], .42 / q[2]); put({ k }, x, h, z, r, s); }; dc(tp[0], -.42, .02, .1); dc(tp[1], .46, .03, .4); if (tp[2]) dc(tp[2], .06, -.05, 0); to = B; }
    for (const [x, z] of TABLES) if (def.t) boxes.push([x, z, .42, .29]); if (def.t) boxes.push([0, 0, .92, .43]); (def.tt || []).forEach((k, i) => { if (!k || k === '-') return; const [x, z] = TABLES[i], q = SZ(k), s = Math.min(1, .34 / q[1], .44 / q[0], .34 / q[2]); B3.add(k, rotM(x + (R() - .5) * .12, .553, z + (R() - .5) * .06, (R() - .5) * 1.2, s), {}); });
    if (this.holes && this.holes.length && LVL.yard) this.yard(def, B2, put, R);
    if (this.floorM) { const o = { corner: out ? .45 : .5, ...def.mask, out }; if (!o.wear) o.wear = [{ p: [[-5.4, 0], [-1.6, .9], [0, 1.2], [1.6, .9], [5.4, 0]], w: .8 }, { p: [[-1.6, -1], [1.6, -1]], w: .7 }]; const t = DR.maskOf(boxes, o, hashS(key)); this.floorM.userData.U.tS.value = t; this.own.push(t); mk0.dispose(); }
    if (def.lit) { const g = DR.litter(def.lit, boxes, hashS(key) + 9, { k: 1, hw: out ? (def.slab ? def.slab[0] / 2 - .1 : 6.0) : 6.75, z0: out ? -2.7 : -3.3, z1: out ? 2.75 : 3.2 }); g.children.forEach(m => { m.userData.lit = 1; }); G.add(g); this.lit = g; } else this.lit = null; this.clutter(LVL.lit);
    for (const [x, z] of out ? [[-5.7, -2.72], [5.7, -2.72], [-3.3, -2.74], [3.3, -2.74], [-6.02, 1.2], [6.02, 1.2]] : [[-6.35, -.6], [6.35, -.6], [-6.4, 1.1], [6.4, 1.1]]) if (!hid(x, .3) || z > 0) seats.push([x, 0, z, 1]);
    this.seats = seats; this.tris = B.tris + B2.tris + B3.tris; this.obst = B3.build(); G.add(this.obst); const S = B.build(); { const s2 = B2.build(); s2.traverse(m => { m.castShadow = false; m.userData.nc = 1; }); G.add(s2); } for (const m of S.children) { m.userData.stat = 1; } G.add(S); this.stat = S;
    /* ----- things that move ----- */
    for (const m of def.move || []) { const o = PR.make(m.k, m.dye ? { dye: m.dye } : {}); o.traverse(q => q.userData.keep = 1); o.position.set(...m.at); o.scale.setScalar(m.s || 1); o.rotation.y = (m.r || 0) * Math.PI / 180; const w = new THREE.Group(); w.add(o); G.add(w); this.live.push({ o, m }); }
    /* ----- light ----- */
    const [kc, ki, kx, ky, kz] = L.key; const kd = new THREE.Vector3(kx, ky, kz).normalize(); this.kd = kd; for (const [q, e] of [[this.key, out ? [9.5, 7.6] : [8.2, 6.4]], [this.dyn, [7.4, 5.2]]]) { q.position.copy(kd).multiplyScalar(14).add(q === this.key ? new THREE.Vector3(0, 0, -1.4) : new THREE.Vector3(0, .3, 0)); q.target.position.set(0, q === this.key ? 0 : .3, q === this.key ? -1.4 : 0); q.target.updateMatrixWorld(); const c = q.shadow.camera; c.left = -e[0]; c.right = e[0]; c.top = e[1]; c.bottom = -e[1]; c.near = 2; c.far = 26; c.updateProjectionMatrix(); } this.key.color.set(kc); this.key.intensity = ki; this.keyI = ki; this.dyn.color.set('#000000'); this.dyn.intensity = 1e-4;
    const PT = []; if (lm && def.ll) for (const q of def.ll) PT.push([lm.x + q[0], q[1] + lm.y, lm.z + q[2], ...q.slice(3)]); for (const q of def.pts || []) if (PT.length < this.pts.length && !(lm && Math.abs(q[0] - lm.x) < lm.w / 2 && q[2] < -2.1 && def.ll)) PT.push(q); for (const g of glow.sort((a, b) => b.g[2] - a.g[2])) { if (PT.length >= this.pts.length) break; if (PT.some(q => Math.hypot(q[0] - g.x, q[2] - g.z) < 1.6)) continue; PT.push([g.x, Math.max(.4, g.y), Math.max(g.z, -3.0) + .25, g.g[1], g.g[2] * .62, g.g[3], g.g[4] || 0]); } this.PT = PT; this.pts.forEach((p, i) => { const q = PT[i]; if (q) { p.position.set(q[0], q[1], q[2]); p.color.set(q[3]); p.intensity = p.userData.i = q[4]; p.distance = q[5] || 8; p.userData.fl = q[6] || 0; } else { p.intensity = p.userData.i = 0; p.userData.fl = 0; } });
    this.beams = new THREE.Group(); G.add(this.beams); this.beams.visible = !!LVL.beam; { for (const b of def.beams || []) this.beams.add(DR.beam(b, kd, b[5] || kc, PR.U.uEx)); for (const g of glow) if (g.g[5] && !def.nocone) this.beams.add(DR.cone(g.x, g.y - .02, g.z, 1.0 * g.g[5], Math.min(2.2, g.y), g.g[1], g.g[5], PR.U.uEx)); }
    this.card = DR.lightCard(def.card, kd, hashS(key) + 1, GB, this.card); PR.WIND.value = def.wind ?? (out ? .9 : .12); this.gr = { sat: 1.06, con: 1, vig: .24, lift: [.003, .002, .004], gain: [1.01, 1, .985], ...def.gr };
    this.hot = []; for (const g of glow) { const h = HOT[g.k]; if (h) this.hot.push(['fire', g.x + Math.sin(g.r) * h[1], g.y - (GLOW[g.k][0] - h[0]) * g.s, g.z + (h[1] ? .12 : 0) - (/^(walltorch|fireplace|brick)/.test(g.k) ? .45 : 0) + h[1], h[2]]); }
    const du = this.dome.material.uniforms, D = L.dome; du.a.value.set(D[0]); du.b.value.set(D[1]); du.c.value.set(D[2]); const ds = this.ds = D[3] * (def.sky2 || (out ? .36 : .42)); du.s.value = ds; du.k.value.copy(kd); du.kc.value.set(kc).multiplyScalar(ki * .5); du.ind.value = out ? 0 : 1; const fg = def.fog || (out ? [D[1], 16, 44] : null); this.scene.fog = fg ? new THREE.Fog(new THREE.Color(fg[0]).multiplyScalar(ds * (fg[3] ?? 1.1)), fg[1], fg[2]) : null; this.scene.background = null;
    this.weather(def.fx); this.drift(LVL.air); return this;
  }
  // what stands outside the windows, seen through real openings
  yard(def, B, put, R) {
    const Y = yardOf(def);
    const toks = words(def.yard || Y[1]), gk = def.ygr || Y[0]; const gm = gk === 'sea' ? liquid('sea') : gk ? surf({ floor: 1, lawn: 0, ...{ lawn: { t: 'grass', r: .95, free: 1, n: 1.3 }, grass: { t: 'grass', mix: 'dirt', ma: .3, r: .95, n: 1.3 }, grassd: { t: 'grass', mix: 'leaves', ma: .5, r: .95, tint: '#f0d0a0' }, snow: { t: 'snow', r: .8, free: 1 }, dead: { t: 'dirt', mix: 'moss', ma: .4, r: .95, tint: '#9a90b8' }, road: { t: 'cobble', r: .5, wet: 1 }, sand: { t: 'sand', r: .95, free: 1 }, deck: { t: 'boards', r: .7 }, lava: { t: 'lava', r: .9 }, choc: { t: 'mud', r: .4 } }[gk] }) : null;
    const y = gk === 'sea' ? -1.6 : -.25; if (gm) { const m = new THREE.Mesh(plane(26, 14, 0, WZ0 - 7.3, 1), gm); m.position.y = y; m.receiveShadow = true; this.g.add(m); } else { const m = new THREE.Mesh(new THREE.PlaneGeometry(26, 16), skyCard('space')); m.rotation.x = -.9; m.position.set(0, -4, -10); this.g.add(m); }
    const used = []; for (const t of toks) { const o = tok(t); for (let i = 0, tr = 0; i < Math.ceil(o.n * (LVL.q ? 1 : .5)) && tr < 60; tr++) { const s = lerp(.8, 1.15, R()), q = PR.size(o.k), rr = Math.max(q[0], q[2]) * .4 * s, h = this.holes[R() * this.holes.length | 0], x = h.x + (R() - .5) * 3.4, z = WZ0 - .5 - rr - R() * 4.2; if (this.alc && Math.abs(x - this.alc.x) < this.alc.w / 2 + rr + .15 && z > WZ0 - .4 - this.alc.d - rr) continue; if (used.some(u => Math.hypot(u[0] - x, u[1] - z) < u[2] + rr)) continue; used.push([x, z, rr * .8]); B.add(o.k, rotM(x, y - .01, z, R() * TAU, s), { uo: R() }); i++; } }
  }
  // light the room by the room itself
  capture(R) {
    const S = this.scene; if (this.cr && this.cr.width !== LVL.env) { this.cr.dispose(); this.pm.dispose(); this.pm = null; } if (!this.pm) { this.pm = new THREE.PMREMGenerator(R); this.cr = new THREE.WebGLCubeRenderTarget(LVL.env, { type: THREE.HalfFloatType, generateMipmaps: false }); this.cc = new THREE.CubeCamera(.15, 90, this.cr); }
    for (const m of [...this.stat.children, ...this.obst.children]) m.castShadow = m.name !== 'glass' && m.name !== 'emit' && m.name !== 'water'; this.dynShow(false); this.life.g.visible = false; const sh = R.shadowMap; this.g.children.forEach(m => { if (m.isMesh && m.userData.cs === undefined) m.userData.cs = m.castShadow; if (m.isMesh) m.castShadow = m.userData.cs; }); this.key.shadow.needsUpdate = true; sh.needsUpdate = true; const keepT = R.getRenderTarget();
    const fog = S.fog; S.fog = null; this.cc.position.set(0, this.def.w ? 1.25 : 1.6, .3); BOX.pos.value.copy(this.cc.position); const box = BOX.on.value; BOX.on.value = 0; const D = this.dome.material.uniforms.kc.value.clone(); const old = this.env;
    const f = new THREE.Scene(); this.dome.removeFromParent(); f.add(this.dome); const e0 = this.pm.fromScene(f, .02); S.add(this.dome); S.environment = e0.texture; S.environmentIntensity = this.def.w ? .55 : .9; if (this.def.w) this.dome.material.uniforms.kc.value.multiplyScalar(.25);
    const once = LVL.q < 1; if (once) this.e1 = null; for (let i = once ? 1 : 0; i < 2; i++) { this.cc.update(R, S); const e = this.pm.fromCubemap(this.cr.texture); if (i) { this.env = e; } else { S.environment = e.texture; S.environmentIntensity = 1; this.e1 = e; } }
    if (this.e1) this.e1.dispose(); e0.dispose(); S.environment = this.env.texture; S.environmentIntensity = this.L.en * (this.def.en || 1); this.enI = S.environmentIntensity; if (old) old.dispose(); this.dome.material.uniforms.kc.value.copy(D); BOX.on.value = box; S.fog = fog; this.dynShow(true); this.life.g.visible = true; for (const m of [...this.stat.children, ...this.obst.children]) m.castShadow = false; this.g.children.forEach(m => { if (m.isMesh) m.castShadow = false; }); R.setRenderTarget(keepT); sh.needsUpdate = false;
  }
  dynShow(v) { if (this.onDyn) this.onDyn(v); }
  /* ----- air ----- */
  weather(fx) {
    if (this.air) { this.air = null; } if (!fx) return; const list = Array.isArray(fx) ? fx : [fx]; this.air = [];
    const K = { dust: [90, 0, '#ffe9c0', .012, .5], snow: [900, 1, '#ffffff', .030, .9], blizzard: [2600, 2, '#ffffff', .034, .9], rain: [1500, 3, '#a8c0d8', .016, .35], ember: [170, 4, '#ff8a2a', .022, 1], firefly: [46, 5, '#d8ff7a', .034, 1], bubble: [90, 6, '#e0f6ff', .055, .55], petal: [120, 7, '#ffd0de', .038, .95], leaf: [70, 7, '#e08a30', .050, .95], star: [70, 5, '#ffe6a0', .026, 1], conf: [240, 8, '#ffffff', .036, 1], spore: [90, 5, '#8affc8', .030, 1], steam: [16, 9, '#ffffff', .8, .05], fog: [18, 9, '#b8c0e0', 1.7, .085], smog: [18, 9, '#8ab07a', 1.6, .085], smoke: [16, 9, '#5a4a48', 1.7, .11] };
    for (const f of list) { const [n, k, c, sz, al] = K[f], g = new THREE.BufferGeometry(), R = rng(7 + k), p = new Float32Array(n * 3), q = new Float32Array(n * 4); for (let i = 0; i < n; i++) { p[i * 3] = lerp(-9, 9, R()); p[i * 3 + 1] = lerp(0, 5, R()); p[i * 3 + 2] = lerp(-5.5, 4.5, R()); for (let j = 0; j < 4; j++) q[i * 4 + j] = R(); } g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('q', new THREE.BufferAttribute(q, 4)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 30);
      const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: k === 4 || k === 5 ? THREE.AdditiveBlending : THREE.NormalBlending, defines: { K: k }, uniforms: { tT: T, c: { value: new THREE.Color(c) }, s: { value: sz }, a: { value: al }, hp: { value: 1000 }, lit: { value: 1 } }, vertexShader: `attribute vec4 q;uniform float tT,s,hp;varying vec4 v;varying float vl;
void main(){vec3 p=position;float t=tT;vl=1.;float z=s*(.6+.8*q.y);
#if K==0
p+=vec3(sin(t*.13+q.x*40.),sin(t*.17+q.y*30.),cos(t*.11+q.z*50.))*.7;p.y=mod(p.y+t*.02*q.w,3.2);vl=.4+.6*sin(t*.6+q.w*40.);
#elif K==1
p.y=5.-mod(5.-p.y+t*(.55+.4*q.x),5.);p.x+=sin(t*.7+q.y*20.)*.35+t*.0;p.z+=cos(t*.5+q.z*20.)*.3;
#elif K==2
p.y=5.-mod(5.-p.y+t*(1.6+1.2*q.x),5.);p.x=mod(p.x+9.+t*(4.5+3.*q.y),18.)-9.;p.z+=sin(t*1.2+q.z*20.)*.4;
#elif K==3
p.y=5.-mod(5.-p.y+t*(9.+3.*q.x),5.);p.x+=-(5.-p.y)*.16;
#elif K==4
p.y=mod(p.y+t*(.5+.9*q.x),4.);p.x+=sin(t*1.1+q.y*30.)*.4;p.z+=cos(t*.9+q.z*30.)*.3;vl=(1.-p.y/4.)*(.55+.45*sin(t*9.+q.w*50.));
#elif K==5
p.y=.3+2.*q.y;p+=vec3(sin(t*.4+q.x*40.),sin(t*.7+q.y*30.)*.4,cos(t*.35+q.z*50.))*.9;vl=pow(max(0.,sin(t*(1.+q.x)+q.w*40.)),2.);
#elif K==6
p.y=mod(p.y+t*(.35+.5*q.x),4.6);p.x+=sin(t*1.6+q.y*30.)*.12;z*=.4+q.z;
#elif K==7
p.y=5.-mod(5.-p.y+t*(.35+.25*q.x),5.);p.x+=sin(t*.9+q.y*20.)*.6;p.z+=cos(t*.7+q.z*20.)*.5;
#elif K==8
p.y=5.-mod(5.-p.y+t*(.6+.5*q.x),5.);p.x+=sin(t*1.9+q.y*20.)*.3;
#elif K==9
p.y=.10+.35*q.y;p.x=mod(p.x+9.+t*(.10+.12*q.x),18.)-9.;p.z=-3.1-3.4*q.z*q.z;
#endif
v=q;vec4 e=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*e;gl_PointSize=z*hp*projectionMatrix[1][1]/-e.z;
#if K==9
vl=smoothstep(8.6,6.,abs(p.x));gl_PointSize=min(gl_PointSize,900.);
#endif
}`, fragmentShader: `uniform vec3 c;uniform float a,tT,lit;varying vec4 v;varying float vl;void main(){vec2 p=gl_PointCoord-.5;float r=length(p),k=0.;vec3 o=c*lit;
#if K==3
k=smoothstep(.09,.0,abs(p.x-p.y*.16));
#elif K==6
k=smoothstep(.5,.46,r)*(.12+.9*smoothstep(.30,.48,r))+smoothstep(.10,.03,length(p+vec2(.16,.18)));o*=1.4;
#elif K==7
float w=tT*(1.+v.x)+v.y*30.;vec2 d=mat2(cos(w),sin(w),-sin(w),cos(w))*p;d.y*=1.7+sin(w*1.3)*.7;k=smoothstep(.40,.34,length(d*vec2(1.,1.3)));o*=.75+.5*v.w;
#elif K==8
float w=tT*(3.+4.*v.x)+v.y*30.;vec2 d=mat2(cos(w*.4),sin(w*.4),-sin(w*.4),cos(w*.4))*p;d.y/=max(.12,abs(cos(w)));k=step(abs(d.x),.36)*step(abs(d.y),.24);o=(.5+.5*cos(6.2832*(v.w+vec3(0.,.33,.67))))*1.3*lit;
#elif K==4||K==5
k=smoothstep(.5,0.,r);k*=k;o*=4.;
#elif K==9
k=smoothstep(.5,.0,r);
#else
k=smoothstep(.5,.15,r);
#endif
gl_FragColor=vec4(o,k*a*clamp(vl,0.,1.));}` }); const P = new THREE.Points(g, m); P.renderOrder = 8; P.userData.keep = 0; this.g.add(P); this.air.push(m); m.uniforms.lit.value = k === 4 || k === 5 ? 1 : clamp(this.keyI * .45 + .25, .3, 2.0); }
  }
  update(dt, ph) {
    const t = T.value; for (const p of this.pts) if (p.userData.fl) p.intensity = p.userData.i * (1 + p.userData.fl * (LVL.calm ? .15 : 1) * (Math.sin(t * 11 + p.position.x) * .35 + Math.sin(t * 23.7 + p.position.z) * .3 + Math.sin(t * 5.3) * .35)); if (this.air) for (const m of this.air) m.uniforms.hp.value = ph * .5;
    for (const { o, m } of this.live) { const a = m.a || {}; if (a.rx) o.rotation.x += a.rx * dt; if (a.ry) o.rotation.y += a.ry * dt; if (a.rz) o.rotation.z += a.rz * dt; if (a.bob) o.position.y = m.at[1] + Math.sin(t * (a.bf || 1) + m.at[0]) * a.bob; if (a.sw) o.rotation.z = Math.sin(t * (a.sf || 1) + m.at[0]) * a.sw; }
  }
}

// where the camera stands so the floor sits between the clock at the top and the fighter cards at the bottom
export const PITCH = 41 * Math.PI / 180, FOV = 25;
export function frameCam(cam, aspect, o = {}) {
  cam.fov = FOV; cam.aspect = aspect; const h = Math.tan(FOV * Math.PI / 360), p = o.pitch || PITCH, sp = Math.sin(p), cp = Math.cos(p), a = Math.min(aspect, 1.7778), D0 = 6.02 / (h * a) + 2.75 * Math.cos(PITCH), f = o.zoom || 1, D = D0 / f, foc = o.foc || 0, bot = -.765;
  // slide along the floor until the front edge meets the line above the cards
  let tz = 0; for (let i = 0; i < 12; i++) { const dz = 2.75 - tz, y = -dz * sp / ((D0 - dz * cp) * h); tz += (y - bot) * -1.6 * (D0 * h) / 3; }
  const hw = D * h * aspect, lim = Math.max(0, 7.2 - hw * .96), x = clamp((o.x || 0), -lim, lim) * foc, z = lerp(tz, clamp((o.z || 0) + .30, -1.5, tz + .6), foc);
  cam.position.set(x, sp * D, cp * D + z); cam.up.set(0, 1, 0); cam.lookAt(x, 0, z); cam.near = Math.max(.4, D - 11); cam.far = D + 34; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); return D;
}
