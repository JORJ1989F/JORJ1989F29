/* Loose Threads Beta: every setting, saved under its own names. Produced by Jack Orville Rose Jr. */
export const KEY = 'loosethreads-beta-';
export const disk = {
  get(k) { try { return localStorage.getItem(KEY + k); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(KEY + k, v); return true; } catch (e) { return false; } },
  del(k) { try { localStorage.removeItem(KEY + k); } catch (e) { /* private browsing */ } }
};
const onoff = ['Off', 'On'], vol = ['0', '10', '20', '30', '40', '50', '60', '70', '80', '90', '100'], steps = ['-3', '-2', '-1', '0', '+1', '+2', '+3'];
const S = (tab, id, name, opts, def, about) => ({ tab, id, name, opts, def, about });
export const SET = [
  S('Graphics', 'preset', 'Quality preset', ['Quick', 'Medium', 'High', '4K Ultra', 'Auto', 'Custom'], 4, 'Sets the picture options below together.'),
  S('Graphics', 'res', 'Resolution', ['720p', '1080p', '1440p', '4K', 'Screen'], 4, 'How many pixels the 3D picture is drawn with, up to 3840 x 2160.'),
  S('Graphics', 'autores', 'Automatic resolution', onoff, 1, 'Drops a little when frames are slow, and comes back when there is room.'),
  S('Graphics', 'fps', 'Frame rate limit', ['30', '60', 'None'], 2, 'Caps drawing. The game runs at the same speed.'),
  S('Graphics', 'showfps', 'Show frame rate', onoff, 0, 'A small counter in the corner.'),
  S('Graphics', 'msaa', 'Smooth edges', ['Off', '2x', '4x'], 2, 'Anti-aliasing.'),
  S('Graphics', 'tex', 'Texture detail', ['Small', 'Full'], 1, 'Needs a reload.'),
  S('Graphics', 'aniso', 'Texture sharpness at angles', ['1x', '4x', '8x'], 2, 'Keeps floors crisp into the distance.'),
  S('Graphics', 'fur', 'Fur depth', ['4', '8', '12', '16'], 2, 'Layers of pile on every toy.'),
  S('Graphics', 'dist', 'View distance', ['Near', 'Middle', 'Far'], 2, 'How soon the haze closes in.'),
  S('Graphics', 'clutter', 'Plants and litter', ['Few', 'Some', 'All'], 2, 'Grass, scraps and small things. Takes effect at the next stage.'),
  S('Graphics', 'shadows', 'Shadows', ['Off', 'Low', 'High'], 2, 'Shadow map size.'),
  S('Graphics', 'soft', 'Shadow softness', ['Crisp', 'Soft', 'Softer'], 1, 'How shadows blur away from what casts them.'),
  S('Graphics', 'ao', 'Contact shading', onoff, 1, 'Darkens corners and under feet.'),
  S('Graphics', 'bloom', 'Glow', ['Off', 'Low', 'High'], 1, 'Light spilling from lamps.'),
  S('Graphics', 'dof', 'Depth of focus', onoff, 1, 'Softens the far distance. Never the fight.'),
  S('Graphics', 'particles', 'Stuffing and sparks', ['Few', 'Some', 'Lots'], 2, 'How much flies about when a hit lands.'),
  S('Graphics', 'comic', 'Comic effects', ['Off', 'On'], 1, 'Word bursts, speed lines and dizzy stars in fights.'),
  S('Graphics', 'lamps', 'Lamp light', ['Off', 'On'], 1, 'Lamps light what is near them.'),
  S('Graphics', 'bright', 'Brightness', steps, 3, 'Neutral is 0.'),
  S('Graphics', 'contrast', 'Contrast', steps, 3, 'Neutral is 0.'),
  S('Graphics', 'color', 'Color strength', steps, 3, 'Neutral is 0.'),
  S('Graphics', 'vig', 'Darkened corners', onoff, 1, 'A gentle frame round the picture.'),
  S('Graphics', 'grain', 'Cloth grain', onoff, 1, 'A fine weave over the picture.'),
  S('Access', 'cb', 'Color vision', ['Normal', 'Red-weak', 'Green-weak', 'Blue-weak'], 0, 'Shifts colors that are hard to tell apart.'),
  S('Access', 'vis', 'High visibility', onoff, 0, 'A bright ring under you and a red one under every foe.'),
  S('Access', 'shake', 'Screen shake', onoff, 1, 'The camera jolts on heavy hits.'),
  S('Access', 'flash', 'Soften flashes', onoff, 0, 'Removes hit flashes and screen flashes.'),
  S('Access', 'motion', 'Reduced motion', onoff, 0, 'Calmer camera and menus.'),
  S('Access', 'text', 'Larger text', onoff, 0, 'Bigger menus and labels.'),
  S('Access', 'hud', 'Health and score', ['Hidden', 'Small', 'Large'], 1, 'The top of the screen during a fight.'),
  S('Sound', 'master', 'Master volume', vol, 8, 'Everything.'),
  S('Sound', 'music', 'Music', vol, 7, 'The tunes.'),
  S('Sound', 'sfx', 'Effects', vol, 8, 'Thumps, swishes and breaks.'),
  S('Sound', 'amb', 'Background', vol, 6, 'Each place’s own air.'),
  S('Sound', 'voice', 'Voices', vol, 7, 'The mumbling in story scenes.'),
  S('Sound', 'menu', 'Menu sounds', vol, 7, 'Clicks and chimes.'),
  S('Sound', 'steps', 'Footsteps', vol, 6, 'They change with the floor.'),
  S('Sound', 'warn', 'Warnings', vol, 9, 'The sound before a foe strikes.'),
  S('Sound', 'mute', 'Mute all', onoff, 0, 'Silence.'),
  S('Sound', 'bgmute', 'Mute when in background', onoff, 1, 'Quiet when you switch away.'),
  S('Sound', 'band', 'Arrangement', ['Toy band', 'Music box'], 0, 'Two ways of playing the same tunes.'),
  S('Sound', 'layers', 'Music follows the fight', onoff, 1, 'Adds drums and drive when foes are on you.'),
  S('Sound', 'pausemus', 'Music while paused', onoff, 1, 'Or silence until you return.'),
  S('Sound', 'mono', 'Speakers', ['Stereo', 'Mono'], 0, 'One channel if you hear on one side.'),
  S('Sound', 'bal', 'Left and right balance', ['L3', 'L2', 'L1', 'Center', 'R1', 'R2', 'R3'], 3, 'Leans the sound.'),
  S('Sound', 'width', 'Stereo width', ['Narrow', 'Normal', 'Wide'], 1, 'How far apart left and right sit.'),
  S('Sound', 'night', 'Night mode', onoff, 0, 'Evens out loud and quiet.'),
  S('Sound', 'bass', 'Bass', steps, 3, 'Low end.'),
  S('Sound', 'treble', 'Treble', steps, 3, 'High end.'),
  S('Sound', 'subs', 'Story text', ['Typed', 'All at once'], 0, 'Subtitles are always shown.'),
  S('Sound', 'captions', 'Sound captions', onoff, 0, 'Names important sounds on screen.'),
  S('Sound', 'cues', 'Warning marks', onoff, 1, 'A mark over a foe about to strike.'),
  S('Sound', 'low', 'Low health alarm', onoff, 1, 'A heartbeat when you are nearly out.'),
  S('Controls', 'dead', 'Stick dead zone', ['10%', '18%', '26%', '35%'], 1, 'Ignores small stick wobble.'),
  S('Controls', 'sens', 'Stick response', ['Gentle', 'Even', 'Quick'], 1, 'Top speed is the same.'),
  S('Controls', 'swap', 'Move with', ['Left stick', 'Right stick'], 0, 'Which stick walks.'),
  S('Controls', 'invert', 'Invert up and down', onoff, 0, 'For the stick.'),
  S('Controls', 'rumble', 'Rumble', ['Off', 'Light', 'Full'], 2, 'On pads that allow it.'),
  S('Controls', 'glyph', 'Button prompts', ['Auto', 'Letters', 'Shapes', 'Keys'], 0, 'Which symbols to show.'),
  S('Controls', 'tsize', 'Touch button size', ['Small', 'Medium', 'Large'], 1, 'Phones and tablets.'),
  S('Controls', 'talpha', 'Touch button strength', ['Faint', 'Medium', 'Solid'], 1, 'How see-through they are.'),
  S('Controls', 'tpos', 'Touch button height', ['Low', 'Middle', 'High'], 0, 'Where your thumbs rest.'),
  S('Controls', 'lefty', 'Left-handed touch', onoff, 0, 'Swaps stick and buttons.'),
  S('Controls', 'ask', 'Ask graphics at start', onoff, 1, 'Brings the sample cards back at each launch.')
];
export const PRESETS = [ // Quick, Medium, High, 4K Ultra, Auto
  { res: 0, msaa: 0, tex: 0, aniso: 0, fur: 0, dist: 0, clutter: 0, shadows: 1, soft: 0, ao: 0, bloom: 0, dof: 0, particles: 0, grain: 0 },
  { res: 1, msaa: 1, tex: 0, aniso: 1, fur: 1, dist: 1, clutter: 1, shadows: 2, soft: 0, ao: 1, bloom: 1, dof: 0, particles: 1, grain: 1 },
  { res: 4, msaa: 2, tex: 1, aniso: 2, fur: 2, dist: 2, clutter: 2, shadows: 2, soft: 1, ao: 1, bloom: 1, dof: 1, particles: 2, grain: 1 },
  { res: 3, msaa: 2, tex: 1, aniso: 2, fur: 3, dist: 2, clutter: 2, shadows: 2, soft: 2, ao: 1, bloom: 2, dof: 1, particles: 2, grain: 1 },
  { res: 4, msaa: 1, tex: 1, aniso: 2, fur: 2, dist: 2, clutter: 2, shadows: 2, soft: 1, ao: 1, bloom: 1, dof: 1, particles: 1, grain: 1 }
];
const byId = Object.fromEntries(SET.map(s => [s.id, s]));
let saved = {}; try { saved = JSON.parse(disk.get('opts') || '{}') || {}; } catch (e) { saved = {}; }
const listeners = [];
export const opt = {
  byId,
  get: id => { const v = saved[id]; return v === undefined || v < 0 || v >= byId[id].opts.length ? byId[id].def : v; },
  name: id => byId[id].opts[opt.get(id)],
  set(id, v, quiet) {
    saved[id] = v;
    if (id === 'preset' && v < 5) Object.assign(saved, PRESETS[v]);
    else if (id in PRESETS[0]) saved.preset = 5;
    disk.set('opts', JSON.stringify(saved)); if (!quiet) listeners.forEach(f => f(id));
  },
  cycle(id, d) { const n = byId[id].opts.length - (id === 'preset' ? 1 : 0); opt.set(id, ((opt.get(id) + d) % n + n) % n); },
  reset(tab) { for (const s of SET) if (!tab || s.tab === tab) delete saved[s.id]; disk.set('opts', JSON.stringify(saved)); listeners.forEach(f => f('*')); },
  on: f => listeners.push(f),
  vol: id => opt.get(id) / 10
};
