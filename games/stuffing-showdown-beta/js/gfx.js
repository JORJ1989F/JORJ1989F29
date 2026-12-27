// Picture settings: what they are called, what they may be set to, and the ready-made levels. Produced by Jack Orville Rose Jr
(() => {
  'use strict';
  const on = (k, group, name, desc, def, x) => ({ k, group, name, desc, type: 'switch', def, ...x }), ch = (k, group, name, desc, def, opts, x) => ({ k, group, name, desc, type: 'choice', opts, def, ...x }), sl = (k, group, name, desc, def, min, max, step, x) => ({ k, group, name, desc, type: 'slider', min, max, step, def, ...x });
  const SETTINGS = [
    ch('res', 'Display', 'Picture size', 'How many dots the 3D picture is made of. More dots look sharper and need a stronger device.', 'auto', [['auto', 'Fit my screen'], ['720', '720p'], ['1080', '1080p'], ['1440', '1440p'], ['4k', '4K']]),
    on('autoRes', 'Display', 'Keep it smooth', 'Lowers the picture size for a moment when the game gets slow.', true),
    ch('fpsCap', 'Display', 'Speed limit', 'The most pictures shown each second. A lower number saves battery.', 0, [[0, 'No limit'], [30, '30'], [60, '60'], [120, '120']]),
    on('showFps', 'Display', 'Show speed', 'Shows how many pictures you get each second.', false),
    ch('camDist', 'Display', 'Camera', 'How close the camera stays to you in a fight.', 1, [[1, 'Whole room'], [1.25, 'A little closer'], [1.5, 'Closer'], [1.75, 'Close'], [2, 'Very close']]),

    ch('msaa', 'Detail', 'Smooth edges', 'Takes the steps out of slanted lines.', 4, [[0, 'Off'], [2, 'Some'], [4, 'Smooth'], [8, 'Smoothest']]),
    ch('texQ', 'Detail', 'Surface pictures', 'How fine wood, tiles and cloth look. The room is set up again when you change this.', 'full', [['small', 'Small'], ['full', 'Full'], ['ultra', 'Finest']]),
    ch('aniso', 'Detail', 'Far floors', 'Keeps tiles and boards sharp toward the back of the room.', 4, [[1, 'Soft'], [4, 'Sharp'], [16, 'Sharpest']]),
    ch('fur', 'Detail', 'Fur', 'How thick the fur and fuzz on the toys is.', 14, [[0, 'None'], [5, 'Short'], [9, 'Soft'], [14, 'Thick'], [22, 'Fluffiest']]),
    on('fine', 'Detail', 'Rounder toys', 'Gives the fighters smoother shapes and seams.', false),
    ch('crowd', 'Detail', 'Watching toys', 'The toys that sit around the room and cheer.', 'lively', [['off', 'Nobody'], ['still', 'Sitting still'], ['lively', 'Lively']]),
    ch('clutter', 'Detail', 'Crumbs and bits', 'Leaves, crumbs and buttons lying on the floor.', 1, [[0, 'Tidy'], [.5, 'A few'], [1, 'All of it']]),
    on('yard', 'Detail', 'Gardens outside', 'Real plants behind the windows. When off, a painted view is used. The room is set up again when you change this.', true),

    ch('shadows', 'Light', 'Shadows', 'How sharp the shadows are.', 'high', [['off', 'Off'], ['low', 'Soft'], ['medium', 'Clear'], ['high', 'Sharp'], ['ultra', 'Sharpest']]),
    ch('ao', 'Light', 'Corner shade', 'Soft shade where things touch each other.', 2, [[0, 'Off'], [1, 'Light'], [2, 'Full'], [3, 'Finest']]),
    ch('reflect', 'Light', 'Shiny floors', 'Shows the toys mirrored in polished and wet floors.', 2, [[0, 'Off'], [1, 'Soft'], [2, 'Clear'], [3, 'Mirror']]),
    ch('lamps', 'Light', 'Lamps', 'How many lamps really light the room. The room is set up again when you change this.', 5, [[2, 'Two'], [5, 'Five'], [8, 'Eight']]),
    sl('bloom', 'Light', 'Glow', 'A soft glow around bright things.', 1, 0, 2, .1),
    on('dof', 'Light', 'Soft background', 'Blurs what is far away on menus and in the knock-out close-up.', true),
    on('shafts', 'Light', 'Light beams', 'Beams of light you can see in the air.', true),
    ch('particles', 'Light', 'Puffs and sparks', 'Cotton, splashes and confetti from the fight.', 1, [[.25, 'Few'], [.6, 'Some'], [1, 'All']]),
    ch('air', 'Light', 'Dust, snow and steam', 'Small things that drift through the air.', 1, [[0, 'Off'], [.5, 'Some'], [1, 'All']]),

    sl('bright', 'Picture', 'Brightness', 'Makes the whole picture lighter or darker.', 0, -1, 1, .1),
    sl('contrast', 'Picture', 'Contrast', 'Space between dark and light.', 0, -1, 1, .1),
    sl('color', 'Picture', 'Color strength', 'From gray to very bright colors.', 1, 0, 1.6, .1),
    sl('warm', 'Picture', 'Cool or warm', 'Turns the light more blue or more golden.', 0, -1, 1, .1),
    sl('sharp', 'Picture', 'Sharpness', 'Makes fine edges stand out.', .4, 0, 1, .1),
    on('film', 'Picture', 'Film look', 'A little grain and darker corners.', true),

    ch('vision', 'Comfort', 'Color help', 'Shifts colors that are hard to tell apart.', 'off', [['off', 'Off'], ['deuter', 'Green-blind'], ['protan', 'Red-blind'], ['tritan', 'Blue-blind']]),
    on('hiVis', 'Comfort', 'Easy to see', 'Thick outlines on toys, things and dangers, and a calmer room behind them.', false),
    sl('shakeAmt', 'Comfort', 'Screen shake', 'How much the picture shakes on big hits.', 1, 0, 1, .1),
    on('flash', 'Comfort', 'Soften flashes', 'Slows down blinking lights and dims flashes.', false),
    on('hitWords', 'Comfort', 'Hit words', 'Shows words like BONK when someone is hit.', true)
  ];
  const PRESETS = {
    low: { res: 'auto', autoRes: true, msaa: 2, texQ: 'small', aniso: 4, fur: 5, fine: false, crowd: 'still', clutter: .5, yard: false, shadows: 'low', ao: 0, reflect: 0, lamps: 2, bloom: 1, dof: false, shafts: true, particles: .6, air: .5, sharp: .6, film: true },
    medium: { res: 'auto', autoRes: true, msaa: 4, texQ: 'full', aniso: 4, fur: 9, fine: false, crowd: 'lively', clutter: 1, yard: true, shadows: 'medium', ao: 1, reflect: 1, lamps: 5, bloom: 1, dof: true, shafts: true, particles: 1, air: 1, sharp: .4, film: true },
    high: { res: 'auto', autoRes: true, msaa: 4, texQ: 'full', aniso: 16, fur: 14, fine: false, crowd: 'lively', clutter: 1, yard: true, shadows: 'high', ao: 2, reflect: 2, lamps: 5, bloom: 1, dof: true, shafts: true, particles: 1, air: 1, sharp: .4, film: true },
    ultra: { res: '4k', autoRes: false, msaa: 8, texQ: 'ultra', aniso: 16, fur: 22, fine: true, crowd: 'lively', clutter: 1, yard: true, shadows: 'ultra', ao: 3, reflect: 3, lamps: 8, bloom: 1, dof: true, shafts: true, particles: 1, air: 1, sharp: .4, film: true }
  };
  const LEVELS = [['low', 'Quick'], ['medium', 'Medium'], ['high', 'High'], ['ultra', '4K Ultra'], ['auto', 'Auto']], CAP = { low: 1280, medium: 1920, high: 2880, ultra: 3840 };
  const DEF = Object.fromEntries(SETTINGS.map(s => [s.k, s.def])), same = (s, l) => Object.keys(PRESETS[l]).every(k => (s[k] ?? DEF[k]) === PRESETS[l][k]);
  const nearest = s => { if (PRESETS[s.quality]) return s.quality; let b = 'medium', n = -1; for (const l in PRESETS) { const c = Object.keys(PRESETS[l]).filter(k => (s[k] ?? DEF[k]) === PRESETS[l][k]).length; if (c > n) { n = c; b = l; } } return b; };
  window.SSGfx = {
    SETTINGS, PRESETS, LEVELS, DEF, CAP,
    // write a level into the settings; 'auto' lets the game choose the level itself
    preset(s, level) { if (PRESETS[level]) Object.assign(s, PRESETS[level]); s.quality = level; return s; },
    // which level the settings match, or 'custom'
    which(s) { if (s.quality === 'auto') return 'auto'; for (const l in PRESETS) if (same(s, l)) return l; return 'custom'; },
    // after a hand-made change: leave Auto without losing what it had chosen
    set(s, k, v) { if (s.quality === 'auto' && k in PRESETS.low) this.preset(s, (window.SS3D && window.SS3D.level && window.SS3D.level()) || 'medium'); s[k] = v; if (k in PRESETS.low) s.quality = this.which(s); return s; },
    // what is really used right now
    effective(s, auto) { const l = s.quality === 'auto' ? auto || 'medium' : nearest(s), o = { ...DEF, ...s, ...(s.quality === 'auto' ? PRESETS[l] : {}) }; if (s.quality !== 'custom' && PRESETS[s.quality]) for (const k in PRESETS[l]) if (s[k] === undefined) o[k] = PRESETS[l][k]; o.level = l; o.cap = CAP[l]; return o; },
    // a quick look at the device: the level to recommend, the best it can run, and why
    guess() {
      const n = navigator, mem = n.deviceMemory || 0, cores = n.hardwareConcurrency || 4, touch = matchMedia('(pointer: coarse)').matches, dots = Math.max(screen.width, screen.height) * Math.min(devicePixelRatio || 1, 3); let max = 0, name = '', half = false;
      try { const g = document.createElement('canvas').getContext('webgl2'); if (g) { max = g.getParameter(g.MAX_TEXTURE_SIZE); half = !!g.getExtension('EXT_color_buffer_float') || !!g.getExtension('EXT_color_buffer_half_float'); const i = g.getExtension('WEBGL_debug_renderer_info'); name = String(i ? g.getParameter(i.UNMASKED_RENDERER_WEBGL) : g.getParameter(g.RENDERER)); const e = g.getExtension('WEBGL_lose_context'); if (e) e.loseContext(); } } catch (e) { }
      if (!max || !half) return { level: null, best: null, max, name, why: 'This browser cannot draw 3D, so the game uses its cartoon look.' };
      const soft = /swiftshader|llvmpipe|software|basic render/i.test(name), strong = /RTX|RX (6|7|9)\d{3}|Radeon Pro|Apple M\d|GTX 1[06-9]|Arc\b/i.test(name), weak = soft || /Intel(?!.*(Arc|Iris))|Mali-[4GT]?[1-6]|Adreno \(TM\) [3-5]/i.test(name) || mem && mem < 4 || cores < 4;
      const best = max < 8192 || touch && mem && mem < 6 ? 'high' : 'ultra', level = weak ? 'low' : touch ? 'medium' : strong ? (dots > 3000 ? 'ultra' : 'high') : 'medium';
      return { level: level === 'ultra' && best !== 'ultra' ? 'high' : level, best, max, name, soft, why: soft ? 'No graphics chip was found.' : weak ? 'Best for smaller devices like this one.' : touch ? 'A good match for phones and tablets.' : strong ? 'Your graphics chip is a strong one.' : 'A safe match for this computer.' };
    }
  };
})();
