/* Produced by Jack Orville Rose Jr
   STUFFING SHOWDOWN BETA: all the sound of the game.
   Every tune, instrument, effect and room sound was made for this game from maths. No recordings and no borrowed tunes.
   How to use:  const audio = new SSAudio(() => settings);  audio.load('');  audio.init() on the first key or tap;  audio.update() every frame.
   Sound files: data/snd/snd.json (list), fx.bin (effects), ins.bin (instruments). If they are missing the old beeps play instead. */
(function () {
'use strict';
// ------------------------------------------------------------------
// 1. INSTRUMENTS   lo/hi: notes it plays well, c: its sweet spot, r: how long it rings after a note, h: 1 = can hold a note
// ------------------------------------------------------------------
const IN = {
  ubass: { lo: 28, hi: 55, c: 38, r: .10, v: 0.92, s: .04 }, ebass: { lo: 28, hi: 52, c: 38, r: .07, v: 0.82, s: .02 }, sbass: { lo: 28, hi: 52, c: 38, r: .06, v: 0.7, s: .02 }, tuba: { lo: 28, hi: 50, c: 38, r: .07, v: 0.86, s: .08, h: 1 },
  pizz: { lo: 43, hi: 88, c: 66, r: .2, v: 1.05, s: .22 }, nylon: { lo: 40, hi: 82, c: 62, r: .22, v: .95, s: .15, st: .014 }, twang: { lo: 40, hi: 82, c: 62, r: .16, v: .85, s: .14, st: .010 }, mando: { lo: 55, hi: 88, c: 74, r: .2, v: 1.0, s: .16, st: .012 },
  koto: { lo: 50, hi: 84, c: 69, r: .3, v: 1.0, s: .2, st: .016 }, sitar: { lo: 48, hi: 76, c: 64, r: .3, v: .95, s: .18 }, banjo: { lo: 50, hi: 78, c: 66, r: .15, v: .95, s: .12, st: .012 }, harp: { lo: 41, hi: 88, c: 69, r: .5, v: .85, s: .28, st: .024 },
  piano: { lo: 36, hi: 88, c: 68, r: .16, v: 1.0, s: .14 }, epiano: { lo: 43, hi: 82, c: 66, r: .18, v: .85, s: .16 }, marimba: { lo: 45, hi: 86, c: 69, r: .25, v: 1.1, s: .2 }, vibes: { lo: 53, hi: 86, c: 72, r: .3, v: .8, s: .24 },
  celesta: { lo: 60, hi: 94, c: 80, r: .4, v: .8, s: .26 }, musicbox: { lo: 66, hi: 92, c: 80, r: .5, v: .8, s: .28 }, glock: { lo: 72, hi: 94, c: 84, r: .5, v: .55, s: .25 }, steelpan: { lo: 55, hi: 88, c: 74, r: .22, v: .95, s: .2 },
  kalimba: { lo: 57, hi: 84, c: 72, r: .3, v: 1.0, s: .22 }, timpani: { lo: 36, hi: 52, c: 43, r: .4, v: 1.2, s: .25 }, bells: { lo: 55, hi: 82, c: 67, r: .8, v: .6, s: .35 },
  clarinet: { lo: 50, hi: 88, c: 72, r: .06, v: 0.92, s: .2, h: 1 }, bassoon: { lo: 34, hi: 66, c: 54, r: .06, v: 1.15, s: .18, h: 1 }, tenor: { lo: 46, hi: 76, c: 64, r: .06, v: 1.15, s: .18, h: 1 }, flute: { lo: 60, hi: 93, c: 79, r: .07, v: .85, s: .26, h: 1 },
  whistle: { lo: 72, hi: 92, c: 82, r: .07, v: .62, s: .28, h: 1 }, mute: { lo: 54, hi: 82, c: 70, r: .05, v: 1.1, s: .2, h: 1 }, brass: { lo: 41, hi: 76, c: 64, r: .08, v: 1.18, s: .26, h: 1 }, accordion: { lo: 48, hi: 86, c: 72, r: .06, v: .82, s: .16, h: 1 },
  organ: { lo: 36, hi: 84, c: 66, r: .08, v: .7, s: .34, h: 1 }, theremin: { lo: 55, hi: 86, c: 73, r: .14, v: .72, s: .34, h: 1 }, strings: { lo: 36, hi: 88, c: 67, r: .22, v: .85, s: .3, h: 1 }, fiddle: { lo: 55, hi: 88, c: 74, r: .07, v: 0.88, s: .22, h: 1 },
  choir: { lo: 48, hi: 80, c: 65, r: .28, v: .85, s: .36, h: 1 }, pad: { lo: 48, hi: 79, c: 62, r: .5, v: .8, s: .3, h: 1 }, glass: { lo: 60, hi: 84, c: 72, r: .4, v: .6, s: .4, h: 1 }, squeeze: { lo: 60, hi: 82, c: 71, r: .06, v: .8, s: .18, h: 1 }
};
// how loud and where each drum sits: [level, left to right]
const DR = {
  kick: [1.5, 0], kickr: [1.5, 0], kicke: [1.5, 0], snare: [.8, .04], snare2: [.8, .04], rim: [.6, .1], esnare: [.85, 0], brush1: [.5, .1], brush2: [.5, .05], tap1: [.55, .08], tap2: [.55, .08], hat1: [.33, .3], hat2: [.33, .3], hato: [.4, .3], ride: [.36, -.35], crash: [.5, -.3], splash: [.45, .35],
  tomh: [.9, .3], tomm: [.95, 0], toml: [1.1, -.3], tamb: [.42, .4], jingle: [.45, .35], whisk1: [.42, .42], whisk2: [.42, .42], shaker: [.36, .4], clap: [.65, -.1], snap: [.6, -.2], potl: [.6, -.35], potm: [.55, .2], poth: [.45, .4], lid: [.45, -.4], anvil: [.42, .35], tin: [.5, .3],
  spoon1: [.45, .35], spoon2: [.45, .4], glass1: [.4, -.4], glass2: [.4, -.35], woodh: [.5, .3], woodl: [.5, .2], clave: [.45, .35], board: [.7, -.2], bongoh: [.6, .3], bongol: [.7, .2], congas: [.6, .25], dum: [1.2, 0], tek: [.55, .15], tri: [.3, .45], zils: [.35, .4], gong: [.9, 0], gear: [.42, -.35], steam: [.3, .4], bell2: [.45, .3], rev: [.4, 0], zap: [.3, .3], ice1: [.35, .3], boom: [1.2, 0]
};
// ------------------------------------------------------------------
// 2. DRUM PATTERNS   drum pattern level.  X loud, x normal, o soft, g ghost, . quiet. Level: 0 calm, 1 fight, 2 danger, 3 last seconds
// ------------------------------------------------------------------
const KIT = {
  swing: { d: ['brush1 x.....x..... 0', 'tap1 ...x.....x.. 0', 'kick o..o..o..o.. 1', 'ride x..x.xx..x.x 1', 'hat1 ...x.....x.. 1', 'snare ..g..g..g.g. 1', 'spoon1 ..x..x..x..x 2', 'rim ......x..x.. 2', 'potm x.....x...x. 3', 'whisk1 .xx.xx.xx.xx 3'], f: [['snare ......x.xx.x', 'potl ...x.....x..'], ['tomh ......xx....', 'toml ........xxxx'], ['spoon1 ......xxxxxx', 'board ...x........']] },
  shuffle: { d: ['hat1 x.xx.xx.xx.x 0', 'rim ...x.....x.. 0', 'kickr x.....x.x... 1', 'snare ...X.....X.. 1', 'ride x..x.xx..x.x 1', 'clap ...x.....x.. 2', 'tamb ..x..x..x..x 2', 'potm x..x..x..x.. 3', 'snare2 ..g..g..g..g 3'], f: [['snare ......xxxxxx', 'kickr x..x........'], ['tomh ......xxx...', 'toml .........xxx'], ['snare x..x..x.xx.X']] },
  jazzhat: { d: ['ride x..x.xx..x.x 0', 'hat1 ...x.....x.. 0', 'kick o........o.. 1', 'brush2 x..x..x..x.. 1', 'snare ..g...g....g 1', 'rim .....x..x... 2', 'snap ...x.....x.. 2', 'spoon2 x.xx.xx.xx.x 3', 'tomm ........o.o. 3'], f: [['snare ......x..x.x', 'tomh ........x...'], ['brush1 ......xxxxxx', 'kick .........x.x']] },
  waltz: { d: ['tap1 ..x.x. 0', 'brush1 x..... 0', 'kick x..... 1', 'hat1 ..x.x. 1', 'snare ..o.og 1', 'tamb ..x.x. 2', 'spoon1 x.xxxx 2', 'potm x..... 3', 'whisk1 xxxxxx 3'], f: [['snare x.xxxx'], ['spoon1 x.xxxx', 'board x.....'], ['tomh x.x...', 'toml ...xxx']] },
  bouncy: { d: ['whisk1 .x.x.x.x 0', 'woodh x..x..x. 0', 'kick x...x... 1', 'clap ..x...x. 1', 'hat1 xxxxxxxx 1', 'glass1 ...x...x 2', 'tamb .x.x.x.x 2', 'snare2 ..x...xx 2', 'kick ..x...x. 3', 'spoon1 x.xxx.xxx.xxx.xx 3'], f: [['clap ....x.xx', 'woodl ....xxxx'], ['spoon1 ........xxxxxxxx', 'kick x...x.x.'], ['glass1 ....x.x.', 'glass2 .....x.x', 'tomh ....x.xx']] },
  jig: { d: ['shaker x.xx.x 0', 'dum x..o.. 0', 'kick x..x.. 1', 'tek ..x..x 1', 'tamb x.xx.x 1', 'spoon1 x.xxxx 2', 'clap ...x.. 2', 'bongoh ..x.xx 2', 'potm x..x.. 3', 'snare2 x.xx.x 3'], f: [['dum x.x...', 'tek ...xxx'], ['spoon1 xxxxxx'], ['tomh x.x...', 'toml ...x.x']] },
  tango: { d: ['tap1 ..x...x. 0', 'woodl x.....x. 0', 'kick x..xx.x. 1', 'snare x..gx.xg 1', 'rim ...x..x. 1', 'tamb ..x...x. 2', 'potl ....x... 2', 'spoon2 .x.x.x.x 2', 'snare2 ......xx 3', 'lid ..x...x. 3'], f: [['snare ........x.xxxxxx'], ['potl ....x...', 'potm .....x..', 'poth ......xx'], ['tomm ....x.x.', 'toml .....x.x']] },
  creep: { d: ['woodl x.....x... 0', 'gear ..x...x.x. 0', 'kick x.....x... 1', 'potm ....x...x. 1', 'hat1 x.x.x.x.x. 1', 'potl ......x... 1', 'board ...x..x..x 2', 'whisk1 .x.x.x.x.x 2', 'lid x......... 2', 'snare2 ....x...xx 3', 'spoon2 xxxxxxxxxx 3'], f: [['board ......x.xx', 'potl x.........'], ['woodh ......xxxx', 'gear xx.xx.....']] },
  frost: { d: ['ice1 x.....x...x..... 0', 'whisk1 ..x...x...x...x. 0', 'kick x.......x.x..... 1', 'rim ....x.......x... 1', 'hat1 x.x.x.x.x.x.x.x. 1', 'glass1 ......x.......x. 1', 'snap ....x.......x... 2', 'shaker xxxxxxxxxxxxxxxx 2', 'glass2 ..x..x....x..x.. 2', 'snare2 ....x..g.g..x... 3', 'tomm ..........x..x.. 3'], f: [['glass1 ........x.x.x.x.', 'glass2 .........x.x.x.x'], ['tomh ........x.x.....', 'toml ............x.xx'], ['ice1 ........xxxxxxxx']] },
  island: { d: ['shaker x.xxx.xxx.xxx.xx 0', 'bongoh ......x.......x. 0', 'bongol x..x....x..x.... 0', 'kick x.....x.x.....x. 1', 'clave x..x..x...x.x... 1', 'rim ....x.......x... 1', 'congas ....x..x....x..x 2', 'bell2 x.x.xx.xx.x.xx.x 2', 'snare2 ...x..x....x..x. 3', 'potm x...x...x...x... 3'], f: [['bongoh ........xxx.....', 'bongol ...........xxxxx'], ['congas x..x..x.x..x..xx'], ['tomh ........x.x.x...', 'toml .............xxx']] },
  shanty: { d: ['board x..... 0', 'tamb ...x.. 0', 'kick x..... 1', 'clap ...x.. 1', 'board x..x.x 1', 'shaker x.xx.x 1', 'potl x..... 2', 'snare2 ..xx.x 2', 'spoon1 xxxxxx 3', 'toml x....x 3'], f: [['board x.xx.x', 'potm ...x.x'], ['clap x..x.x', 'toml x.x...'], ['snare2 xxxxxx']] },
  latin: { d: ['shaker x.xxx.xxx.xxx.xx 0', 'clave ..x.x...x..x..x. 0', 'kick x...x...x...x... 1', 'bell2 x.x.x.xxx.x.x.xx 1', 'congas ....x..x....x.xx 1', 'bongoh x.xx..x.x.xx..x. 2', 'clap ....x.......x... 2', 'snare2 ...x..x...x.x... 3', 'tamb ..x...x...x...x. 3'], f: [['congas ........x.xxx.xx', 'tomh ........x.x.....'], ['bongoh ........xxxx....', 'bongol ............xxxx'], ['bell2 ........x..x..x.', 'snare2 ............xxxx']] },
  souk: { d: ['dum x.......x....... 0', 'tek ....x.......x... 0', 'zils ..............x. 0', 'dum x.x.....x....... 1', 'tek ......x...x.x.xx 1', 'tamb ..x...x...x...x. 1', 'zils ....x.......x... 1', 'bongoh ...x..x...x..x.. 2', 'clap ....x.......x... 2', 'kick x...x...x...x... 3', 'shaker xxxxxxxxxxxxxxxx 3'], f: [['tek ........xxxxxxxx', 'dum x...x...........'], ['tek x..x..x.x..x..xx'], ['zils ........x.x.x.x.', 'dum ........x...x...']] },
  city: { d: ['woodh ....x.......x... 0', 'hat1 x.x.x.x.x.x.x.x. 0', 'kickr x......x..x..... 1', 'snare ....x.......x... 1', 'shaker xxxxxxxxxxxxxxxx 1', 'spoon1 ..x...x...x...xx 2', 'woodl x..x..x....x..x. 2', 'clap ....x.......x..x 2', 'tomm ..........x..x.. 3', 'hato ..x...x...x...x. 3'], f: [['woodh ........xxx.....', 'woodl ...........xxxxx'], ['tomh ........xx......', 'toml ............xxxx'], ['snare ........x..x..xx']] },
  gears: { d: ['gear x.x.x.x 0', 'woodl x...... 0', 'kickr x...... 1', 'anvil ...x.x. 1', 'hat1 xxxxxxx 1', 'board x...x.. 1', 'steam ......x 2', 'snare2 ...x... 2', 'potl x...x.. 2', 'gear xxxxxxxxxxxxxx 3', 'tomm ....x.x 3'], f: [['anvil x.x.xxx', 'board x...x..'], ['potl ...x...', 'potm ....x..', 'poth .....xx'], ['snare2 ..x.xxx']] },
  orbit: { d: ['zap ......x......... 0', 'hat1 ..x...x...x...x. 0', 'kicke x.......x.....x. 1', 'esnare ....x.......x... 1', 'shaker x.xxx.xxx.xxx.xx 1', 'ice1 ......x...x..... 2', 'hato ..x...x...x...x. 2', 'clap ....x.......x..x 2', 'kicke x...x...x...x... 3', 'tomh ...x..x....x.x.. 3'], f: [['esnare ........x.x.xxxx'], ['zap ........x..x..x.', 'tomm ........x.x.x.xx']] },
  parade: { d: ['tap1 .x.x.x.x 0', 'woodh x...x... 0', 'kick x...x... 1', 'snare .xxx.xxx 1', 'lid x....... 1', 'tamb .x.x.x.x 1', 'hat2 xxxxxxxx 2', 'bell2 x...x..x 2', 'splash ....x... 2', 'snare2 x.xxx.xxx.xxxxxx 3', 'potm .x.x.x.x 3'], f: [['snare xxxxxxxxxxxxxxxx'], ['potl x..x....', 'potm ....x.x.', 'bell2 .......x'], ['tomh ....xx..', 'toml ......xx', 'splash x.......']] },
  disco: { d: ['hat1 ..x...x...x...x. 0', 'snap ....x.......x... 0', 'kicke x...x...x...x... 1', 'hato ..x...x...x...x. 1', 'clap ....x.......x... 1', 'shaker x.xxx.xxx.xxx.xx 1', 'congas ...x..x....x..x. 2', 'tamb ....x.......x... 2', 'esnare ....x.......x.xx 2', 'spoon1 xxxxxxxxxxxxxxxx 3', 'bell2 x.xx.xx.x.xx.xx. 3'], f: [['esnare ........x.x.xxxx', 'clap ............x.x.'], ['tomh ........xxx.....', 'toml ...........xx.xx'], ['congas ........x..x..xx', 'kicke x...x...........']] },
  royal: { d: ['dum x...o... 0', 'tamb ....x... 0', 'kick x...x... 1', 'snare x.xxx.xxx.xxx.xx 1', 'crash x....... 9', 'toml x..x..x. 2', 'lid ....x... 2', 'snare2 ....x..x 2', 'boom x....... 2', 'tomm .xx..xx. 3', 'potl ....x... 3'], f: [['snare ........xxxxxxxx', 'toml x...x...'], ['tomh ....x.x.', 'toml .....x.x', 'boom x.......'], ['dum ....x.xx', 'snare xxxxxxxxxxxxxxxx']] },
  ember: { d: ['toml x.....x..... 0', 'bongol ..x..x..x..x 0', 'dum x.....x..... 1', 'tomm ...x.x...x.x 1', 'bongoh x.xx.xx.xx.x 1', 'board ...x.....x.. 1', 'tomh .....x.....x 2', 'potl x..x..x..x.. 2', 'shaker xxxxxxxxxxxx 2', 'boom x..........  2', 'clap ...x.....x.. 3', 'toml x.xx.xx.xx.x 3'], f: [['tomh ......xxx...', 'toml .........xxx'], ['bongoh xxxxxx......', 'bongol ......xxxxxx'], ['board x..x..x..xxx']] },
  tea: { d: ['tap2 ..x...x. 0', 'tri x....... 0', 'kick x...x... 1', 'brush2 ..x...x. 1', 'tamb .x.x.x.x 1', 'woodh ...x..x. 1', 'spoon1 x.xxx.xxx.xxx.xx 2', 'snare ..x...x. 2', 'glass1 ......x. 2', 'snare2 .xxx.xxx 3', 'lid x....... 3'], f: [['spoon1 ....x.x.xxxxxxxx'], ['woodh ....xx..', 'woodl ......xx'], ['snare ........x.x.xxxx', 'tri x.......']] },
  bossa: { d: ['shaker x.xxx.xxx.xxx.xx 0', 'rim x..x..x...x..x.. 0', 'kick x..xx..xx..xx..x 0', 'tap1 ....x.......x... 0', 'hat1 ..x...x...x...x. 1', 'bongoh ......x.......xx 2'], f: [['rim ........x.x.xxxx']] },
  soft: { d: ['brush1 x...x... 0', 'tri x....... 0'], f: [['brush1 x.x.x.x.']] },
  hush: { d: ['tri x..... 9'], f: [['tri x.....']] },
  boss: { d: ['kickr x...x...x...x... 0', 'gear ..x...x...x...x. 0', 'kickr x..x..x.x..x..x. 1', 'snare ....x.......x... 1', 'hat2 x.x.x.x.x.x.x.x. 1', 'potl x.......x....... 1', 'toml ..x..x....x..x.. 2', 'snare2 ..g.x.g...g.x.xx 2', 'crash x............... 2', 'anvil ....x.......x... 3', 'tomm x.x.x.x.x.x.x.x. 3'], f: [['snare ........xxxxxxxx', 'toml x...x...x.......'], ['tomh ........xx..x...', 'toml ..........xx..xx'], ['potl ........x...x...', 'potm ..........x..xx.', 'snare2 ........xxxxxxxx']] },
  polka: { d: ['kick x...x... 0', 'tap1 ..x...x. 0', 'kickr x...x... 1', 'snare2 .x.x.x.x 1', 'hat1 xxxxxxxx 1', 'spoon1 .xxx.xxx 1', 'potm ..x...x. 2', 'potl x...x... 2', 'clap ..x...x. 2', 'poth .x.x.x.x 3', 'snare xxxxxxxx 3'], f: [['potl x..x....', 'potm ....x.x.', 'poth .....x.x'], ['snare2 x.x.x.x.xxxxxxxx'], ['spoon1 xxxxxxxxxxxxxxxx', 'lid x...x...']] },
  stomp: { d: ['boom x............... 0', 'ice1 ....x.....x..... 0', 'kickr x.........x..... 1', 'snare ........x....... 1', 'hat1 x...x...x...x... 1', 'lid ........x....... 1', 'toml ......x.......xx 2', 'anvil ....x.......x... 2', 'glass1 ..x...x...x...x. 2', 'snare2 ........x..x..xx 3', 'tomm x.x.....x.x..... 3'], f: [['toml ........x.x.xxxx', 'boom x...............'], ['glass1 ........xxxxxxxx', 'snare ........x...x...'], ['potl ........x..x..x.', 'boom ........x.......']] },
  courtly: { d: ['tamb ..x.x. 0', 'dum x..... 0', 'kick x..... 1', 'snare ..x.xx 1', 'tri x..... 1', 'tamb ..x.x. 1', 'boom x..... 2', 'lid ..x... 2', 'toml x..x.. 2', 'snare2 x.xxxx 3', 'glass1 xxxxxx 3'], f: [['snare xxxxxxxxxxxx'], ['tomh x.x...', 'toml ...x.x'], ['glass1 xxxxxx', 'dum x.x.x.']] }
};
// ------------------------------------------------------------------
// 3. THE TUNES   all written for this game. Each has parts A, B and C: [chords, tune].
//    Tune: letters are notes (c = middle C's octave above), ' up an octave, , down, - hold, . rest, | next bar.
//    p: the band. "who how pattern": b bass, c chords, a broken chords, p long chords. l= level it joins (0 calm .. 3 last seconds), x=1 calm only
// ------------------------------------------------------------------
const TH = {
  // ---------------- menus and story ----------------
  title: { n: 'Midnight in the Mixing Bowl', f: 'Menus', bpm: 108, sw: .64, m: 4, key: 5, sc: 'major', t: 'C', kit: 'swing', rv: 'room', lv: 1, ld: ['clarinet', 'celesta', 'mute'], form: 'ABACABA',
    A: ['C A7 Dm7 G7 C A7 Dm7,G7 C', "g, - e - . d c a, | c# - e - . . . . | f - e d . c a, c | b, - - - . . g, a, | c - e - . d e g | a - g e c# - - - | d f a f b, - d - | c - - - . . . ."],
    B: ['F Fm C/E A7 Dm7 G7 Em7,A7 Dm7,G7', "a - - g a - c' - | g# - - g g# - c' - | g - e - c - e g | a - - - g - e - | f - d f a - c' - | b - a - g - f - | g e d b, c# e g a | f - d - b, - - -"],
    C: ['Am Am E7 E7 Dm Am B7 G7', "e - - - a - - - | c' - b a - e - - | g# - - - b - - - | d' - c' b - g# - - | f - - - a - d' - | c' - a - e - - - | d# - f# - a - b - | g - . . f - d -"],
    p: ['ubass b walk v=.9', 'nylon c ...x.....x.. v=.42 pan=-.35', 'pizz a 0.2.1.3. v=.4 pan=.35 s=AC', 'pizz c ..x...x. v=.34 pan=.35 s=B', 'vibes p x v=.24 pan=-.2 s=BC'] },
  lobby: { n: 'Pick Your Plushie', f: 'Menus', bpm: 104, m: 4, key: -2, sc: 'major', t: 'C', kit: 'bossa', rv: 'room', lv: 1, ld: ['vibes', 'flute', 'marimba'], form: 'AABACBA',
    A: ['CM7 FM7 CM7 FM7 Em7 A7 Dm7 G7', ". e g - b - a g | - - e - c - - - | . e g - b - d' b | - - a - - - . . | . g b - d' - b g | - - c#' - a - - - | . f a - c' - a f | g - f - d - b, -"],
    B: ['FM7 FM7 Em7 Em7 Dm7 G7 CM7 Gm7,C7', "c' - - a - - c' - | e' - d' c' a - - - | b - - g - - b - | d' - c' b g - - - | a - - f - - a - | b - a g f - d - | e - g - b - - - | a# - g - e - c -"],
    C: ['Am7 D7 Am7 D7 Dm7 G7 Dm7 G7', "a, c e g - a - g | f# - - e d - - - | a, c e g - a c' a | b - - a f# - - - | d f a c' - d' - c' | b - - a g - - - | f - d - a, - c - | b, - - - . . . ."],
    p: ['ebass b R--5R--5 v=.85', 'epiano c x-----.x--..x-.. v=.42 pan=-.25', 'nylon a 0.2.3.1.2.3.1.2. v=.34 pan=.4', 'pad p x v=.2 s=BC'] },
  map: { n: 'Trail of Crumbs', f: 'Menus', bpm: 100, m: 4, key: 7, sc: 'major', t: 'C', kit: 'soft', rv: 'hall', lv: 1, ld: ['flute', 'fiddle', 'clarinet'], form: 'ABACAB',
    A: ['C G/B Am Em F C Dm G', "g - e - g - c' - | b - g - d - - - | c' - a - c' - e' - | d' - b - g - - - | a - f - a - c' - | g - e - c - d e | f - e - d - a - | g - - - - - . ."],
    B: ['Am F C G Am F G G', "e' - - d' c' - a - | c' - - b a - f - | g - - a g e c - | d - - e d - - - | e' - - d' c' - a - | c' - d' - e' - f' - | d' - - c' b - a - | g - - - . . . ."],
    C: ['F G Em Am F G C C', "a - - c' a - f - | b - - d' b - g - | g - b - e' - b - | c' - - - a - - - | f - a - c' - a - | g - b - d' - f' - | e' - d' - c' - g - | c' - - - - - . ."],
    p: ['nylon a 0.2.3.4.3.2.1.2. v=.55 pan=-.25', 'ubass b R-----5-R---a--- v=.75', 'pizz c ....x.......x... v=.25 pan=.35 s=BC', 'strings p x v=.24 pan=.1 s=BC', 'harp a 01234567 v=.26 pan=.4 s=B'] },
  cutscene: { n: 'Once Upon a Midnight', f: 'Menus', bpm: 84, m: 3, key: 2, sc: 'major', t: 'C', kit: 'hush', rv: 'hall', lv: 1, ld: ['musicbox', 'clarinet', 'flute'], form: 'ABACABA',
    A: ['C Em F G C Am Dm G', "g, - e - - d | b, - - - e - | c - - a, - c | d - - - - - | e - g - - e | c - - - a, - | f - e - d - | g - - - - -"],
    B: ['Am E/G# C/G F#m7b5 F C/E Dm G7', "c' - - b a - | b - - - g# - | g - - e c e | a - - - - - | a - - g f - | g - - - e - | f - d - a, - | b, - - - - -"],
    C: ['F C F C Dm Am D7 G7', "a - c' - f' - | e' - - - c' - | a - c' - f' - | g' - - - e' - | f' - d' - a - | c' - - - a - | f# - a - d' - | b - - - - -"],
    p: ['harp a 012345 v=.5 pan=-.2', 'strings p x v=.4 pan=.1', 'ubass b R----- v=.55', 'choir p x v=.2 s=C', 'celesta a ..4.5. v=.2 pan=.4 s=B'] },
  results: { n: 'Counting Stitches', f: 'Menus', bpm: 124, sw: .56, m: 4, key: -2, sc: 'major', t: 'C', kit: 'tea', rv: 'room', lv: 1, ld: ['piano', 'clarinet', 'mute'], form: 'AABACBA',
    A: ['C C G7 G7 G7 G7 C G7', "g a - c' - a g - | e - g - - - . . | f g - b - g f - | d - f - - - . . | f g - b - d' b - | a - g f - d - - | e - g - c' - - - | b - a - g - - -"],
    B: ['F F#dim7 C/G A7 D7 G7 C C', "a c' - f' - c' a - | a c' - d#' - c' a - | g c' - e' - c' g - | e a - c#' - a g - | f# a - d' - c' a - | g b - d' - f' d' - | c' - g - e - g - | c' - - - . . . ."],
    C: ['Am E7 Am E7 Dm Am D7 G7', "e - a - c' b a - | g# - b - e' - - - | a - c' - e' d' c' - | b - g# - e - - - | d' - - a f - a - | c' - - a e - a - | f# a c' d' - c' a - | b - g - d - - -"],
    p: ['tuba b R...5... v=.8', 'piano c ..x...x. v=.42 pan=-.2', 'banjo a 0123.12. v=.34 pan=.4 s=BC', 'pizz c ..x...x. v=.25 pan=.35'] },
  credits: { n: 'Back on the Shelf', f: 'Menus', bpm: 78, m: 4, key: 0, sc: 'major', t: 'C', kit: 'soft', rv: 'hall', lv: 1, ld: ['clarinet', 'strings', 'accordion'], form: 'ABACA',
    A: ['C Am F G C Am F,G C', "e - g c' - - b - a g - - | a - - e - - c - - - - - | a - g f - e f - a c' - - | b - - g - - d - - - - - | e - g c' - - d' - e' g' - - | e' - - c' - - a - - - - - | a - c' f - - b - d' g - - | c' - - - - - - - - . . ."],
    B: ['Am Em F C Dm A7 D7 G', "c' - - - - e' d' - c' b - a | g - - - - b e - - - - - | a - - - - c' a - g f - e | g - - - - e c - - - - - | f - - - - a d' - c' a - f | e - - - - a c#' - - - - - | d' - - - - c' a - f# d - f# | g - - - - - b - - d' - -"],
    C: ['F Fm C A7 Dm G7 C C', "c' - a f - a c' - f' e' - d' | c' - g# f - g# c' - f' d#' - d' | c' - g e - g c' - e' d' - c' | a - - c#' - - e' - - g - - | f - - a - - d' - - f' - - | e' - d' b - g f - d b, - d | c - e g - c' e' - d' c' - g | c' - - - - - - - - . . ."],
    p: ['piano a 012321012321 v=.5 pan=-.15', 'ubass b R-----5----- v=.75', 'strings p x v=.3', 'harp a 0..2..4..5.. v=.25 pan=.4 s=BC', 'musicbox a ......5..6.. v=.2 pan=.3 s=C'] },
  // ---------------- short tunes for winning and losing ----------------
  victory: { n: 'Golden Whisk!', f: 'Short tunes', bpm: 132, m: 4, key: 0, sc: 'major', t: 'C', kit: 'parade', rv: 'hall', lv: 2, once: 1, ld: ['brass', 'clarinet', 'glock'], form: 'A',
    A: ['C F,G C C', "g - e' - . d' c' a | c' d' - e' d' - g' - | e' - . g' e' . c' . | c'' - - - . . . ."], p: ['tuba b R...5... v=.9', 'strings p x v=.4', 'piano c x.x.x.x. v=.45', 'harp a 01234567 v=.4 pan=.4', 'timpani b x...x.xx v=.6'] },
  defeat: { n: 'Popped a Seam', f: 'Short tunes', bpm: 96, m: 4, key: 0, sc: 'major', t: 'C', kit: 'soft', rv: 'room', lv: 1, once: 1, ld: ['mute', 'bassoon', 'clarinet'], form: 'A',
    A: ['C7,B7 A#7,A7 Dm7,G7 C6', "g - . g f# - . . | f - . f e - . . | d - f - b, - d - | c - - - . . . ."], p: ['ubass b R...a... v=.9', 'nylon c x...x... v=.45 pan=-.3', 'pizz a ..2...1. v=.4 pan=.3'] },
  // ---------------- fights, one family per kind of room ----------------
  home: { n: 'Kettle\'s On', f: 'Cosy homes', bpm: 124, sw: .64, m: 4, key: 5, sc: 'major', t: 'C', kit: 'swing', rv: 'room', ld: ['clarinet', 'pizz', 'mute'], form: 'ABACABA',
    A: ['C6 C#dim7 Dm7 G7 Em7 A7 Dm7 G7', ". g a g e - g - | . a# - g e - - - | . f a c' a - f - | d - - - g a b d' | . e' - d' b - g - | c#' - a - g - e - | f a d' - c' - a f | g - - - . . . ."],
    B: ['FM7 Fm6 Em7 A7 Dm7 G7 C6 C7', "c' - a c' - - e' - | c' - g# c' - - d' - | b - g b - - d' - | c#' - - a - - - - | f - a - c' - d' e' | f' - d' - b - g - | a - g e - c d e | a# - - - g - - -"],
    C: ['Am7 D7 Gm7 C7 FM7 Fm6 D7 G7', "a . a c' . . . . | f# . f# a . . . . | a# . a# d' . . . . | e . e g . . . . | a c' e' - c' - a - | g# c' d' - c' - g# - | f# a c' - a - f# d | g - b - d' - - -"],
    p: ['ubass b R.....5..... v=.85 x=1', 'ubass b walk v=.95 l=1', 'nylon c ...x.....x.. v=.45 pan=-.35', 'pizz c ..x..x..x..x v=.3 pan=.38 l=1 s=AC', 'marimba a 0.21.32.13.2 v=.4 pan=.3 l=2', 'strings p x v=.22 l=2', 'glock a 4.....5..... v=.3 pan=-.4 l=3'] },
  musette: { n: 'Flour in the Air', f: 'Bakery', bpm: 172, m: 3, key: 0, sc: 'hmin', t: 'A', kit: 'waltz', rv: 'room', ld: ['accordion', 'clarinet', 'fiddle'], form: 'AABBAACCAABBA',
    A: ['Am Am E7 E7 E7 E7 Am Am,E7', "e a c' e' - c' | b - a - - - | g# b d' f' - d' | c' - b - - - | b d' f' g#' - f' | e' - d' - b - | c' b a e c e | a - - . . ."],
    B: ['C C G7 G7 Dm Am E7 Am', "g - e' - - d' | c' - g - e - | f - d' - - c' | b - g - d - | a - f' - - e' | e' - c' - a - | b c' b a g# b | a - - - - -"],
    C: ['F F C C G7 G7 C E7', "c' - - d' c' a | f - a - c' - | g - - a g e | c - e - g - | b - - c' b g | f - d - b, - | e g c' e' d' c' | b - g# - e -"],
    p: ['ubass b R..... v=.95', 'nylon c ..x.x. v=.5 pan=-.35', 'accordion c ..x.x. v=.28 pan=.35 l=1', 'pizz a 0.1.2. v=.35 pan=.3 l=1 s=BC', 'celesta a 012345 v=.26 pan=-.3 l=2', 'strings p x v=.26 l=2', 'glock a 4.5.6. v=.26 l=3'] },
  candy: { n: 'Sugar Rush', f: 'Sweets', bpm: 140, m: 4, key: 2, sc: 'major', t: 'C', kit: 'bouncy', rv: 'room', ld: ['marimba', 'celesta', 'flute'], form: 'ABACABCA',
    A: ['C D C D Em C D G7', "c' g e g c' - d' - | a - f# - d - - - | c' g e g c' - e' - | d' - a - f# - - - | e' b g b e' - d' - | c' - g - e - g - | a f# d f# a - c' - | b - g - d' - - -"],
    B: ['F G Em Am Dm G C C', "a . a c' . a f - | b . b d' . b g - | e . g b . g e - | a . c' e' . c' a - | f . a d' . a f - | g . b d' . f' d' - | e' d' c' g e g c' - | c' - - - . . . ."],
    C: ['Am F C G Am F C G', "e a - c' b a - - | f a - c' b a - - | e g - c' b c' - - | d' b - g d - - - | e a - c' d' e' - - | f' e' - c' a - - - | g c' - e' d' c' - - | b - d' - g' - - -"],
    p: ['ebass b R...5... v=.75 x=1', 'ebass b R.8.R.8. v=.8 l=1', 'pizz c ..x...x. v=.42 pan=-.35', 'epiano c x..x..x. v=.32 pan=.25 l=1', 'musicbox a 0.1.2.3.4.3.2.1. v=.3 pan=.4 l=1', 'glock a 0123432101234321 v=.24 pan=-.4 l=2', 'strings p x v=.26 l=2 s=BC', 'whistle p ....x--- v=.12 l=3'] },
  diner: { n: 'Blue Plate Boogie', f: 'Diner', bpm: 158, sw: .66, m: 4, key: -5, sc: 'mixo', t: 'C', kit: 'shuffle', rv: 'room', ld: ['tenor', 'twang', 'piano'], form: 'ABACBAA',
    A: ['C7 F7 C7 C7 F7 F7 C7 A7 D7 G7 C7 G7', "c d# e g a g e c | . . . . d# e . . | c d# e g a g c' - | . . . . a# - g - | c d# f g# a g# f d# | . . . . d# f . . | c d# e g a g e c | . . g - c#' - a - | d' - c' a f# - a - | g - f d b, - d - | c e g e a# - g - | b - a - g - - -"],
    B: ['C7 C7 C7 C7 F7 F7 C7 C7 G7 F7 C7 G7', ". g . g a# g . . | c' - . g . . . . | . g . g a# g . . | c' - . d#' e' - - - | . a . a c' a . . | d#' - . c' . . . . | . g . g a# g . . | c' - . g . . . . | b d' . b g - - - | a c' . a f - - - | g a# . g e - c - | g - - - g# a a# b"],
    C: ['F7 F7 C7 C7 D7 D7 G7 G7', "a . . . c' . . . | d#' . c' a . . . . | g . . . a# . . . | e' . c' g . . . . | f# . . . a . . . | c' . a f# . a c' . | d' - b - g - b - | d' f' - d' b - g -"],
    p: ['ubass b walk v=1', 'piano c ...x.....x.. v=.42 pan=-.25 x=1', 'piano c ..x..x..x..x v=.42 pan=-.25 l=1', 'twang c x.xx.x...... v=.3 pan=.35 l=1 s=AB', 'brass c x.....x..... v=.24 pan=.2 l=2', 'piano a 45.45.45.45. v=.3 pan=-.4 l=2', 'organ p x v=.14 l=3'] },
  folk: { n: 'Meadow Jig', f: 'Outdoors', bpm: 118, m: 2, key: 2, sc: 'major', t: 'C', kit: 'jig', rv: 'room', ld: ['fiddle', 'whistle', 'accordion'], form: 'AABBAACCAABBA',
    A: ['C C G G Am F G G', "g c' e' d' c' b | c' - g e - g | b d' g' f' d' b | d' - - b - g | a c' e' d' c' a | c' - a f - a | g b d' f' e' d' | b - g d' - -"],
    B: ['Am Am G G F C Dm G', "e' - a c' b a | e' d' c' a - - | d' - g b a g | d' c' b g - - | c' - f a g f | e g c' e' - c' | d' c' a f - a | g - b d' - b"],
    C: ['C F C G Am F G C', "e - g c' - g | a - c' f' - - | e' - c' g - e | d - g b - - | c' - a e' - c' | a - f c' - a | b c' d' g - b | c' - - c' - -"],
    p: ['ubass b R..5.. v=.9', 'nylon c x.xx.x v=.48 pan=-.35', 'banjo a 012312 v=.36 pan=.38 l=1', 'mando c ..x..x v=.3 pan=.2 l=1 s=BC', 'accordion p x v=.2 l=2', 'flute a 4..5.. v=.2 l=3'] },
  spook: { n: 'Moth-Eaten Tango', f: 'Haunted', bpm: 116, m: 4, key: -2, sc: 'hmin', t: 'A', kit: 'tango', rv: 'hall', ld: ['bassoon', 'fiddle', 'theremin'], form: 'ABACABA',
    A: ['Am Am E7 E7 E7 E7 Am Am,E7', "e - - - . e d# e | f - e - c - a, - | d - - - . d c# d | e - d - b, - g#, - | b - - - . b a# b | d' - b - g# - e - | a . e . c . e . | a - - - . . . ."],
    B: ['Dm Am E7 Am Dm Am B7 E7', "f' - - e' d' - a - | c' - - b a - e - | d' - - c' b - g# - | a b c' d' e' - - - | f' - a' - f' - d' - | e' - - c' a - - - | d#' - f#' - d#' - b - | e' - - - g# - b -"],
    C: ['F E7 F E7 Dm A#M7 Bm7b5 E7', "a . c' . a . . . | g# . b . g# . . . | c' . f' . c' . . . | b . e' . b . . . | a - f - d - f - | d - f - a# - - - | a - - f d - b, - | e - - g# b - - -"],
    p: ['ubass b R..5R.a. v=.95', 'pizz c x..x..x. v=.42 pan=-.3', 'accordion c x.x.x.xx v=.28 pan=.35 l=1', 'organ p x v=.2 l=1 s=C', 'mando a 0123210. v=.3 pan=.35 l=1 s=AB', 'strings c x--.x--. v=.3 l=2', 'celesta a 6.5.4.5. v=.24 pan=-.4 l=2', 'choir p x v=.26 l=3'] },
  creep: { n: 'Bubble and Squeak', f: 'Witch kitchens', bpm: 138, m: 5, key: 0, sc: 'hmin', t: 'A', kit: 'creep', rv: 'cave', ld: ['bassoon', 'theremin', 'marimba'], form: 'ABACABA',
    A: ['Am Am F Am Dm Am E7 E7', "a, - c - e - d# - e - | . . . . c - b, - a, - | a, - c - f - e - d# - | e - - - - - . . . . | d - f - a - g# - a - | . . . . e - d# - c - | b, - d - g# - f - d - | e - - - - - . . . ."],
    B: ['F F Am Am B7 B7 E7 E7', "c' - - - - - a - g# - | a - - - f - - - . . | e' - - - - - c' - b - | c' - - - a - - - . . | d#' - - - - - b - a - | b - f# - d# - f# - a - | g# - - - b - d' - f' - | e' - - - - - . . . ."],
    C: ['Dm Am Dm Am A# A# E7 E7', "a . a . f . d . . . | e . e . c . a, . . . | d' . d' . a . f . . . | c' . c' . a . e . . . | d' - a# - f - d - f - | a# - - - - - a - g# - | b - g# - e - g# - b - | d' - c' - b - g# - e -"],
    p: ['ubass b R..R..5.a. v=.95', 'marimba a 0.12.13.2. v=.46 pan=-.3', 'pizz c ......x.x. v=.36 pan=.35 l=1', 'kalimba a 3.4.5.4.3. v=.3 pan=.4 l=1 s=BC', 'tuba b R.....R... v=.5 l=2', 'glass p x v=.26 l=2', 'strings c x-x-x-x-x- v=.26 l=3'] },
  frost: { n: 'Frost on the Window', f: 'Ice', bpm: 112, m: 4, key: 2, sc: 'minor', t: 'A', kit: 'frost', rv: 'hall', ld: ['celesta', 'flute', 'strings'], form: 'ABACABA',
    A: ['Am Em Am D Am Em F E', "a - e' - d' - c' b | b - - - g - - - | a - e' - d' - f#' e' | d' - - - a - - - | c' - e' - a' - g' e' | g' - - - e' - b - | c' - a - f - a - | g# - b - e' - - -"],
    B: ['F G Am Em F G C E7', "f' - - e' c' - a - | g' - - f' d' - b - | e' - - d' c' - a - | b - - - g - e - | a - c' - f' - e' c' | d' - b - g - b d' | e' - - - c' - g - | g# - b - d' - - -"],
    C: ['Dm Am Dm Am Bm7b5 E Am Am', "d' a f a d' a f a | e' c' a c' e' c' a c' | f' d' a d' f' d' a d' | e' - - - - - . . | d' b f b d' b f b | e' b g# b e' b g# b | c' a e a c' a e a | a - - - - - . ."],
    p: ['harp a 0.1.2.3.4.3.2.1. v=.48 pan=-.3', 'ubass b R-----5- v=.75 x=1', 'ebass b R..R..5. v=.85 l=1', 'glass p x v=.24 pan=.2', 'pizz a 0.2.1.3. v=.38 pan=.38 l=1', 'strings p x v=.3 l=1', 'musicbox a 4567654345676543 v=.22 pan=.4 l=2', 'brass c x--.--x- v=.2 l=2', 'choir p x v=.3 l=3'] },
  island: { n: 'Coconut Shuffle', f: 'Island', bpm: 122, m: 4, key: 5, sc: 'major', t: 'C', kit: 'island', rv: 'room', ld: ['steelpan', 'marimba', 'flute'], form: 'ABACABA',
    A: ['C F G C C F G C', "e - g - - e c - | f - a - - f c - | d - g - b - a g | e - - - g - - - | e - g - - c' g - | a - c' - - a f - | g a b - d' - b g | c' - - - . . . ."],
    B: ['F C G C F C D7 G', "a a - c' - a - - | g g - c' - g - - | f f - b - f - - | e e - g - c' - - | a a - c' - f' - - | e' - c' - g - e - | f# - a - d' - c' a | b - g - d' - - -"],
    C: ['Am Em F C Dm G Em,A7 Dm,G', "c' - b a - e - - | b - a g - e - - | a - g f - c - - | e - g - c' - - - | d' - c' a - f - - | b - a g - f d - | e g b g c#' - a - | f a d' a b - g -"],
    p: ['ebass b R..5..8. v=.9', 'nylon c ..x...x...x...xx v=.45 pan=-.35', 'marimba a 0.21.2.10.21.2.1 v=.36 pan=.35 l=1', 'brass c ......x.x....... v=.24 l=2', 'steelpan c ..x...x. v=.24 pan=.4 l=2', 'epiano p x v=.24 l=1', 'whistle a 4...5... v=.14 l=3'] },
  shanty: { n: 'Barnacle Stomp', f: 'Sea', bpm: 104, m: 2, key: 5, sc: 'minor', t: 'A', kit: 'shanty', rv: 'room', ld: ['accordion', 'fiddle', 'whistle'], form: 'AABBAACCABBA',
    A: ['Am G Am Em Am G F,G Am', "a - a a b c' | b - g d - g | a - a c' d' e' | b - g e - - | c' - c' c' d' e' | d' - b g - b | a - f g - b | a - - a - -"],
    B: ['C G Am Em F C E7 E7', "e' - e' e' d' c' | d' - b g - - | c' - c' c' b a | b - g e - - | a - f a - c' | g - e c' - g | g# - b d' c' b | e' - - e - -"],
    C: ['Dm Am Dm Am F G E7 Am', "f' - d' a - d' | e' - c' a - - | f' - d' a - f | e - a c' - - | a c' f' e' c' a | b d' g' f' d' b | g# b e' d' b g# | a - - a - -"],
    p: ['tuba b R..5.. v=.8', 'nylon c x.xx.x v=.42 pan=-.35', 'banjo a 0.21.2 v=.36 pan=.38 l=1', 'bassoon b R.R5.5 v=.4 l=1', 'choir c x--x-- v=.34 l=2', 'strings p x v=.26 l=2', 'mando a 345345 v=.28 pan=.3 l=3'] },
  fiesta: { n: 'Plaza at Midnight', f: 'Street food', bpm: 108, m: 4, key: 7, sc: 'major', t: 'C', kit: 'latin', rv: 'room', ld: ['mute', 'marimba', 'accordion'], form: 'ABACABA',
    A: ['C C G7 G7 G7 G7 C C', "g - - g a g e - | g - c' - e' - - - | f - - f g f d - | f - b - d' - - - | b - - b c' b g - | f' - d' - b - g - | e' d' c' - g - e - | c' - - - . . . ."],
    B: ['F C G7 C F C D7 G7', "a . c' f' - c' a - | g . c' e' - c' g - | b . d' f' - d' b - | c' - g - e - - - | a . c' f' - a' f' - | e' - c' - g - c' - | d' c' a f# - a d' - | b - - - g - - -"],
    C: ['Am E7 Am E7 Dm Am E7 G7', "e' - d' c' - b a - | g# - a b - - - - | c' - b a - g# a - | b - c' d' - - - - | f' - e' d' - c' a - | e' - d' c' - a e - | g# - b - d' - f' - | d' - b - g - - -"],
    p: ['ubass b R..5R.5. v=.95', 'nylon c x..xx.x.x..xx.x. v=.42 pan=-.35', 'accordion c ..x...x. v=.26 pan=.35 l=1', 'piano a 0.213.2.0.213.2. v=.36 pan=.25 l=1', 'brass c x..x..x......... v=.28 l=2', 'mando a 0123210121232101 v=.26 pan=.4 l=2', 'strings p x v=.2 l=3'] },
  souk: { n: 'Saffron Lane', f: 'Spice markets', bpm: 112, m: 4, key: 3, sc: 'hijaz', t: 'A', kit: 'souk', rv: 'room', ld: ['sitar', 'flute', 'fiddle'], form: 'ABACABA',
    A: ['A A A# A Dm A A# A', "a - - a# a - g - | a - c#' - d' c#' a# - | a# - - d' a# - a - | a - - - . . e g | a - d' - e' f' e' d' | c#' - d' e' c#' - a# - | d' c#' a# - a# a g - | a - - - . . . ."],
    B: ['Dm Gm Dm A Dm Gm A# A', "d' - f' - e' d' - - | a# - d' - c' a# - - | a - d' - f' e' d' - | c#' - - - e' - - - | f' - a' - g' f' e' d' | d' - g' - f' d' a# - | d' - f' - d' - a# - | c#' - a# - a - - -"],
    C: ['A Gm A Gm F Gm A# A', "e' . e' f' e' d' c#' - | d' . a# . g . . . | c#' . c#' d' c#' a# a - | a# . g . d . . . | a - c' - f' - c' - | a# - d' - g' - d' - | f' d' a# - f d a# - | a - - - . . . ."],
    p: ['nylon a 0..02.0.0..02.1. v=.5 pan=-.3', 'ubass b R...R.5. v=.85', 'pad p x v=.26', 'mando a 0.1202.10.1202.1 v=.32 pan=.38 l=1', 'pizz c x..x..x. v=.32 pan=.2 l=1 s=BC', 'strings p x v=.3 l=2', 'sitar a 4...5.4. v=.26 pan=-.4 l=2', 'brass c x......x v=.2 l=3'] },
  lantern: { n: 'Lantern Street', f: 'Noodle bars', bpm: 116, m: 4, key: -3, sc: 'minor', t: 'A', kit: 'city', rv: 'room', ld: ['koto', 'flute', 'epiano'], form: 'ABACABA',
    A: ['Am7 FM7 G Em7 Am7 FM7 G Am7', "a - - g a - c' - | d' - c' a - g e - | g - - e g - a - | b - - - - - . . | a - - c' d' - e' - | g' - e' d' - c' a - | d' - - b g - a b | a - - - - - . ."],
    B: ['Dm7 G CM7 FM7 Dm7 Em7 Am7 Am7', "f' - d' - a - d' - | d' - b - g - - - | e' - c' - g - c' - | c' - a - e - - - | d' - f' - a' - f' d' | e' - d' b - g - - | a - c' - e' - d' c' | a - - - . . . ."],
    C: ['F G Am Am F G Esus4 E7', "c' . a . c' . d' . | d' . b . d' . e' . | e' a' g' e' d' c' a g | a - - - . . . . | c' . a . c' . d' . | d' . b . d' . g' . | e' - - d' b - a - | g# - - - b - - -"],
    p: ['ebass b R.....R...8.5... v=.95', 'epiano c x--..x-.....x-.. v=.38 pan=-.25', 'marimba a 0.2.3.2.1.2.3.2. v=.36 pan=.35 l=1', 'twang c ....x.......x..x v=.26 pan=.4 l=1', 'pad p x v=.22', 'koto a 4.3.2.3.4.3.2.1. v=.26 pan=-.4 l=2', 'strings p x v=.24 l=2', 'glock a 4..5..6. v=.2 l=3'] },
  olive: { n: 'Olive Terrace', f: 'Trattoria', bpm: 134, m: 2, key: -5, sc: 'hmin', t: 'A', kit: 'jig', rv: 'room', ld: ['mando', 'accordion', 'clarinet'], form: 'AABBAACCAABBAACC',
    A: ['Am Am Dm Am E7 E7 Am E7', "e' c' a e' c' a | e' f' e' c' - a | f' d' a f' e' d' | e' - - c' - - | d' b g# d' b g# | d' e' d' b - e | c' b a e a c' | b - - e' - -"],
    B: ['C C G7 G7 G7 G7 C E7', "g - e' e' d' c' | g - e' e' d' e' | f' - d' b c' d' | d' - - b - - | g - d' d' c' b | g - d' d' e' f' | e' d' c' g - e | g# - b e' - -"],
    C: ['F C G7 C F C E7 Am', "a c' f' f' e' d' | c' - g e - g | b d' f' f' e' d' | e' - c' g - - | a c' f' a' g' f' | e' - c' g - c' | b e' d' b - g# | a - - a - -"],
    p: ['ubass b R..5.. v=.95', 'nylon c ..x..x v=.48 pan=-.35', 'nylon c x.xx.x v=.3 pan=-.1 l=1', 'mando a 210210 v=.3 pan=.38 l=1 s=BC', 'accordion p x v=.2 pan=.3 l=1', 'tuba b R..... v=.45 l=2', 'clarinet a 345345 v=.2 l=2', 'glock a 4..5.. v=.24 l=3'] },
  gears: { n: 'Clockwork Conveyor', f: 'Machines', bpm: 168, m: 3.5, key: 0, sc: 'dorian', t: 'A', kit: 'gears', rv: 'room', ld: ['clarinet', 'bassoon', 'mute'], form: 'ABACABACAB',
    A: ['Am Am D D F G Am Am', "a - e a - b c' | b - a e - - - | a - f# a - d' c' | b - a f# - - - | a - f a - c' f' | d' - b g - b d' | c' - b a - g e | a - - . . . ."],
    B: ['C G Am Em F C D E', "e' - c' g - c' e' | d' - b g - - - | c' - a e - a c' | b - g e - - - | a - c' f' - e' c' | g - c' e' - d' c' | a - d' f#' - e' d' | e' - b g# - - -"],
    C: ['Am D Am D Dm G E E', "a a . e e . . | f# f# . a a . . | c' c' . a a . . | d' d' . f#' f#' . . | f' - d' a - d' f' | g' - d' b - g b | e' - b g# - b e' | d' - - - - - -"],
    p: ['pizz a 0121321 v=.46 pan=-.3', 'sbass b R..R.R. v=.8', 'tuba b R...... v=.5 l=1', 'marimba a 2.3.2.4 v=.34 pan=.35 l=1', 'twang c x..x... v=.26 pan=.4 l=1 s=BC', 'brass c x..x.x. v=.24 l=2', 'glock a 6..5.4. v=.24 pan=-.4 l=2', 'strings p x v=.24 l=3'] },
  orbit: { n: 'Crumbs in Orbit', f: 'Space', bpm: 108, m: 4, key: 0, sc: 'major', t: 'G', kit: 'orbit', rv: 'cave', ld: ['theremin', 'vibes', 'flute'], form: 'ABACABA',
    A: ['C C D D Bm Bm Em Em', "g - - - - - f# e | d' - - - - - b - | a - - - - - g f# | e' - - - - - d' - | f#' - - - d' - b - | c#' - - - - - . . | b - - - g - e - | b - - - - - . ."],
    B: ['Am7 Bm7 C D Am7 Bm7 C B7', "c' - e' - g' - e' c' | b - d' - f#' - - - | e' - - d' e' - g' - | f#' - - - a' - - - | g' - e' - c' - a - | f#' - d' - b - - - | e' - c' - g - c' - | d#' - - - f#' - - -"],
    C: ['Em A Em A C G F#m7b5 B7', "e b e' b g b e' g' | e a c#' a e a c#' e' | g b e' b g' e' b g | a c#' e' - - - . . | c' - g - e - g - | b - d' - g' - - - | a - c' - f#' - e' - | d#' - - - b - - -"],
    p: ['pad p x v=.4', 'epiano a 0.2.3.2.4.2.3.2. v=.36 pan=-.3', 'sbass b R------- v=.7 x=1', 'sbass b R.RR..R.R.RR.8.. v=.85 l=1', 'celesta a 0.4.2.5.3.4.2.6. v=.26 pan=.4 l=1', 'choir p x v=.22 l=2', 'marimba a 0123012301230123 v=.26 pan=.3 l=2', 'strings p x v=.26 l=3'] },
  bigtop: { n: 'Tumble and Juggle', f: 'Big top', bpm: 152, m: 4, key: -2, sc: 'major', t: 'C', kit: 'parade', rv: 'hall', ld: ['clarinet', 'brass', 'glock'], form: 'ABACABCA',
    A: ['C C Dm Dm G7 G7 C,G7 C', "c e g - e g c' - | b - a - g - - - | d f a - f a d' - | c' - b - a - - - | b d' f' - d' b g - | a - b - c' - d' - | e' - c' - d' - b - | c' . g . c' . . ."],
    B: ['Am E7 Am E7 F C D7 G7', "a . a c' b a g# a | b - e - - - - - | c' . c' e' d' c' b c' | d' - g# - - - - - | f' - c' - a - f - | e' - c' - g - e - | f# g a d' c' a f# d | g - - - g a b d'"],
    C: ['F F C C G7 G7 C C7', "a - - f a c' f' - | e' - d' - c' - - - | g - - e g c' e' - | d' - c' - g - - - | f - - d f b d' - | c' - b - a - g - | e g c' g e' c' g' - | a#' - g' - e' - c' -"],
    p: ['tuba b R...5... v=1', 'accordion c ..x...x. v=.36 pan=-.3', 'banjo c .x.x.x.x v=.3 pan=.38 l=1', 'brass c ..x...x. v=.26 pan=.15 l=1', 'glock a 0.2.1.3. v=.22 pan=.4 l=1 s=BC', 'piano a 0123210123210123 v=.26 pan=-.4 l=2', 'strings p x v=.22 l=2', 'whistle a 4.5.6.5. v=.14 l=3'] },
  glitter: { n: 'Glitterball', f: 'Dance floor', bpm: 120, m: 4, key: 0, sc: 'dorian', t: 'A', kit: 'disco', rv: 'room', ld: ['tenor', 'epiano', 'brass'], form: 'ABACABA',
    A: ['Am7 D7 Am7 D7 FM7 G Am7 Am7', "a . . a . c' . a g - e - . . . . | f# . . a . c' . a f# - - - . . . . | a . . a . c' . d' e' - c' - . . . . | d' - - c' . a . f# a - - - . . . . | c' . . c' . d' . e' c' - a - . . . . | b . . b . d' . b g - - - . . . . | e' - - d' . c' . a g - a - . . . . | a - - - . . . . . . . . . . . ."],
    B: ['FM7 Em7 Dm7 Am7 FM7 Em7 Dm7 E7', "a - c' - e' - - - | g - b - d' - - - | f - a - c' - e' - | e' - - - - - . . | a - c' - f' - e' - | d' - b - g - b - | a - f - d - f - | g# - b - d' - e' -"],
    C: ['Dm7 G7 CM7 A7 Dm7 G7 CM7 E7', "d' - c' a - f - - | b - a g - d - - | e - g b - d' - - | c#' - b a - e - - | f' - e' d' - a - - | d' - c' b - g - - | b - g e - g b d' | e' - d' b - g# - -"],
    p: ['ebass b R...R...R...5... v=.8 x=1', 'ebass b R.8.R.8.R.8.5.a. v=.92 l=1', 'epiano c x-....x-..x-.... v=.36 pan=-.25', 'twang c ..xx..x...xx..x. v=.26 pan=.4 l=1', 'strings p x v=.26 l=1 s=BC', 'brass c ......x.......xx v=.28 l=2', 'marimba a 0.2.1.3.0.2.1.3. v=.26 pan=-.4 l=2', 'glock a 4567 v=.2 l=3'] },
  castle: { n: 'Banquet of Crowns', f: 'Castles', bpm: 112, m: 4, key: -2, sc: 'minor', t: 'A', kit: 'royal', rv: 'hall', ld: ['brass', 'strings', 'flute'], form: 'ABACABA',
    A: ['Am G F E Am G F,G A', "a - - e a - b - | b - - g d' - - - | c' - - a f - a - | g# - - - b - - - | a - - e c' - d' - | e' - - d' b - g - | a - f - b - g - | a - - - - - - -"],
    B: ['C G Am Em F C Dm E', "e' - - d' c' - g - | d' - - - b - g - | c' - - b a - e - | g - - - b - - - | a - b c' f' - - - | e' - d' c' g - - - | f' - e' d' a - d' - | b - - - e' - - -"],
    C: ['F G C Am Dm G C,F E', "c' c' c' - a - f - | d' d' d' - b - g - | e' e' e' - c' - g - | a - - - c' - e' - | f' - d' - a - d' f' | g' - - f' d' - b - | e' - c' - f' - c' - | e' - - - g# - b -"],
    p: ['strings c x-xxx-xx v=.42 pan=-.2', 'tuba b R---5--- v=.75', 'harp a 0123456. v=.32 pan=.4', 'timpani b R.....RR v=.6 l=1', 'organ p x v=.22 l=1', 'pizz a 0.1.2.1. v=.3 pan=.35 l=1 s=BC', 'brass c x--.x-x- v=.26 l=2', 'bells a 3....... v=.3 l=2', 'choir p x v=.34 l=3'] },
  ember: { n: 'Drums Under the Mountain', f: 'Fire and jungle', bpm: 128, m: 4, key: -3, sc: 'minor', t: 'A', kit: 'ember', rv: 'cave', ld: ['marimba', 'bassoon', 'brass'], form: 'ABACABA',
    A: ['Am Am G Am Am F G Am', "a - a . . a c' - a g - e | a - - . . . . . . e - g | b - b . . b d' - b a - g | a - - . . . . . . . . . | a - a . . a e' - d' c' - a | c' - - . . . a - - f - - | g - b d' - b g - b d' - g' | e' - - - - - . . . . . ."],
    B: ['Dm Am Dm Am F G Am E7', "d' - - - - f' a - - d' - - | c' - - - - e' a - - - - - | d' - - - - a' f' - - d' - - | e' - - - - - . . . . . . | c' - a f - a c' - d' f' - - | d' - b g - b d' - e' g' - - | e' - - c' - - a - - e - - | g# - - b - - e' - - - - -"],
    C: ['Am A# Am A# Dm F E E', "a . . a . . . . . c' - a | a# . . a# . . . . . d' - a# | c' . . c' . . . . . e' - c' | d' . . d' . . . . . f' - d' | a - d' f' - d' a - d' f' - a' | c' - f' a' - f' c' - - - - - | e' - - - - - d' - - - - - | b - - g# - - e - - - - -"],
    p: ['ubass b R..R.RR..5.a v=.95', 'kalimba a 0.12.10.12.1 v=.42 pan=-.35', 'tuba b R.....R..... v=.6 l=1', 'pizz c ...x.....x.. v=.34 pan=.35 l=1', 'nylon a 012012012012 v=.3 pan=.2 l=1 s=BC', 'brass c x....x...... v=.3 l=2', 'strings c x--x--x--x-- v=.26 l=2', 'choir c x-----x----- v=.34 l=3'] },
  nightjazz: { n: 'Last Bus Home', f: 'Late night', bpm: 134, sw: .65, m: 4, key: 0, sc: 'minor', t: 'A', kit: 'jazzhat', rv: 'room', ld: ['mute', 'vibes', 'tenor'], form: 'ABACABA',
    A: ['Am7 D7 Gm7 C7 FM7 Bm7b5,E7 Am7 E7', ". e g a - c' - - | . c' - a f# - - - | . d f g - a# - - | . a# - g e - - - | . c e g - a - c' | b - a f e - g# - | a - - - . e g e | d - c - b, - - -"],
    B: ['Dm7 G7 CM7 FM7 Bm7b5 E7 Am7 A7', "f' - - d' a - c' - | b - - a f - - - | e' - - b g - b - | a - - g e - - - | d' - - a f - a - | g# - b - d' - f' - | e' - c' - a - - - | c#' - e' - g' - - -"],
    C: ['Dm7 Dm7 Am7 Am7 F7 E7 Am7 E7', "a - f - d - f a | c' - - - - - . . | g - e - c - e g | b - - - - - . . | a - c' - d#' - c' a | g# - b - d' - b g# | a - c' e' - g' - - | f' - e' - d' - b -"],
    p: ['ubass b walk v=1.05', 'epiano c x....x...... v=.36 pan=-.25', 'nylon c ...x.....x.. v=.3 pan=.35 l=1', 'piano c .....x..x... v=.3 pan=.25 l=1 s=BC', 'brass c .....x.....x v=.26 l=2', 'organ p x v=.16 l=2', 'piano a 456.45.456.. v=.26 pan=-.4 l=3'] },
  tea: { n: 'Second Cup', f: 'Tea rooms', bpm: 128, m: 4, key: 7, sc: 'major', t: 'C', kit: 'tea', rv: 'hall', ld: ['fiddle', 'flute', 'bassoon'], form: 'ABACABA',
    A: ['C Am Dm G C Am D7 G', "c' - g e c' - b a | a - e c a - g# a | f - a d' c' - a f | b - g - d - - - | e' - c' g e' - d' c' | c' - a e c' - b a | d' c' b a f# - a - | g - b d' g' - - -"],
    B: ['G7 C E7 Am Dm C/G G7 C', "f' - d' b f' - e' d' | e' - - - c' - - - | d' - b g# d' - c' b | c' - - - a - - - | f - a d' f' - d' a | e' - c' g e - g - | f - d' - b - g - | c' - - - . . . ."],
    C: ['Cm Cm G7 G7 Fm Cm D7 G7', "c' - - d#' d' - c' - | g - - g# g - - - | b - - d' c' - b - | g - - - - - . . | f - g# c' g# - f - | d# - g c' g - d# - | d - f# - a - c' - | b - g - f - d -"],
    p: ['pizz b R...5... v=.7', 'harp a 0.2.1.2. v=.48 pan=-.3', 'pizz c ..x...x. v=.36 pan=.35 l=1', 'ubass b R...5.a. v=.7 l=1', 'clarinet a 0212021202120212 v=.22 pan=.3 l=1 s=BC', 'strings p x v=.28 l=1', 'celesta a 4.5.6.5. v=.24 pan=-.4 l=2', 'brass p x v=.2 l=2', 'glock a 4...6... v=.24 l=3'] },
  // ---------------- one tune for each boss ----------------
  boss0: { n: 'Rogue Roomba\'s Rounds', f: 'Bosses', bpm: 146, m: 4, key: 0, sc: 'hmin', t: 'A', kit: 'boss', rv: 'room', ld: ['bassoon', 'mute', 'clarinet'], form: 'ABACABCA', boss: 1,
    A: ['Am Am F F Dm Dm E7 E7', "a . a a . g# a . | c' - b a - e - - | a . a a . g a . | c' - a f - - - - | d' . d' d' . c#' d' . | f' - e' d' - a - - | g# . g# g# . f# g# . | b - d' - g# - - -"],
    B: ['C G Am E Dm Am B7 E7', "e' - c' - g - c' - | d' - b - g - - - | e' - c' - a - c' - | b - g# - e - - - | f' e' d' a - d' f' - | e' d' c' a - c' e' - | d#' - f#' - a' - f#' - | e' - d' - b - g# -"],
    C: ['Am Dm G C F Bm7b5 E7 E7', "e - c' - . b a f | a - - - d - f a | d' - - - . c' b g | c' - - - g - - - | a - c' - f' - e' d' | d' - b - f - - - | e f g# b d' - b - | e' - - - - - - -"],
    p: ['sbass b RRRRRRRR v=.85', 'tuba b R...5... v=.7', 'pizz a 0.1.2.1.0.1.2.1. v=.4 pan=-.3', 'marimba a 0123012301230123 v=.3 pan=.35 l=1', 'brass c x..x..x. v=.3 l=1', 'strings c xxxxxxxx v=.26 l=2', 'organ p x v=.16 l=2', 'choir p x v=.3 l=3'] },
  boss1: { n: 'Too Many Cooks', f: 'Bosses', bpm: 164, m: 4, key: 5, sc: 'hmin', t: 'A', kit: 'polka', rv: 'room', ld: ['accordion', 'mando', 'brass'], form: 'ABACABCA', boss: 1,
    A: ['Am E7 Am A7 Dm Am B7 E7', "e' d#' e' c' a - - - | d' c#' d' b g# - - - | c' b c' a e - a c' | c#' - - - g - - - | f' e' f' d' a - - - | e' d#' e' c' a - - - | d#' f#' a' f#' d#' b a f# | g# - b - e' - . ."],
    B: ['C G7 C E7 Am E7 F,G Am', "g c' e' g' - e' c' - | f' d' b g - - - - | e' g' e' c' - g e - | g# b d' e' - - - - | a' - e' - c' - a - | g#' - e' - d' - b - | a c' f' - b d' g' - | a' - - - . . . ."],
    C: ['F C E7 Am Dm Am E7 E7', "a - c' - f' - - - | g - c' - e' - - - | g# - b - d' - - - | e' - c' - a - - - | d' f' - d' a - d' - | c' e' - c' a - e - | g# b - d' f' - d' - | e' - e - . . . ."],
    p: ['tuba b R...5... v=.95', 'nylon c ..x...x. v=.42 pan=-.35', 'accordion c .x.x.x.x v=.26 pan=.35 l=1', 'ubass b R.R.5.5. v=.6 l=1', 'mando a 0123210123210123 v=.28 pan=.38 l=1', 'brass c x..x..x. v=.28 l=2', 'strings p x v=.26 l=2', 'glock a 4.5.6.5. v=.22 l=3'] },
  boss2: { n: 'The Waffle Golem', f: 'Bosses', bpm: 104, m: 4, key: -3, sc: 'hmin', t: 'A', kit: 'stomp', rv: 'cave', ld: ['brass', 'glass', 'bassoon'], form: 'ABACABA', boss: 1,
    A: ['Am Am F Em Am Am Bm7b5 E', "a - - - - - e - | c' - - - b - a - | a - - - - - f - | g - - - - - - - | a - - - - - e - | d' - - - c' - b - | d' - f' - d' - b - | g# - - - e - - -"],
    B: ['Dm C/E F G Am G F E', "f - a - d' - - - | e - g - c' - - - | a - c' - f' - - - | b - d' - g' - - - | e' - c' - a - c' - | d' - b - g - b - | c' - a - f - a - | b - g# - e - - -"],
    C: ['Am F Dm E Am F Bm7b5 E7', "e' c' a c' e' c' a c' | f' c' a c' f' c' a c' | d' a f a d' a f a | e' b g# b e' b g# b | a' e' c' e' a' e' c' e' | f' c' a c' a' f' c' a | b d' f' a' f' d' b a | g# - - - - - - -"],
    p: ['tuba b R--.R-.. v=1', 'strings c x---x-x- v=.4', 'celesta a 0.2.4.2.5.4.2.1. v=.3 pan=.35', 'timpani b R..R..R. v=.7 l=1', 'organ p x v=.24 l=1', 'pizz a 0.1.2.3. v=.34 pan=-.35 l=1', 'brass c x-......x-...... v=.34 l=2', 'glock a 4567654345676543 v=.2 pan=-.4 l=2', 'choir p x v=.4 l=3'] },
  boss3: { n: 'Her Frosted Majesty', f: 'Bosses', bpm: 178, m: 3, key: 3, sc: 'hmin', t: 'A', kit: 'courtly', rv: 'hall', ld: ['strings', 'celesta', 'brass'], form: 'AABBAACCAABBAC', boss: 1,
    A: ['Am Am Dm Dm E7 E7 Am Am', "a - - - e' - | c' - - b a - | f' - - - d' - | a - - - - - | g# - - - d' - | b - - a g# - | a b c' d' e' f#' | e' - - - - -"],
    B: ['F G C A7 Dm E7 Am E7', "c' - a - f' - | d' - b - g' - | e' - d' - c' - | c#' - e' - a' - | f' - d' - a - | g# - b - d' - | c' - - b a - | g# - - - - -"],
    C: ['A D A E7 A D E7 A', "e - a - c#' - | d' - - c#' b a | c#' - e' - c#' - | b - - - - - | e - a - c#' - | d' - f#' - a' - | g#' - e' - d' - | c#' - - - - -"],
    p: ['tuba b R..... v=.8', 'pizz c ..x.x. v=.48 pan=-.3', 'harp a 012345 v=.36 pan=.38', 'timpani b R...RR v=.6 l=1', 'musicbox a 4.5.6. v=.26 pan=-.4 l=1', 'brass c x-x-x- v=.28 l=2', 'organ p x v=.2 l=2', 'choir p x v=.36 l=3', 'celesta a 456789 v=.22 l=3'] },
  boss4: { n: 'Baron of the Golden Whisk', f: 'Bosses', bpm: 154, m: 4, key: -2, sc: 'hmin', t: 'A', kit: 'boss', rv: 'hall', ld: ['brass', 'fiddle', 'accordion'], form: 'ABACABCAB', boss: 1,
    A: ['Am Am F G Am Am Dm E', "e - c' - . b a f | a - - e - - - - | f - d' - . c' a f | b - - g - - - - | e - c' - . b a c' | e' - - d' c' - a - | d' - f' - . e' d' a | g# - b - e' - - -"],
    B: ['C G Am Em F C B7 E7', "g - e' - . d' c' a | b - - d' g - - - | e - c' - . b a e | g - - b e - - - | a - f' - . e' d' c' | g - e' - . d' c' g | d#' - f#' - b - a - | g# - b - d' - - -"],
    C: ['Dm Am E7 Am Dm Am B7 E7', "d - - d# e f - - | e - - f e c - - | b, - d - g# - b - | a - - - - - . . | a - - a# b c' - - | c' - - b a e - - | d#' - b - f# - b - | e' - d' - b - g# -"],
    p: ['ubass b R.RR.RR.R.RR.5a. v=.9', 'strings c x.xx.xx. v=.42 pan=-.25', 'tuba b R...5... v=.7 l=1', 'timpani b R..R..RR v=.55 l=1', 'nylon c x.xx.x.x v=.32 pan=.35 l=1', 'organ p x v=.24 l=1', 'marimba a 01232123 v=.32 pan=.38 l=2', 'brass c ....x-......x-x- v=.3 l=2', 'choir p x v=.44 l=3', 'bells a 3....... v=.3 l=3'] }
};
// ------------------------------------------------------------------
// 4. ROOMS   room: family, key change, speed, lead players, which part starts, drum flavour, swapped players | background sounds
//    So rooms in the same family still have their own tune order, key, speed and band.
// ------------------------------------------------------------------
const SUBS = {
  '-': {}, w: { snare: 'board', rim: 'woodh', clap: 'woodl', hat1: 'spoon1', snare2: 'tomm' }, p: { snare: 'potm', snare2: 'poth', rim: 'tin', board: 'potl', hat1: 'spoon2', tek: 'poth' }, g: { hat1: 'glass1', spoon1: 'glass2', snare: 'rim', tamb: 'tri', bell2: 'glass1' },
  h: { snare: 'clap', rim: 'snap', hat1: 'shaker', board: 'congas', snare2: 'bongoh' }, m: { snare: 'anvil', hat1: 'gear', rim: 'tin', clap: 'anvil', woodh: 'gear' }, b: { snare: 'brush2', hat1: 'whisk1', snare2: 'tap1', clap: 'tap2', kickr: 'kick' }, t: { snare: 'tomh', rim: 'tomm', hat1: 'shaker', clap: 'board', esnare: 'snare' }
};
const RM = {
  c0: 'home 0 1 clarinet,pizz,mute 0 - | home+fridge+clock+crickets', c1: 'olive 5 .97 accordion,clarinet,mando 0 p | restaurant+fire', c2: 'frost 0 1 celesta,flute,strings 0 - | ice+fridge', c3: 'candy 5 1.04 celesta,marimba,flute 1 g | sweets+bubbles', c4: 'castle 0 1.04 brass,strings,clarinet 0 - | home+clock+wind',
  night: 'home 3 1.06 vibes,clarinet,nylon 1 b nylon:epiano | home+fridge+clock+crickets', diner: 'diner 0 1 tenor,twang,piano 0 - | diner+fridge', haunted: 'spook 0 1 bassoon,fiddle,theremin 0 - | haunted+clock', space: 'orbit 0 1 theremin,vibes,flute 0 - | space',
  cottage: 'home -5 .96 nylon,flute,clarinet 2 w nylon:harp | home+fire+clock', pantry: 'tea -7 .97 clarinet,bassoon,fiddle 1 b | home+clock+mice', nook: 'folk 3 .92 flute,clarinet,mando 0 b banjo:harp | home+birds+kettle', bakery: 'musette 0 1 accordion,clarinet,fiddle 0 - | bakehouse+fire', farmhouse: 'folk 5 1.02 banjo,fiddle,accordion 1 w banjo:nylon | garden+creak', tearoom: 'tea 0 1 fiddle,flute,bassoon 0 - | restaurant+clock', lemonade: 'island 2 1.05 whistle,marimba,squeeze 1 h steelpan:marimba | garden+street', cookiefactory: 'gears 0 1 clarinet,bassoon,mute 0 - | factory+steam', cereal: 'candy -4 1.04 glock,epiano,marimba 1 h | shop+fridge', picnic: 'folk 0 1 fiddle,whistle,accordion 0 - | garden+birds',
  pizzeria: 'olive 0 1 mando,accordion,clarinet 0 - | restaurant+fire', sushibar: 'lantern 0 1 koto,flute,epiano 0 - | restaurant+water', taco: 'fiesta 0 1 mute,marimba,accordion 0 - | street+sizzle', noodle: 'lantern -5 1.06 flute,koto,marimba 1 w epiano:kalimba | restaurant+bubbles', burger: 'diner 5 .95 twang,squeeze,tenor 1 h | diner+sizzle', donut: 'glitter 3 .97 epiano,flute,tenor 1 b | shop+bubbles', candy: 'candy 0 1 marimba,celesta,flute 0 - | sweets', icecream: 'musette 3 .94 celesta,flute,musicbox 1 g accordion:musicbox | shop+icebox', diner3: 'nightjazz 0 .95 mute,vibes,tenor 0 - | diner+fridge+rain', spice: 'souk 0 1 sitar,flute,fiddle 0 - | market+wind',
  larder: 'spook 3 .94 theremin,bassoon,celesta 1 p | haunted+drip', pumpkin: 'creep 0 .96 bassoon,theremin,marimba 0 w | nightwoods+wind', vampire: 'spook -4 1.06 fiddle,organ,bassoon 2 - pizz:harp | haunted+fire+clock', witch: 'creep 3 1.03 marimba,bassoon,choir 1 p | cauldron+haunted', graveyard: 'spook 5 .9 organ,choir,bassoon 0 g accordion:strings | graveyard+wind', lab: 'orbit -3 1.12 bassoon,theremin,celesta 1 m | lab+bubbles', swamp: 'creep -4 .92 squeeze,bassoon,kalimba 2 h pizz:banjo | swamp+crickets', midfridge: 'frost 5 .95 vibes,celesta,clarinet 1 g | icebox+drip', orchard: 'folk -4 .9 clarinet,fiddle,flute 2 t banjo:harp | nightwoods+crickets', cobweb: 'spook 1 1.02 pizz,theremin,fiddle 1 w | cellar+drip+creak',
  volcano: 'ember 0 1 marimba,bassoon,brass 0 - | lava', igloo: 'frost -3 1.05 flute,glock,celesta 2 w | ice+wind+fire', underwater: 'island -4 .88 vibes,celesta,kalimba 0 g steelpan:vibes,nylon:harp | deepsea+bubbles', spacegalley: 'orbit 5 1.04 epiano,flute,theremin 2 - | space+beeps', treehouse: 'ember 4 .94 flute,kalimba,marimba 1 h | jungle', oasis: 'souk -4 .94 flute,sitar,clarinet 1 h | desert+water', pirate: 'shanty 0 1 accordion,fiddle,whistle 0 - | ship+sea', castle: 'castle 0 1 brass,strings,flute 0 - | hall+fire', cloud: 'orbit 7 .92 flute,harp,choir 1 g epiano:harp | sky+chimes', robot: 'gears -4 1.06 epiano,mute,squeeze 1 m | factory+beeps',
  giant: 'castle -5 .9 bassoon,brass,strings 1 t | hall+clock+rumble', disco: 'glitter 0 1 tenor,epiano,brass 0 - | club+murmur', neon: 'lantern 3 1.12 epiano,mute,koto 2 t | street+rain+neon', palace: 'castle 5 1.06 strings,flute,brass 2 b | hall+murmur', clockwork: 'gears 4 .95 celesta,clarinet,pizz 2 w | clockshop', circus: 'bigtop 0 1 clarinet,brass,glock 0 - | circus', microwave: 'orbit -5 1.16 squeeze,epiano,theremin 2 h | machinehum+beeps', arcade: 'glitter 5 1.06 squeeze,celesta,epiano 2 h | arcade', sprinkle: 'candy 5 .96 flute,marimba,musicbox 2 g | sweets+shop', bananalair: 'ember -2 1.08 tenor,marimba,bassoon 2 p | jungle+lava',
  attic: 'home 6 .92 musicbox,clarinet,pizz 0 w nylon:harp | attic+rain+creak', cabin: 'folk -2 .97 squeeze,banjo,fiddle 1 t | home+fire+nightwoods', greenhouse: 'tea -3 .95 flute,harp,clarinet 2 g | garden+rain+drip', lighthouse: 'shanty 4 .93 fiddle,flute,clarinet 1 w tuba:ubass | sea+gulls+foghorn', treebakery: 'musette -4 1.03 flute,celesta,whistle 2 w accordion:marimba | nightwoods+bakehouse', windmill: 'folk 7 1.05 whistle,accordion,flute 0 p | wind+wheel', beach: 'island 0 1 steelpan,marimba,flute 0 - | sea+gulls', camp: 'folk -6 .94 nylon,squeeze,whistle 1 h banjo:mando | camp', library: 'nightjazz 5 .9 vibes,clarinet,flute 1 b | library+clock+rain', gazebo: 'tea 4 1.03 flute,fiddle,harp 1 w | garden+birds+wind',
  paris: 'musette 5 .97 fiddle,accordion,mute 0 b | street+restaurant', tokyo: 'lantern 5 1.08 mute,koto,flute 0 h | street+rain+neon', mexico: 'fiesta -4 1.07 marimba,mute,flute 1 h | market+birds', india: 'souk 5 1.06 fiddle,sitar,flute 2 - nylon:koto | market+sizzle', italy: 'olive 3 .94 clarinet,mando,accordion 1 b | restaurant+water', greece: 'olive -4 .88 twang,mando,fiddle 2 h nylon:mando | sea+murmur', bbq: 'diner -2 1.04 squeeze,banjo,twang 2 w | garden+fire+sizzle', luau: 'island -3 .95 marimba,flute,vibes 2 h | sea+fire+birds', teahouse: 'tea -5 1.05 bassoon,clarinet,fiddle 0 w | restaurant+rain+clock', bazaar: 'souk 2 1.1 clarinet,fiddle,sitar 1 p | market+murmur',
  dungeon: 'spook -5 .97 bassoon,brass,organ 0 m accordion:organ | cellar+drip+chains', zombie: 'creep 5 1.06 tenor,marimba,bassoon 0 m | haunted+machinehum', mummy: 'souk -2 .88 bassoon,sitar,theremin 0 t | tomb+wind', alien: 'orbit 2 1.08 theremin,celesta,epiano 1 t | aliens+space', gingerhouse: 'musette 2 1.05 musicbox,pizz,clarinet 0 p accordion:pizz | bakehouse+snowfall', toybox: 'candy 7 1.06 musicbox,squeeze,glock 0 w | sweets+clock', bubblebath: 'island 5 .93 celesta,marimba,vibes 1 p steelpan:celesta | bath+bubbles', wizardtower: 'castle 3 .96 celesta,theremin,choir 0 g | tower+chimes', cave: 'ember 5 .9 kalimba,flute,choir 0 w | cave+drip', opera: 'spook 0 1.08 organ,fiddle,brass 2 t accordion:harp | theatre+haunted',
  lavalake: 'ember -4 1.04 brass,marimba,tenor 1 t | lava+rumble', blizzard: 'frost 2 1.1 strings,brass,flute 1 t | blizzard', submarine: 'gears 5 .9 brass,bassoon,vibes 0 p | deepsea+sonar+machinehum', moonbase: 'orbit -2 .96 vibes,theremin,strings 0 g | space+radio', diningcar: 'diner 3 1.07 clarinet,piano,mute 0 b | train', rooftop: 'nightjazz 3 1.04 tenor,mute,epiano 2 t | city+wind', biscuittin: 'castle 2 1.08 flute,brass,glock 1 p | hall+rain', stormdeck: 'shanty -3 1.07 fiddle,brass,accordion 2 t | storm+ship', dinodig: 'ember 2 1.02 bassoon,tenor,marimba 0 p | jungle+desert', chocolate: 'candy -2 .93 clarinet,vibes,marimba 1 b | sweets+factory+river',
  airplane: 'nightjazz -4 1.02 flute,epiano,vibes 0 h | plane', icepalace: 'frost 7 1.02 strings,celesta,harp 0 g | ice+chimes+murmur', casino: 'nightjazz -2 1.1 brass,tenor,piano 1 h | casino+murmur', backstage: 'bigtop -5 .92 mute,clarinet,tenor 1 b | theatre+creak', pinball: 'glitter -4 1.1 brass,squeeze,tenor 0 m | arcade+casino', carnival: 'bigtop 5 1.04 accordion,glock,clarinet 2 h | circus+street', rainbow: 'candy 3 1.08 squeeze,flute,steelpan 2 t | sky+birds', jellybean: 'fiesta 3 .96 kalimba,flute,marimba 2 g | jungle+sweets', volcanolair: 'ember 6 1.06 choir,brass,bassoon 2 m | lava+chains', grandfinale: 'castle 7 1.12 brass,clarinet,strings 0 - | hall+murmur+clock'
};
// ------------------------------------------------------------------
// 5. BACKGROUND SOUNDS   built live from soft noise, hums and small sounds
//    n: noise [filter, pitch, narrowness, loudness, swell speed, swell depth]   h: hum [pitch, loudness, buzz]   l: loop [sound, loudness, speed]
//    t: ticking [every seconds, sounds, loudness]   e: now and then [sound, least wait, most wait, loudness, lowest and highest pitch]
// ------------------------------------------------------------------
const BD = {
  home: { n: [['lowpass', 240, .5, .30, .07, .2]], e: [['a_creak', 24, 50, .16, .8, 1.1], ['ui_drawer', 40, 80, .10, .8, 1]] }, fridge: { h: [[59, .20, 3], [118, .06, 2]], n: [['lowpass', 420, .6, .10, .05, .3]] }, clock: { t: [[1, ['a_tock1', 'a_tock2'], .20]] }, crickets: { e: [['a_cricket', .7, 1.6, .10, .92, 1.05], ['a_cricket', 1.1, 2.6, .05, 1.08, 1.15]] },
  fire: { n: [['lowpass', 500, .6, .30, .9, .4]], e: [['fire', .5, 1.6, .16, .7, 1.2], ['a_tock2', .3, 1.2, .05, .6, 1.5]] }, rain: { n: [['bandpass', 2600, .4, .13, .11, .2], ['highpass', 6000, .5, .045, .2, .3]], e: [['a_drip', .5, 1.8, .10, .6, 1.3]] }, wind: { n: [['bandpass', 420, 1.6, .55, .09, .75], ['bandpass', 900, 3, .20, .13, .85]] }, birds: { e: [['a_bird', 1.6, 5, .05, .75, 1.15]] }, mice: { e: [['squeak', 14, 34, .05, 1.7, 2.1], ['a_flap', 16, 40, .05, 1.8, 2.2]] }, creak: { e: [['a_creak', 9, 24, .20, .7, 1.2]] },
  drip: { e: [['a_drip', 1.2, 4.5, .22, .7, 1.2]] }, water: { n: [['bandpass', 1300, 1.2, .16, .6, .3], ['bandpass', 2700, 2, .08, .9, .5]], e: [['a_bub', 1, 3, .07, 1, 1.5]] }, bubbles: { e: [['a_bub', .25, 1.1, .16, .7, 1.5]] }, steam: { e: [['k:steam', 5, 12, .16, .7, 1.1]] }, sizzle: { n: [['highpass', 3800, .5, .08, .5, .35]], e: [['sizzle', 5, 13, .10, .8, 1.1]] }, kettle: { n: [['bandpass', 3000, 3, .07, .08, .8]], e: [['a_bub', .5, 1.5, .08, .8, 1.3]] }, chimes: { e: [['k:ice1', 2, 7, .07, .5, 1], ['k:tri', 5, 14, .05, .6, 1]] }, chains: { e: [['a_clank', 9, 22, .13, .7, 1], ['coin', 12, 28, .03, .4, .6]] }, rumble: { n: [['lowpass', 90, .8, 1.1, .06, .6]] }, murmur: { l: [['l_murmur', .16, 1]] }, beeps: { e: [['a_beep', 4, 11, .05, .7, 1.2]] }, gulls: { e: [['a_gull', 4, 12, .10, .85, 1.15]] }, foghorn: { e: [['a_foghorn', 22, 45, .20, .9, 1]] }, neon: { h: [[120, .05, 7]], e: [['zap', 9, 25, .03, .5, .8]] }, sonar: { e: [['a_sonar', 6, 9, .10, 1, 1]] }, radio: { n: [['bandpass', 1800, 4, .06, .3, .8]], e: [['a_beep', 6, 15, .05, .9, 1]] }, snowfall: { n: [['highpass', 5000, .4, .03, .1, .5]], e: [['k:ice1', 4, 11, .04, .7, 1.2]] }, wheel: { t: [[1.4, ['a_creak'], .07], [.7, ['step_wood'], .07]] }, river: { n: [['lowpass', 700, .7, .30, .3, .3]], e: [['blorp', 1, 3, .07, .5, .9]] },
  bakehouse: { n: [['lowpass', 320, .6, .34, .2, .25]], e: [['ui_drawer', 9, 24, .10, .7, 1], ['ui_bell', 18, 45, .05, .9, 1], ['k:whisk1', 3, 9, .06, .7, 1]] }, garden: { n: [['bandpass', 700, .5, .16, .12, .5]], l: [['l_cicada', .012, 1]], e: [['a_bird', 1.4, 5, .06, .7, 1.15], ['a_frog', 14, 34, .05, .9, 1.2]] }, nightwoods: { n: [['bandpass', 520, .6, .22, .08, .6]], e: [['a_owl', 9, 24, .14, .9, 1.1], ['a_cricket', .6, 1.5, .09, .9, 1.05], ['a_flap', 14, 34, .10, .8, 1.1]] },
  diner: { l: [['l_murmur', .10, 1.04]], h: [[100, .06, 5]], e: [['k:spoon1', 2, 7, .08, .8, 1.1], ['ui_bell', 14, 34, .06, .95, 1], ['a_horn2', 28, 60, .05, .8, 1]] }, restaurant: { l: [['l_murmur', .18, .97]], e: [['k:glass1', 3, 9, .06, .8, 1.1], ['k:potl', 7, 18, .09, .8, 1.2], ['k:spoon2', 2, 6, .07, .8, 1.1]] }, street: { n: [['lowpass', 260, .6, .55, .08, .5]], l: [['l_murmur', .07, .92]], e: [['a_horn2', 9, 26, .07, .85, 1.15], ['step_tile', 1.5, 5, .06, .8, 1.1]] }, market: { l: [['l_murmur', .20, 1.08], ['l_murmur', .10, .86]], e: [['k:zils', 6, 16, .05, .8, 1.1], ['coin', 8, 20, .05, .8, 1.1], ['a_voicewow', 12, 30, .06, .8, 1.1]] }, shop: { h: [[120, .05, 4]], l: [['l_murmur', .06, 1.1]], e: [['ui_bell', 12, 30, .06, .8, 1], ['step_tile', 1.4, 5, .08, .9, 1.1], ['a_beep', 7, 18, .05, 1, 1.1]] },
  haunted: { n: [['bandpass', 260, 2.4, .60, .07, .8], ['bandpass', 1100, 7, .16, .11, .9]], e: [['a_creak', 6, 16, .24, .6, 1], ['a_howl', 26, 55, .055, .8, 1], ['a_bat', 9, 24, .07, .9, 1.2]] }, graveyard: { n: [['lowpass', 260, .6, .40, .06, .6]], e: [['a_owl', 9, 22, .10, .8, 1], ['a_howl', 18, 40, .07, .8, 1], ['a_buoy', 26, 50, .07, .45, .5]] }, cellar: { n: [['lowpass', 150, .9, .80, .05, .4]], e: [['a_bat', 7, 20, .08, .8, 1.1], ['a_flap', 14, 30, .10, .9, 1.4]] }, cauldron: { n: [['lowpass', 380, 1, .40, .7, .4]], e: [['blorp', .8, 2.6, .12, .5, .9], ['a_bub', .3, 1, .18, .6, 1.1]] }, lab: { h: [[50, .10, 6], [201, .03, 2]], e: [['zap', 4, 12, .07, .5, 1], ['a_beep', 3, 9, .05, .7, 1.4]] }, swamp: { n: [['lowpass', 330, .7, .30, .1, .4]], e: [['a_frog', .9, 3, .14, .75, 1.2], ['blorp', 3, 9, .09, .4, .7]] }, tomb: { n: [['bandpass', 180, 1.6, .95, .05, .7]], e: [['step_sand', 3, 9, .14, .6, .8], ['a_creak', 14, 34, .16, .5, .7]] },
  ice: { n: [['bandpass', 1500, 5, .20, .07, .85], ['bandpass', 480, 2, .30, .05, .7]], e: [['k:ice1', 1.6, 6, .10, .5, 1.2], ['freeze', 16, 40, .08, .5, .8]] }, icebox: { h: [[62, .16, 3], [124, .05, 2]], n: [['highpass', 4200, .5, .03, .08, .5]], e: [['k:ice1', 4, 12, .08, .6, 1]] }, blizzard: { n: [['bandpass', 620, 1.4, 1.0, .16, .7], ['bandpass', 1700, 2.6, .42, .23, .85], ['lowpass', 160, .7, .7, .08, .4]], e: [['a_howl', 26, 60, .05, .7, .9]] }, lava: { n: [['lowpass', 130, 1, 1.0, .11, .5], ['lowpass', 600, .7, .22, .8, .4]], e: [['blorp', .7, 2.4, .20, .3, .6], ['fire', 1, 3.5, .20, .5, .9]] }, cave: { n: [['bandpass', 210, 1.5, .60, .04, .5]], e: [['a_bat', 10, 26, .08, .8, 1.1], ['crash', 34, 70, .05, .4, .5]] },
  sea: { n: [['lowpass', 520, .5, .75, .11, .85], ['bandpass', 1900, .6, .20, .11, .95]], e: [['a_spray', 5, 11, .20, .6, 1]] }, ship: { e: [['a_creak', 3, 9, .30, .5, .9], ['a_buoy', 14, 32, .08, .8, 1], ['step_wood', 5, 14, .12, .7, 1]] }, storm: { n: [['bandpass', 520, .9, .95, .17, .7], ['highpass', 3000, .4, .16, .12, .3], ['lowpass', 220, .7, .8, .1, .6]], e: [['a_thunder', 9, 24, .60, .7, 1.1], ['a_spray', 3, 8, .30, .6, 1]] }, deepsea: { n: [['lowpass', 210, 1, 1.0, .06, .5]], e: [['a_whale', 14, 34, .12, .6, 1], ['a_bub', .8, 2.6, .12, .5, .9]] }, jungle: { n: [['bandpass', 900, .5, .15, .1, .4]], l: [['l_cicada', .035, .9]], e: [['a_parrot', 5, 14, .08, .8, 1.15], ['a_monkey', 12, 30, .07, .8, 1.1], ['a_bird', 1.3, 4, .05, .6, 1], ['a_frog', 4, 12, .07, .9, 1.4]] }, desert: { n: [['bandpass', 560, 1.2, .45, .06, .8], ['highpass', 4500, .5, .05, .09, .8]], e: [['a_cricket', 3, 8, .05, .7, .8], ['k:zils', 14, 34, .03, .6, .8]] }, camp: { n: [['lowpass', 520, .6, .28, 1.1, .4]], e: [['fire', .4, 1.4, .20, .7, 1.2], ['a_owl', 14, 34, .10, .9, 1], ['a_cricket', .7, 1.7, .08, .95, 1.05]] },
  factory: { h: [[82, .12, 5]], n: [['lowpass', 300, .8, .45, 2.2, .5]], t: [[.85, ['k:gear', 'k:gear', 'step_wood'], .15]], e: [['a_clank', 4, 11, .16, .8, 1.2]] }, clockshop: { t: [[.5, ['a_tock1', 'a_tock2'], .20], [.75, ['k:gear'], .09], [2, ['k:woodl'], .08]], e: [['ui_bell', 14, 30, .06, .5, .8], ['bell', 30, 60, .06, .5, .6]] }, machinehum: { h: [[60, .16, 4], [180, .05, 2]], n: [['bandpass', 480, 1, .22, 3, .3]] }, train: { n: [['lowpass', 210, .8, 1.0, .5, .3]], t: [[1.1, ['step_wood', 'step_wood'], .22], [1.1, ['land'], .20]], e: [['a_train', 18, 45, .12, .9, 1]] }, plane: { n: [['lowpass', 380, .5, .80, .06, .15], ['bandpass', 1200, .8, .16, .04, .2]], h: [[110, .05, 2]], e: [['ui_bell', 20, 50, .05, .5, .55]] }, city: { n: [['lowpass', 230, .6, .80, .05, .5]], e: [['a_horn2', 7, 22, .06, .7, 1.1], ['siren', 34, 70, .02, .5, .6], ['a_train', 34, 70, .04, 1, 1.1]] },
  hall: { n: [['lowpass', 220, .7, .45, .05, .4]], e: [['a_buoy', 26, 60, .07, .4, .5], ['step_tile', 2, 6, .10, .6, .8], ['a_flap', 12, 30, .08, .6, .8]] }, tower: { n: [['bandpass', 380, 2.2, .55, .08, .8]], e: [['a_owl', 14, 34, .10, 1, 1.15], ['teleport', 14, 32, .04, .5, .8], ['ui_page', 5, 14, .08, .7, 1]] }, library: { n: [['lowpass', 180, .7, .35, .04, .2]], e: [['ui_page', 3, 10, .14, .7, 1], ['step_soft', 5, 14, .12, .8, 1]] }, attic: { n: [['bandpass', 320, 1.2, .35, .06, .7]], e: [['a_flap', 12, 30, .09, .9, 1.2], ['chime', 30, 60, .05, .5, .7]] }, theatre: { l: [['l_murmur', .08, .9]], e: [['step_wood', 2, 7, .12, .7, 1], ['crowd_clap', 26, 55, .06, .9, 1], ['ui_drawer', 9, 24, .10, .6, .8]] },
  space: { h: [[55, .16, 2], [82.6, .10, 2], [110.3, .05, 1]], n: [['bandpass', 700, 6, .22, .05, .9]], e: [['a_beep', 9, 24, .04, .6, 1], ['a_sonar', 18, 40, .04, .5, .7]] }, aliens: { h: [[73, .10, 6]], e: [['teleport', 7, 18, .06, .5, 1], ['blorp', 3, 9, .10, .7, 1.6], ['babble', 4, 11, .05, .5, .7]] }, sky: { n: [['bandpass', 800, .8, .30, .06, .7], ['highpass', 5000, .4, .03, .08, .5]], e: [['a_bird', 8, 20, .03, .8, 1]] }, circus: { l: [['l_murmur', .22, 1.12]], e: [['crowd_cheer', 14, 32, .08, .9, 1.1], ['a_horn2', 9, 22, .07, 1.1, 1.4], ['pop', 6, 16, .09, .8, 1.1], ['crowd_clap', 12, 28, .08, .9, 1.1]] }, arcade: { l: [['l_murmur', .06, 1.05]], h: [[100, .05, 6]], e: [['a_beep', 1, 3.5, .06, .7, 1.8], ['coin', 4, 11, .06, .8, 1.2], ['zap', 4, 12, .05, .8, 1.4]] }, club: { n: [['lowpass', 110, 1.4, .7, 2, .8]], e: [['crowd_cheer', 20, 45, .06, .8, 1], ['k:glass1', 4, 12, .05, .8, 1]] }, casino: { l: [['l_murmur', .13, .95]], e: [['coin', 1.2, 4.5, .07, .8, 1.2], ['k:gear', .6, 2.4, .10, .8, 1.2], ['a_voicewow', 11, 26, .06, .9, 1.1], ['chime', 12, 30, .03, .9, 1.1]] }, sweets: { n: [['bandpass', 900, .6, .10, .09, .5]], e: [['pop', 2.2, 7, .07, .9, 1.5], ['k:glass2', 3, 9, .05, .7, 1.2], ['blorp', 4, 12, .07, .9, 1.4]] }, bath: { n: [['bandpass', 1500, .7, .14, .4, .3]], e: [['step_water', 1.6, 5, .15, .7, 1.1], ['squeak', 9, 24, .05, .9, 1.1], ['a_drip', .8, 3, .16, .8, 1.3]] },
  menu: { n: [['lowpass', 260, .5, .30, .06, .3]], t: [[1, ['a_tock1', 'a_tock2'], .13]], e: [['a_cricket', 1, 2.6, .06, .95, 1.05], ['a_creak', 24, 55, .10, .8, 1], ['a_owl', 26, 60, .06, .95, 1.05]] }
};
const BNAME = { home: 'Quiet kitchen', fridge: 'Fridge hum', clock: 'Clock', crickets: 'Crickets', fire: 'Fire', rain: 'Rain on the roof', wind: 'Wind', birds: 'Birds', drip: 'Dripping tap', water: 'Running water', bubbles: 'Bubbling pot', bakehouse: 'Bakery', garden: 'Garden', nightwoods: 'Woods at night', diner: 'Diner', restaurant: 'Busy restaurant', street: 'Street', market: 'Market', shop: 'Shop', haunted: 'Haunted house', graveyard: 'Graveyard', cellar: 'Cellar', cauldron: 'Cauldron', lab: 'Laboratory', swamp: 'Swamp', tomb: 'Tomb', ice: 'Ice', icebox: 'Inside the fridge', blizzard: 'Blizzard', lava: 'Lava', cave: 'Cave', sea: 'Seaside', ship: 'Wooden ship', storm: 'Storm', deepsea: 'Under the sea', jungle: 'Jungle', desert: 'Desert', camp: 'Campfire', factory: 'Factory', clockshop: 'Clock works', machinehum: 'Big machine', train: 'Train', plane: 'Airplane', city: 'City', hall: 'Great hall', tower: 'Wizard tower', library: 'Library', attic: 'Attic', theatre: 'Theater', space: 'Space', aliens: 'Aliens', sky: 'Clouds', circus: 'Circus', arcade: 'Arcade', club: 'Dance floor', casino: 'Casino', sweets: 'Candy', bath: 'Bubble bath', menu: 'Midnight house' };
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
// ------------------------------------------------------------------
// 7. EFFECTS TABLE   name: [loudness next to a hit (dB), importance 0-9, group, pitch change, what it is, caption]
//    groups: s fight, w warning, u menu, v voice, c crowd, t steps
// ------------------------------------------------------------------
const FX = {
  hit: [0, 6, 's', .10, 'Plush thump', ''], squeak: [-8, 3, 's', .12, 'Toy squeak', 'squeak'], squawk: [-4, 4, 's', .10, 'Rubber chicken', 'squawk'], bonk: [-1, 5, 's', .10, 'Pan bonk', 'bonk'], whoosh: [-10, 2, 's', .14, 'Cloth swing', 'whoosh'], splat: [-2, 5, 's', .12, 'Wet splat', 'splat'], pop: [-6, 4, 's', .12, 'Cork pop', 'pop'], ding: [-8, 5, 's', 0, 'Glass ding', 'ding'], chime: [-8, 5, 's', 0, 'Pick up chime', 'chime'],
  warn: [-1, 9, 'w', 0, 'Danger is coming', 'danger warning'], siren: [-3, 9, 'w', 0, 'Kitchen siren', 'siren'], sizzle: [-6, 4, 's', .08, 'Hot pan sizzle', 'sizzle'], poof: [-1, 6, 's', .10, 'Burst of stuffing', 'poof'], trombone: [-4, 7, 's', 0, 'Sad trumpet', 'sad trumpet'], dong: [-2, 6, 's', .06, 'Pot on the head', 'dong'], cymbal: [-4, 5, 's', .06, 'Pot lid crash', 'clang'], boing: [-3, 5, 's', .10, 'Bed spring', 'boing'], whoopee: [-3, 6, 's', .10, 'Whoopee cushion', 'rude noise'], sneeze: [-3, 5, 's', .10, 'Tiny sneeze', 'achoo'], freeze: [-6, 6, 's', .06, 'Freezing', 'ice'], fire: [-7, 4, 's', .10, 'Flame puff', 'flames'],
  select: [-10, 7, 'u', .03, 'Choose', ''], move: [-14, 5, 'u', .04, 'Move in a menu', ''], back: [-10, 7, 'u', .02, 'Go back', ''], count: [-2, 8, 'w', 0, 'Countdown', 'countdown'], go: [-3, 8, 'w', 0, 'Go!', 'go!'], snore: [-3, 7, 's', .04, 'Giant snore', 'loud snore'], roar: [-1, 7, 's', .08, 'Plush roar', 'roar'], slam: [2, 8, 's', .06, 'Heavy slam', 'slam'], bell: [-7, 4, 's', .05, 'Cow bell', 'cow bell'], coin: [-8, 5, 'u', .02, 'Stitches earned', 'coin'], ach: [-7, 7, 'u', 0, 'New sticker', 'sticker'], crash: [0, 6, 's', .08, 'Pots fall down', 'crash'], zap: [-7, 5, 's', .10, 'Zap', 'zap'], teleport: [-8, 5, 's', .05, 'Teleport', 'teleport'], blorp: [-6, 4, 's', .14, 'Goo bubble', 'blorp'], tick: [-5, 8, 'w', 0, 'Fuse tick', 'ticking'],
  step_soft: [-17, 0, 't', .16, 'Step on cloth', ''], step_wood: [-16, 0, 't', .14, 'Step on wood', ''], step_tile: [-16, 0, 't', .14, 'Step on tiles', ''], step_snow: [-15, 0, 't', .14, 'Step in snow', ''], step_water: [-14, 0, 't', .16, 'Step in water', ''], step_sand: [-16, 0, 't', .14, 'Step in sand', ''], land: [-8, 2, 't', .10, 'Landing', ''], dash: [-9, 3, 's', .10, 'Dash', ''], grab: [-7, 4, 's', .10, 'Grab', ''], throw: [-8, 4, 's', .10, 'Throw', ''], catch: [-6, 4, 's', .08, 'Catch', ''],
  crowd_cheer: [-9, 5, 'c', .06, 'Toys cheer', 'crowd cheers'], crowd_gasp: [-9, 5, 'c', .06, 'Toys gasp', 'crowd gasps'], crowd_clap: [-10, 4, 'c', .06, 'Toys clap', 'crowd claps'], ui_page: [-12, 6, 'u', .06, 'Recipe card', ''], ui_tick: [-13, 6, 'u', .05, 'Oven knob click', ''], ui_drawer: [-12, 6, 'u', .04, 'Drawer', ''], ui_bell: [-10, 7, 'u', 0, 'Counter bell', ''], ui_stamp: [-9, 7, 'u', .03, 'Rubber stamp', ''], save: [-10, 7, 'u', 0, 'Saved', 'saved'], error: [-9, 7, 'u', 0, 'Not allowed', 'not allowed'], ko: [3, 9, 's', 0, 'Knocked out', 'knock out!'], heart: [-3, 8, 'w', 0, 'Low health heartbeat', 'heartbeat'],
  type_low: [-15, 3, 'v', .08, 'Big toy talking', ''], type_mid: [-15, 3, 'v', .08, 'Toy talking', ''], type_high: [-16, 3, 'v', .08, 'Little toy talking', ''], type_robot: [-15, 3, 'v', .05, 'Robot talking', ''], type_narr: [-15, 3, 'v', .05, 'Storyteller', '']
};
const KEYED = { ding: 1, chime: 1, coin: 1, ach: 1, save: 1, count: 1, go: 1, ui_bell: 1 }; // these small tunes follow the key of the music
const FALL = { step_soft: 0, step_wood: 0, step_tile: 0, step_snow: 0, step_water: 0, step_sand: 0, land: 'bonk', dash: 'whoosh', grab: 'pop', throw: 'whoosh', catch: 'pop', crowd_cheer: 0, crowd_gasp: 0, crowd_clap: 0, ui_page: 'move', ui_tick: 'move', ui_drawer: 'back', ui_bell: 'ding', ui_stamp: 'select', save: 'ding', error: 'back', ko: 'slam', heart: 0, type_low: 'move', type_mid: 'move', type_high: 'move', type_robot: 'move', type_narr: 'move' };
// ------------------------------------------------------------------
// 8. SOUND SETTINGS   every one of these changes what you hear
// ------------------------------------------------------------------
const VOL = (k, name, desc, def, max = 1) => ({ k, name, desc, type: 'slider', min: 0, max, step: .05, def });
const SETTINGS = [
  { k: 'mute', name: 'Mute everything', desc: 'No sound at all.', type: 'switch', def: false }, VOL('master', 'Total volume', 'How loud the whole game is.', .8), VOL('music', 'Music', 'How loud the music is.', .55), VOL('sfx', 'Effects', 'Thumps, pops and crashes.', .8), VOL('voiceVol', 'Voices', 'How loud the toys talk.', .8), VOL('ambVol', 'Room sounds', 'Quiet sounds of each place, like rain or a clock.', .7), VOL('uiVol', 'Menu sounds', 'Clicks and pages in menus.', .7), VOL('stepVol', 'Footsteps', 'How loud steps and landings are.', .7), VOL('crowdVol', 'Crowd', 'Cheers and claps from the other toys.', .7), VOL('warnVol', 'Danger sounds', 'Warnings and the countdown. Turn up to never miss one.', 1, 1.5),
  { k: 'soundtrack', name: 'Soundtrack', desc: 'New band, or the old beeps from the first game.', type: 'choice', opts: [['new', 'New band'], ['classic', 'Classic']], def: 'new' }, { k: 'fxStyle', name: 'Effects style', desc: 'New real sounds, or the old beeps.', type: 'choice', opts: [['new', 'New'], ['classic', 'Classic']], def: 'new' },
  { k: 'musicLayers', name: 'Music follows the fight', desc: 'More players join in when the fight gets wild.', type: 'switch', def: true }, { k: 'musicRush', name: 'Faster music at the end', desc: 'The band speeds up and plays higher in danger.', type: 'switch', def: true }, { k: 'menuMusic', name: 'Music in menus', desc: 'Play music outside of fights.', type: 'switch', def: true }, { k: 'pauseMusic', name: 'Music while paused', desc: 'What the band does when you pause.', type: 'choice', opts: [['soft', 'Far away'], ['full', 'Keep playing'], ['off', 'Silent']], def: 'soft' }, VOL('duckAmt', 'Music makes room', 'How much music drops when someone talks or a big thing happens.', .65),
  { k: 'dynamics', name: 'Loud and quiet', desc: 'Night makes quiet sounds clear and loud sounds soft.', type: 'choice', opts: [['full', 'Big speakers'], ['tv', 'Living room'], ['night', 'Night']], def: 'tv' }, { k: 'limiter', name: 'Stop sudden loud sounds', desc: 'Smooths out many crashes at once.', type: 'switch', def: true }, { k: 'mono', name: 'One ear sound', desc: 'Same sound in both ears.', type: 'switch', def: false }, { k: 'width', name: 'Wide sound', desc: 'How far left and right sounds spread.', type: 'slider', min: 0, max: 1.5, step: .1, def: 1 }, { k: 'balance', name: 'Left or right', desc: 'Move all sound to one side.', type: 'slider', min: -1, max: 1, step: .1, def: 0 }, { k: 'spatial', name: 'Sound follows the toys', desc: 'Sounds come from the side where they happen.', type: 'switch', def: true },
  { k: 'bass', name: 'Bass', desc: 'Deep sounds.', type: 'slider', min: -1, max: 1, step: .1, def: 0 }, { k: 'treble', name: 'Treble', desc: 'High, bright sounds.', type: 'slider', min: -1, max: 1, step: .1, def: 0 }, { k: 'hitBass', name: 'Heavy hits', desc: 'Adds weight to thumps and slams.', type: 'slider', min: 0, max: 1, step: .1, def: .3 }, { k: 'reverb', name: 'Echo', desc: 'How much the room rings.', type: 'slider', min: 0, max: 1.5, step: .1, def: 1 }, { k: 'sfxVary', name: 'Mix up the sounds', desc: 'Each hit sounds a little different.', type: 'switch', def: true },
  { k: 'heartbeat', name: 'Low health heartbeat', desc: 'A soft heartbeat when you are nearly out.', type: 'switch', def: true }, { k: 'narrBeeps', name: 'Announcer voice', desc: 'Little voice sounds when the announcer talks.', type: 'switch', def: true }, { k: 'muteHidden', name: 'Quiet when away', desc: 'Stops all sound when you look at another window.', type: 'switch', def: true }, { k: 'soundCaptions', name: 'Sound captions', desc: 'Shows important sounds as words.', type: 'switch', def: false }
];
const DEF = {}; for (const s of SETTINGS) DEF[s.k] = s.def;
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
// measured loudness fixes in dB, so every tune and room is equally loud: tunes [calm, fight, danger, last seconds], rooms, room sounds
const REVL = 2.4, TRIM = {"title":[4.7,4.7,4.7,4.7],"lobby":[4.1,4.1,4.1,4.1],"map":[4.8,4.8,4.8,4.8],"cutscene":[3.8,3.8,3.8,3.8],"results":[5.1,5.1,5.1,5.1],"credits":[5.7,5.7,5.7,5.7],"victory":[3.5,3.5,3.5,3.5],"defeat":[7,7,7,7],"home":[4.4,4.4,5.5,5.7],"musette":[3.1,5.4,5.9,6.1],"candy":[4.7,5.8,6.9,7],"diner":[1.7,3.3,4.4,4.5],"folk":[1.7,3.8,4.7,4.9],"spook":[2.3,4.8,5.4,5.5],"creep":[3,5.6,6.4,6.2],"frost":[3.7,5.1,5.5,5.4],"island":[3.6,4.9,6.1,6.3],"shanty":[3.6,5.4,5,5.1],"fiesta":[2.1,4.2,5.2,5.4],"souk":[2.6,4.7,5.2,5.4],"lantern":[3.6,5.5,6,6.1],"olive":[1.3,3.1,3.9,4.3],"gears":[2.3,4.8,5.6,5.4],"orbit":[4.1,4.7,5.4,4.8],"bigtop":[3.6,5.5,5.7,5.8],"glitter":[4.4,3.8,4.9,5],"castle":[1.1,3,3.5,3.2],"ember":[1.4,3.4,3.9,3.6],"nightjazz":[1.8,3.9,5.2,5.1],"tea":[3,4.1,4.8,5.1],"boss0":[0.2,2.2,2.6,2.5],"boss1":[2.7,4.4,5.1,5],"boss2":[0.4,2.1,3.1,3],"boss3":[1.6,3.4,3.1,2.9],"boss4":[-0.5,0.8,1.3,1]}, RTRIM = {"c0":1,"c1":0.5,"c2":0.4,"c3":0.5,"c4":0.3,"night":0.7,"diner":0.5,"haunted":0.2,"space":0.5,"cottage":0.7,"pantry":0.5,"nook":0.4,"bakery":0.4,"farmhouse":0.1,"tearoom":0.7,"lemonade":0.3,"cookiefactory":0.3,"cereal":0.6,"picnic":0.4,"pizzeria":0.2,"sushibar":0.3,"taco":0.4,"noodle":0.2,"burger":0.9,"donut":0.3,"candy":1,"icecream":0.7,"diner3":1.2,"spice":0.4,"larder":0.8,"pumpkin":0.3,"vampire":0.5,"witch":0.6,"graveyard":1.4,"lab":-0.4,"swamp":1.2,"midfridge":0.8,"orchard":0.1,"cobweb":1.4,"volcano":0.4,"igloo":0.5,"underwater":1,"spacegalley":0.3,"treehouse":1.4,"oasis":0.7,"pirate":0.4,"castle":0.4,"cloud":0.5,"robot":0.5,"giant":-0.2,"disco":0.7,"neon":-0.2,"palace":0.1,"clockwork":1.2,"circus":-0.3,"microwave":0.1,"arcade":0.9,"sprinkle":0.3,"bananalair":0.3,"attic":1.1,"cabin":0.4,"greenhouse":0.8,"lighthouse":-0.2,"treebakery":0.3,"windmill":0.3,"beach":0.7,"camp":0.4,"library":1.4,"gazebo":0.7,"paris":0.1,"tokyo":-0.1,"mexico":0.3,"india":0.3,"italy":0.6,"greece":0.6,"bbq":0.9,"luau":0.4,"teahouse":0.3,"bazaar":-0.1,"dungeon":-0.3,"zombie":0.6,"mummy":0.5,"alien":0.2,"gingerhouse":0,"toybox":0.5,"bubblebath":0.9,"wizardtower":1.1,"cave":1.3,"opera":0.3,"lavalake":0.2,"blizzard":-0.6,"submarine":0.5,"moonbase":0.4,"diningcar":0.2,"rooftop":0.3,"biscuittin":0.2,"stormdeck":-0.4,"dinodig":0.2,"chocolate":0.3,"airplane":1.1,"icepalace":0.7,"casino":0.1,"backstage":-0.6,"pinball":0.5,"carnival":1,"rainbow":0,"jellybean":1.2,"volcanolair":0.2,"grandfinale":-0.1},
  BTRIM = {"c0":-8.1,"c1":-5.1,"c2":-7.8,"c3":2,"c4":-0.1,"night":-8.1,"diner":-8.8,"haunted":0.5,"space":-9.4,"cottage":-0.4,"pantry":3.9,"nook":4.1,"bakery":0.3,"farmhouse":2.7,"tearoom":-4.7,"lemonade":-1.8,"cookiefactory":-5.8,"cereal":-8.1,"picnic":2.1,"pizzeria":-5.1,"sushibar":-5.1,"taco":-4.1,"noodle":-4.8,"burger":-5.2,"donut":-1.3,"candy":5.5,"icecream":-6.8,"diner3":-9.5,"spice":-6.6,"larder":0.5,"pumpkin":-0.6,"vampire":-1.8,"witch":-3.6,"graveyard":0.3,"lab":-3.6,"swamp":1.1,"midfridge":-8.1,"orchard":-0.3,"cobweb":1.5,"volcano":-3.8,"igloo":-1.8,"underwater":-3,"spacegalley":-9.3,"treehouse":1,"oasis":-2.9,"pirate":-5.8,"castle":-0.2,"cloud":-1.6,"robot":-5.8,"giant":0.5,"disco":-1.9,"neon":-4.8,"palace":-2.3,"clockwork":2.8,"circus":-6.1,"microwave":-7.6,"arcade":0.2,"sprinkle":0.7,"bananalair":-4.4,"attic":-4.3,"cabin":-1.2,"greenhouse":-3.8,"lighthouse":-5.6,"treebakery":-0.1,"windmill":0.2,"beach":-4.2,"camp":-1.1,"library":-3,"gazebo":-0.9,"paris":-4.4,"tokyo":-4.6,"mexico":-6.2,"india":-7.8,"italy":-4.9,"greece":-6.8,"bbq":-4.8,"luau":-6.2,"teahouse":-6.7,"bazaar":-7.3,"dungeon":0.7,"zombie":-6.6,"mummy":-1.1,"alien":-8.9,"gingerhouse":2.6,"toybox":3.6,"bubblebath":-0.8,"wizardtower":3.3,"cave":2.8,"opera":0.1,"lavalake":-5.1,"blizzard":-8.1,"submarine":-7.6,"moonbase":-9.5,"diningcar":-4.1,"rooftop":-1.2,"biscuittin":-3.4,"stormdeck":-12.8,"dinodig":-2.8,"chocolate":-5,"airplane":-6.3,"icepalace":-2.3,"casino":-4.5,"backstage":2.2,"pinball":-2.7,"carnival":-6.8,"rainbow":0.1,"jellybean":0.5,"volcanolair":-4.2,"grandfinale":-3.1,"bed:home":5.2,"bed:fridge":-9.6,"bed:clock":3.2,"bed:crickets":4.4,"bed:fire":0.1,"bed:rain":-5.2,"bed:wind":2.1,"bed:birds":9.3,"bed:drip":0.8,"bed:water":1,"bed:bubbles":0.6,"bed:bakehouse":2.8,"bed:garden":1.6,"bed:nightwoods":1,"bed:diner":-2.3,"bed:restaurant":-4.3,"bed:street":0.1,"bed:market":-6.1,"bed:shop":0.2,"bed:haunted":2.3,"bed:graveyard":5,"bed:cellar":0.4,"bed:cauldron":-2.8,"bed:lab":-2.7,"bed:swamp":1.7,"bed:tomb":0.9,"bed:ice":5,"bed:icebox":-7.9,"bed:blizzard":-7.7,"bed:lava":-4.5,"bed:cave":4.8,"bed:sea":-5.3,"bed:ship":-6.6,"bed:storm":-12.1,"bed:deepsea":-4.1,"bed:jungle":0.3,"bed:desert":-1.6,"bed:camp":-1.3,"bed:factory":-6,"bed:clockshop":3.2,"bed:machinehum":-7.7,"bed:train":-3.2,"bed:plane":-7.3,"bed:city":0.3,"bed:hall":5,"bed:tower":4.2,"bed:library":5.6,"bed:attic":4.4,"bed:theatre":2.6,"bed:space":-9.4,"bed:aliens":-3.3,"bed:sky":-1,"bed:circus":-6.1,"bed:arcade":0.2,"bed:club":5.7,"bed:casino":-1.6,"bed:sweets":7.5,"bed:bath":-1.2,"bed:menu":4.2,"menu":4.4};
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
