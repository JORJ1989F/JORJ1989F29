'use strict';
/* Post Beta lighting pass. Produced by Jack Orville Rose Jr.
   One entry for every stop on the round. Each entry says, in words, how the place is lit (the light plan in REMASTER.md is made from these words),
   and holds the few numbers that make it so. The numbers sit on top of the place's own look, and change only light, never the ground or the rules.
   az: turns the sun or the main light around the place, in degrees. lo: how low it hangs (0 high, 1.5 very low). ex: exposure. bnc: how much light bounces off the ground.
   amb, sun, dim, gob, lan: as in light.js. r: changes for one room, by its number. */
const LIGHT = { at: {} };
LIGHT.of = (n, ri) => { const e = LIGHT.at[n]; if (!e) return {}; const o = { ...(e.set || {}) }; const q = e.r && e.r[ri]; if (q) Object.assign(o, q); return o; };
