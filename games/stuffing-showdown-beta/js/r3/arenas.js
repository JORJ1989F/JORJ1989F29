// Every arena's own design: its landmark, painted ground, light, crowd, litter and life. Built on top of the furniture plans in rooms.js. Produced by Jack Orville Rose Jr.
import { ROOMS3 as BASE } from './rooms.js';
export const A = {
  night: { lm: 'L_night', B: 'fridge cabdraw cabflat/sink cab^toasters LM cabdraw^bowlfruit cab^mixer stove/hood cab^utens _ door', W: 'wincottage@-3.55,2.05 shjars@2.55,1.85 pic1@4.35,2.35 pic1@0,2.1,1,-1 wincottage@0,2.05,1,1',
    lt: ['cosy', { key: ['#a8c4ff', 2.6, -.50, 1, -.62], en: .62 }],
    fl(P) { P.rug(0, 1.72, 4.6, 1.15, ['#7c2430', '#22324e', '#e8c878', '#c85a3c'], 'medallion').rug(-3.7, -2.32, 1.9, .72, ['#e8dcc0', '#3c6a66', '#c8503c', '#e8b850'], 'stripes'); P.paws([[-5.6, 1.9], [-3.4, .9], [-1.9, 1.0], [-1.2, -1.1], [.4, -1.7], [2.8, -1.6], [4.6, -2.5]], '#f4efe2', .5); P.dust(2.5, -1.75, .9, '#fbf6ea', .75, 900).rings(-4.7, .6, .13, '#6a3c20').splat(5.2, .9, .17, '#d8dce0', .8); },
    mask: { wear: [{ p: [[-5.8, .3], [-1.5, 1.1], [1.5, 1.1], [5.8, .3]], w: .7 }, { p: [[-1.8, -1.2], [2.2, -1.2]], w: .7 }], wet: [[5.2, .9, .6]], dust: [[2.5, -2.0, 1.5, .8, .9]] },
    card: { k: 'win', wins: 2, n: 2, m: 3, s: 5.6, sz: 3.1, at: [-.6, .15], r: 0, b: 2.2, pot: 1, once: 1, m: .92 }, beams: [], lit: [['crumbs', 60], ['flour', 90, [2.5, -1.9, 1]], ['crumbs', 40, [-2.8, -1.4, .8]], ['button', 7]], crowd: 'fox#1^chef!c bun@-2.75,0,-2.3,0,.55,-1.2 frog bear#2!n', emit: [['steam', 3.35, 1.0, -2.95]], fly: [['moth', 3, -2.6, 2.0, -1.9, .4, .3, 1.4]] }
};
export const ROOMS3 = { ...BASE }; for (const k in A) ROOMS3[k] = { ...BASE[k], ...A[k] };
