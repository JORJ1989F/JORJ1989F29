/* Farm's almanac: story so far, next job, closest goals, a daily task and the neighbours. */
import { fieldbook } from '../shared-post/fieldbook.js';

const fill = d => ({ day: 1, seas: 0, year: 1, table: {}, goals: {}, stat: {}, ...d });
const places = d => Object.values(d.table).filter(t => t && t.done).length;
const st = (d, k) => d.stat[k] || 0;
const list = () => { try { return GOALS; } catch { return []; } };   /* the game's own list, from people.js */
const open = d => list().filter(g => !d.goals[g.id] && typeof g.k === 'string');

fieldbook({
  id: 'farm-beta', title: 'Farm almanac',
  load: read => { const d = read('farm-beta-1'); return d ? { ...fill(d), live: true } : fill({}); },
  onMenu: () => !!document.getElementById('title')?.getClientRects().length || !!document.getElementById('sheets')?.children.length,
  notes: [
    [d => d.live, 'The end of the lane', 'A weedy farm, a few coins and a valley that has stopped sitting down together.'],
    [d => places(d) >= 1, 'The first place', 'One place laid at the Long Table. People notice an empty bench less once somebody is on it.'],
    [d => places(d) >= 3, 'Three at table', 'Neighbours who had their own suppers for years are asking what is in yours.'],
    [d => places(d) >= 5, 'Half a table', 'Five places laid. The valley talks about the next festival as if it will be worth going to.'],
    [d => places(d) >= 10, 'One table', 'Ten places. The valley is back at one table, and the farm that started it is yours.']
  ],
  next: d => {
    if (!d.live) return ['Start a game. The first job is a hoe and five squares of earth.'];
    const out = ['Day ' + d.day + ', year ' + d.year + '. The Long Table has ' + places(d) + ' of 10 places laid.'];
    const g = open(d)[0];
    if (g) out.push('Next job on the list: ' + g.t + '.');
    return out;
  },
  goals: d => d.live ? [{ t: 'Lay ten places at the Long Table', need: 10, have: places(d) }, ...open(d).slice(0, 8).map(g => ({ t: g.t, need: g.n, have: Math.min(g.n, st(d, g.k)) }))] : [],
  daily: [['Plant 12 seeds', d => st(d, 'planted'), 12], ['Dig 10 squares', d => st(d, 'tilled'), 10], ['Catch 2 fish', d => st(d, 'fish'), 2], ['Cook 2 meals', d => st(d, 'cooked'), 2]],
  cast: [['Posy.', 'Took on the farm at the end of the lane.'], ['Postmaster Tarry.', 'Runs the post office.'], ['Grandmother Sorrel.', 'Knows what is good for you.'], ['Hobb the grocer.', 'Seeds, flour and string.'], ['Old Barley.', 'Retired. Loudly.']]
});
