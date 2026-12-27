/* Posy's round book: the letter's journey so far, the next stop, goals, a daily task and who is travelling. Reads the save only. */
import { fieldbook } from '../shared-post/fieldbook.js';

const STOPS = ['Thrumhold Keep', 'Little Tarry', 'Hedge Lane', 'Fennwick', 'Slipgate Road', 'Fennwick, stamped', 'The Undercroft drains', 'Spillway Falls', 'Hum Hollow', 'Thistle Road', 'Thistlewick', 'The Crossed Wood', 'The Parcel Tube', 'Skitter Isle', 'Kilnhollow', 'Kilnhollow sandworks', 'Playbill Pass', 'Brack’s Playhouse', 'Costume Hill', 'The Grand Opera', 'Fennwick council', 'The Unsent Field', 'Cockle Bay', 'The Shelf', 'The Good Word', 'Cockle Bay, unmasked', 'Farthing Cliffs', 'Mumble’s Temple', 'Oddment', 'Topiary Vale', 'The Lamp Court', 'Mount Bellows', 'The Lamp Court, farewell', 'Thrumhold Keep, return', 'Between the lines', 'The Counting House', 'The last delivery', 'Dead Letter Office'];
const fill = s => ({ done: s.done || {}, chimes: s.chimes || {}, have: s.have || ['posy'], heroes: s.heroes || {}, coins: s.coins || 0, max: s.max || 1 });
const stops = s => Object.keys(s.done).filter(n => n <= 37).length;
const chimes = s => Object.keys(s.chimes).length;
const levels = s => s.have.reduce((a, id) => a + (s.heroes[id]?.l || 1), 0);

fieldbook({
  id: 'post-beta', title: 'Round book',
  load: read => { const s = read('post-beta-1'); return s && s.v ? { ...fill(s), live: true } : fill({}); },
  onMenu: () => { const t = document.getElementById('title'); return !!t && t.getClientRects().length > 0 && getComputedStyle(t).visibility !== 'hidden'; },
  notes: [
    [s => true, 'One registered letter', 'For Magistrate Iola Fenn, care of the Baroness. Posy will need a signature.'],
    [s => s.done[2], 'Not signed for', 'The letter goes back on the road. Posy does not leave things undelivered.'],
    [s => chimes(s) >= 1, 'A chime returns', 'Doors hold again, and post boxes are places to rest.'],
    [s => stops(s) >= 10, 'Ten stops', 'The bag is heavier with other people’s errands than with the one she came for.'],
    [s => chimes(s) >= 4, 'Four chimes', 'Lost parcels show themselves. Some things want to be found.'],
    [s => stops(s) >= 21, 'Before the council', 'Fennwick has had to hear it.'],
    [s => s.done[37], 'The last delivery', 'It is made.']
  ],
  next: s => {
    const n = Math.min(38, Math.max(1, s.max));
    return [s.done[37] ? 'The last delivery is made. The Dead Letter Office is open, and every stop can be walked again.' : 'Next stop: ' + n + '. ' + STOPS[n - 1] + '.',
      'Stock tea and honey before a long road, and look behind things. Parcels hide.'];
  },
  goals: s => [
    { t: 'Deliver all 37 stops', need: 37, have: stops(s) },
    { t: 'Ring all seven chimes', need: 7, have: chimes(s) },
    { t: 'Travel with five on the round', need: 5, have: s.have.length }
  ],
  daily: [['Clear a new stop', stops, 1], ['Gain 3 levels across the party', levels, 3], ['Put 40 coins by', s => s.coins, 40]],
  cast: [['Posy.', 'Carries the post, and means to get a signature.'], ['Dimmet.', 'A bee, though not one you would spot.'], ['Baroness Thrum.', 'Has the address, and a great many chairs.'], ['Magistrate Iola Fenn.', 'The name on the envelope.']]
});
