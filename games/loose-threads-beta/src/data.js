/* Loose Threads Beta: heroes, the unravelling gang, moves, places and story. Produced by Jack Orville Rose Jr. */
export const PRODUCER = 'Produced by Jack Orville Rose Jr';

export const HEROES = {
  pip:   { name: 'Pip Tallow',   job: 'Courier. Quick hands, quicker mouth.', species: 'fox',    body: '#d9702c', belly: '#f6e3c6', hp: 100, speed: 4.2, power: 1.0,  jump: 7.4, scale: 1.0,  wear: 'courier',  tint: '#2f6fb0', stats: [3, 3, 3] },
  juno:  { name: 'Juno Hopgood', job: 'Dance teacher. Kicks first.',          species: 'bunny',  body: '#e9ded0', belly: '#f7c9cf', hp: 85,  speed: 4.8, power: .9,   jump: 8.4, scale: .96,  wear: 'dancer',   tint: '#c2458a', stats: [2, 5, 3] },
  bruno: { name: 'Bruno Bask',   job: 'Removal man. Moves whatever is there.', species: 'bear',  body: '#8a5a36', belly: '#d9b48a', hp: 130, speed: 3.6, power: 1.3,  jump: 6.6, scale: 1.14, wear: 'overalls', tint: '#3f7a4a', stats: [5, 2, 2] },
  tilda: { name: 'Tilda Stripe', job: 'Night mechanic. Good with a pan.',     species: 'badger', body: '#5b5b66', belly: '#f1ece2', hp: 110, speed: 4.0, power: 1.12, jump: 7.0, scale: 1.04, wear: 'mechanic', tint: '#b8442f', stats: [4, 3, 4] }
};

/* hits: seconds. a = when it starts to count, b = when it stops */
export const MOVES = {
  jab1:    { dur: .28, a: .07, b: .16, reach: 1.15, wide: .75, dmg: 6,  push: 1.2 },
  jab2:    { dur: .30, a: .08, b: .17, reach: 1.15, wide: .75, dmg: 7,  push: 1.4 },
  jab3:    { dur: .46, a: .14, b: .26, reach: 1.3,  wide: .85, dmg: 12, push: 6, down: 1 },
  kick:    { dur: .52, a: .18, b: .30, reach: 1.45, wide: .8,  dmg: 13, push: 4.5, stun: .5 },
  air:     { dur: .60, a: .08, b: .50, reach: 1.3,  wide: .8,  dmg: 14, push: 5, down: 1 },
  special: { dur: .70, a: .12, b: .55, reach: 1.7,  wide: 9,   dmg: 16, push: 7, down: 1, round: 1, cost: 7 },
  knee:    { dur: .32, a: .08, b: .18, reach: 1.1,  wide: .7,  dmg: 9,  push: 0 },
  swing:   { dur: .48, a: .16, b: .30, reach: 1.9,  wide: 1.2, dmg: 18, push: 6, down: 1 },
  shoot:   { dur: .34, a: .10, b: .12, reach: 0,    wide: 0,   dmg: 12, push: 3 },
  throw:   { dur: .40, a: .14, b: .16, reach: 0,    wide: 0,   dmg: 16, push: 6 },
  foe:     { dur: .80, a: .42, b: .54, reach: 1.15, wide: .7,  dmg: 8,  push: 2 },
  foeKick: { dur: 1.0, a: .52, b: .66, reach: 1.4,  wide: .75, dmg: 12, push: 4, down: 1 },
  foeDive: { dur: .95, a: .35, b: .75, reach: 1.2,  wide: .9,  dmg: 12, push: 4, down: 1, lunge: 7 },
  foeToss: { dur: .95, a: .48, b: .52, reach: 0,    wide: 0,   dmg: 10, push: 3 },
  charge:  { dur: 1.7, a: .65, b: 1.55, reach: 1.3, wide: 1.1, dmg: 18, push: 8, down: 1, lunge: 9 },
  slam:    { dur: 1.25, a: .68, b: .82, reach: 3.0, wide: 9,   dmg: 18, push: 7, down: 1, round: 1 },
  spin:    { dur: 2.0, a: .55, b: 1.75, reach: 1.6, wide: 9,   dmg: 14, push: 6, down: 1, round: 1, lunge: 3.4 }
};

export const WEAPONS = {
  broom:   { name: 'Broom',          uses: 14, reach: 2.2, dmg: 16 },
  pan:     { name: 'Frying pan',     uses: 12, reach: 1.7, dmg: 24 },
  bat:     { name: 'Foam bat',       uses: 18, reach: 1.9, dmg: 18 },
  yarn:    { name: 'Yarn ball',      uses: 3,  thrown: 1,  dmg: 18 },
  blaster: { name: 'Button blaster', uses: 10, gun: 1,     dmg: 13 },
  plank:   { name: 'Loose plank',    uses: 9,  reach: 2.0, dmg: 20 },
  pipe:    { name: 'Lamp post',      uses: 12, reach: 2.3, dmg: 22 },
  /* things lifted off the street: swung, or held overhead and thrown */
  chair:   { name: 'Chair',          uses: 7,  reach: 1.9, dmg: 22, prop: 1 },
  sign:    { name: 'Shop sign',      uses: 10, reach: 2.1, dmg: 19, prop: 1 },
  crate:   { name: 'Crate',          uses: 1,  thrown: 1, over: 1, dmg: 28, pierce: 3, prop: 1 },
  barrel:  { name: 'Barrel',         uses: 1,  thrown: 1, over: 1, dmg: 26, pierce: 4, prop: 1 },
  pot:     { name: 'Flower pot',     uses: 1,  thrown: 1, over: 1, dmg: 22, pierce: 1, prop: 1 },
  bin:     { name: 'Bin',            uses: 1,  thrown: 1, over: 1, dmg: 24, pierce: 2, prop: 1 },
  bench:   { name: 'Bench',          uses: 1,  thrown: 1, over: 1, dmg: 34, pierce: 6, prop: 1 },
  keg:     { name: 'Fizz keg',       uses: 1,  thrown: 1, over: 1, dmg: 20, pierce: 1, prop: 1 }
};

/* what stands about: how much it takes to break, how wide it is, what it is made of */
export const PROPS = {
  crate:  { hp: 14, r: .48, stuff: 'wood',  c: '#c99a60' },
  barrel: { hp: 16, r: .44, stuff: 'wood',  c: '#c0453a' },
  pot:    { hp: 6,  r: .34, stuff: 'clay',  c: '#c87048' },
  bin:    { hp: 18, r: .42, stuff: 'metal', c: '#7a9a8a' },
  chair:  { hp: 10, r: .36, stuff: 'wood',  c: '#a86a38' },
  sign:   { hp: 10, r: .34, stuff: 'wood',  c: '#e8c070' },
  bench:  { hp: 24, r: .62, stuff: 'wood',  c: '#8a5a30', leaves: 'plank' },
  keg:    { hp: 7,  r: .40, stuff: 'metal', c: '#e8483c', blast: 2.7 },
  lamp:   { hp: 20, r: .30, stuff: 'metal', c: '#3a3f48', leaves: 'pipe' },
  stall:  { hp: 48, r: .72, stuff: 'wood',  c: '#2f8a7a', loot: 3 },
  vendor: { hp: 62, r: .66, stuff: 'metal', c: '#3a70c0', loot: 4 }
};

/* the gang: outline first, so each is told apart at a glance */
export const FOES = {
  snip:   { name: 'Snip',       species: 'mouse',  body: '#a9a4ad', hp: 30, speed: 2.6, scale: .84, wear: 'bandana', tint: '#d0342c', moves: ['foe'], score: 300 },
  scruff: { name: 'Scruff',     species: 'dog',    body: '#b08a55', hp: 44, speed: 2.3, scale: 1.0,  wear: 'jacket',  tint: '#3a3f55', moves: ['foe', 'foe', 'foeKick'], score: 450 },
  prowl:  { name: 'Prowl',      species: 'cat',    body: '#3c3440', hp: 38, speed: 3.3, scale: .96, wear: 'sash',    tint: '#e3b62c', moves: ['foe', 'foeDive'], score: 600 },
  chuck:  { name: 'Chuck',      species: 'monkey', body: '#8a4f2a', hp: 36, speed: 2.4, scale: .95, wear: 'satchel', tint: '#2d8a86', moves: ['foeToss', 'foe'], score: 550, ranged: 1 },
  brick:  { name: 'Brick',      species: 'walrus', body: '#8d6f63', hp: 92, speed: 1.7, scale: 1.28, wear: 'overalls', tint: '#7a4a2a', moves: ['foe', 'foeKick'], score: 900, heavy: 1 },
  gnaw:   { name: 'Gnaw',       species: 'beaver', body: '#7b5030', hp: 58, speed: 2.2, scale: 1.04, wear: 'helmet',  tint: '#e07a1f', moves: ['foe', 'foeKick'], score: 700, guard: .45 },
  hopper: { name: 'Hopper',     species: 'frog',   body: '#5d9a46', hp: 40, speed: 2.8, scale: .92, wear: 'goggles', tint: '#8c2fb0', moves: ['foeDive'], score: 600 },
  drone:  { name: 'Night Wing', species: 'bat',    body: '#4a3a6a', hp: 34, speed: 3.4, scale: .9,  wear: 'sash',    tint: '#35c0c8', moves: ['foeDive', 'foe'], score: 650 }
};

export const BOSSES = {
  liftcap:  { name: 'Captain Buttress', species: 'goat',      body: '#cfc4b4', hp: 280, speed: 2.4, scale: 1.34, wear: 'captain', tint: '#24305c', moves: ['foe', 'charge', 'foeKick'], score: 5000 },
  haul:     { name: 'Big Haul',         species: 'walrus',    body: '#6f5a66', hp: 340, speed: 1.9, scale: 1.6,  wear: 'overalls', tint: '#c8502a', moves: ['foe', 'foeToss', 'slam'], score: 6000, heavy: 1 },
  warden:   { name: 'Old Hollow',       species: 'owl',       body: '#7a5a3a', hp: 320, speed: 2.9, scale: 1.4,  wear: 'scarf',   tint: '#2e6b4f', moves: ['foe', 'foeDive', 'charge'], score: 7000 },
  conductor:{ name: 'The Conductor',    species: 'tortoise',  body: '#6d8a4a', hp: 380, speed: 2.1, scale: 1.45, wear: 'captain', tint: '#7a1f2b', moves: ['foe', 'spin', 'foeKick'], score: 8000, heavy: 1 },
  dock:     { name: 'Dockmaster Plate', species: 'armadillo', body: '#a98668', hp: 400, speed: 2.7, scale: 1.45, wear: 'helmet',  tint: '#e0b02a', moves: ['foe', 'spin', 'charge', 'foeKick'], score: 9000 },
  floe:     { name: 'Sleet',            species: 'penguin',   body: '#2c3550', hp: 260, speed: 3.2, scale: 1.3,  wear: 'scarf',   tint: '#4fb8e8', moves: ['foe', 'foeDive', 'charge'], score: 6000 },
  squall:   { name: 'Squall',           species: 'penguin',   body: '#4a2c3c', hp: 260, speed: 2.9, scale: 1.34, wear: 'goggles', tint: '#f07030', moves: ['foe', 'foeToss', 'slam'], score: 6000 },
  moth:     { name: 'Dr. Mothwell',     species: 'moth',      body: '#b9a98e', hp: 620, speed: 3.0, scale: 1.55, wear: 'labcoat', tint: '#efe9da', moves: ['foe', 'foeToss', 'foeDive', 'slam', 'spin'], score: 20000, summons: ['drone', 'snip'] }
};

/* seven places, three stages each. Each segment of a stage is a list of waves. */
const w = s => s.split('|').map(a => a.trim().split(/\s+/));
const S = (name, ...segs) => ({ name, segs: segs.map(w) });
export const PLACES = [
  { id: 'tower', name: 'Spool Tower', sign: 'tower', theme: 'tower', boss: 'liftcap', stages: [
    S('The lobby',        'snip snip | snip scruff', 'scruff scruff snip', 'scruff snip snip | brick'),
    S('The service lift', 'scruff scruff', 'snip snip snip | prowl scruff', 'scruff prowl | scruff scruff'),
    S('The top office',   'snip scruff scruff', 'prowl prowl | brick snip', 'BOSS liftcap') ] },
  { id: 'market', name: 'Button Market', sign: 'market', theme: 'market', boss: 'haul', stages: [
    S('Market Street',    'scruff snip snip | chuck scruff', 'prowl scruff snip', 'brick scruff | chuck chuck'),
    S('The covered row',  'chuck scruff scruff', 'gnaw snip snip | prowl prowl', 'brick gnaw'),
    S('The delivery yard','scruff scruff chuck', 'gnaw gnaw | snip snip prowl', 'BOSS haul') ] },
  { id: 'park', name: 'Lantern Park', sign: 'park', theme: 'park', boss: 'warden', stages: [
    S('The iron gate',    'hopper hopper | scruff prowl', 'snip snip hopper chuck', 'gnaw hopper | prowl prowl'),
    S('The bandstand',    'scruff hopper chuck', 'brick hopper | gnaw prowl', 'chuck chuck scruff scruff'),
    S('The duck pond',    'hopper hopper hopper', 'brick prowl | gnaw scruff', 'BOSS warden') ] },
  { id: 'under', name: 'The Undertrack', sign: 'under', theme: 'under', boss: 'conductor', stages: [
    S('Platform two',     'scruff prowl gnaw', 'drone drone | snip snip scruff', 'brick chuck | gnaw gnaw'),
    S('The night train',  'scruff scruff | prowl', 'gnaw chuck snip', 'drone prowl scruff | brick scruff'),
    S('The end of the line', 'drone drone hopper', 'gnaw brick | prowl prowl chuck', 'BOSS conductor') ] },
  { id: 'docks', name: 'Ribbon Docks', sign: 'docks', theme: 'docks', boss: 'dock', stages: [
    S('The quay',         'scruff gnaw chuck', 'brick prowl | drone drone', 'gnaw scruff scruff | prowl hopper'),
    S('The cargo deck',   'chuck chuck gnaw', 'brick brick | snip snip snip', 'prowl drone gnaw | scruff scruff'),
    S('The crane bridge', 'drone prowl prowl', 'brick gnaw | chuck hopper scruff', 'BOSS dock') ] },
  { id: 'rig', name: 'Thimble Rig', sign: 'rig', theme: 'rig', boss: 'floe', stages: [
    S('The landing deck', 'gnaw gnaw drone', 'brick prowl prowl | drone drone', 'scruff scruff chuck | gnaw brick'),
    S('The windmills',    'hopper drone drone', 'gnaw chuck chuck | brick prowl', 'prowl prowl hopper | brick gnaw'),
    S('The pump room',    'brick gnaw drone', 'prowl chuck gnaw | brick brick', 'BOSS floe squall') ] },
  { id: 'works', name: 'The Mothworks', sign: 'works', theme: 'works', boss: 'moth', stages: [
    S('The thread lab',   'drone gnaw prowl', 'brick chuck drone | gnaw gnaw', 'prowl prowl hopper | brick drone'),
    S('The unpicking floor', 'brick brick chuck', 'drone drone drone | gnaw prowl', 'scruff prowl gnaw | brick brick'),
    S('The cocoon roof',  'gnaw drone prowl', 'brick brick | prowl prowl drone', 'BOSS moth') ] }
];
/* a fourth stretch for every stage, mixed from the neighbours that live there */
for (const p of PLACES) p.stages.forEach((st, i) => {
  const all = p.stages.flatMap(q => q.segs.flat(2)).filter(k => FOES[k]); const pick = n => all[(i * 7 + n * 5) % all.length];
  st.segs.splice(1, 0, [[pick(0), pick(1), pick(2)], [pick(3), pick(4)].concat(i ? [pick(5)] : [])]);
});
export const STAGES = [];
PLACES.forEach((p, pi) => p.stages.forEach((s, si) => STAGES.push(Object.assign({ place: p, pi, si, i: pi * 3 + si }, s))));

export const DIFF = {
  easy:   { name: 'Gentle',   hp: .75, dmg: .6,  rush: 1, continues: 5 },
  normal: { name: 'Standard', hp: 1,   dmg: 1,   rush: 2, continues: 3 },
  hard:   { name: 'Tough',    hp: 1.25, dmg: 1.3, rush: 3, continues: 3 }
};

/* what each place leaves lying about (names repeat to make them commoner) */
export const PROPSET = {
  tower:  ['pot', 'chair', 'pot', 'crate', 'bench', 'lamp', 'keg', 'bin', 'chair', 'vendor'],
  market: ['crate', 'crate', 'barrel', 'sign', 'stall', 'pot', 'chair', 'keg', 'bin', 'stall'],
  park:   ['bin', 'bench', 'pot', 'sign', 'lamp', 'barrel', 'keg', 'bench', 'pot', 'stall'],
  under:  ['bin', 'bench', 'vendor', 'crate', 'sign', 'keg', 'chair', 'crate', 'bin', 'barrel'],
  docks:  ['barrel', 'crate', 'barrel', 'crate', 'keg', 'sign', 'lamp', 'bench', 'bin', 'stall'],
  rig:    ['barrel', 'keg', 'crate', 'bin', 'keg', 'lamp', 'chair', 'barrel', 'vendor', 'sign'],
  works:  ['keg', 'barrel', 'crate', 'pot', 'keg', 'chair', 'lamp', 'bin', 'vendor', 'bench']
};
/* something that tears across the street now and then */
export const HAZARD = { tower: 'A runaway spool', market: 'A runaway cart', park: 'A giant ball of yarn', under: 'A luggage trolley', docks: 'A rolling cargo drum', rig: 'A loose buoy', works: 'A thread saw' };

/* story panels: [speaker, line]. 'hero' is whoever you picked */
export const STORY = {
  intro: { bg: 0, cast: ['hero', 'gran'], lines: [
    ['Narrator', 'Buttonbury is sewn together by one very long thread.'],
    ['Gran Purl', 'Somebody is pulling it. This morning the post office lost a whole wall.'],
    ['hero', 'Who unpicks a post office?'],
    ['Gran Purl', 'Dr. Mothwell. His vans are parked at Spool Tower. Mind your seams.'] ] },
  tower: { bg: 0, cast: ['hero', 'liftcap'], lines: [['Captain Buttress', 'Lift is out of order. So are you.'], ['hero', 'I only want the doctor.'], ['Captain Buttress', 'Everyone wants the doctor. Nobody books.']] },
  market: { bg: 1, cast: ['hero', 'haul'], lines: [['hero', 'Tower is clear. His thread lorry went to the market.'], ['Big Haul', 'Forty spools on board and I am not giving back one.']] },
  park: { bg: 2, cast: ['hero', 'warden'], lines: [['Gran Purl', 'The lorry is empty. He is stringing something across the park.'], ['Old Hollow', 'Who walks my park at this hour?'], ['hero', 'Someone with a town to mend.']] },
  under: { bg: 3, cast: ['hero', 'conductor'], lines: [['Old Hollow', 'He left by train. I should have asked for his ticket.'], ['The Conductor', 'This service does not stop for heroes.']] },
  docks: { bg: 4, cast: ['hero', 'dock'], lines: [['The Conductor', 'Very well. The crates went to the docks. Slowly.'], ['Dockmaster Plate', 'Nothing leaves my quay without a stamp. You least of all.']] },
  rig: { bg: 5, cast: ['hero', 'floe', 'squall'], lines: [['Sleet', 'Cold out, is it not?'], ['Squall', 'Colder at the bottom.'], ['hero', 'Two of you. Fine. I brought two paws.']] },
  works: { bg: 6, cast: ['hero', 'moth'], lines: [['Dr. Mothwell', 'A town held by one thread is a town begging to be unpicked.'], ['hero', 'It is begging you to stop.'], ['Dr. Mothwell', 'Then come up and darn me.']] },
  ending: { bg: 0, cast: ['hero', 'gran', 'moth'], lines: [
    ['Dr. Mothwell', 'I only wanted something to eat.'],
    ['Gran Purl', 'There is a basket of odd socks at mine. You could have knocked.'],
    ['Dr. Mothwell', '... Odd ones?'],
    ['Narrator', 'The thread was wound home by Friday. The post office wall went back on nearly straight.'] ] }
};
export const GRAN = { name: 'Gran Purl', species: 'lamb', body: '#f2ece2', hp: 1, scale: .95, wear: 'shawl', tint: '#8a5fb0' };
