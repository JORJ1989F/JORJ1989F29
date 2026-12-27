'use strict';
/* Post Beta 0.9. Produced by Jack Orville Rose Jr.
   Resolution that follows speed: when frames run slow for a while the picture is drawn a little smaller, and sharper again when there is room.
   It never changes the picture level itself; only Auto does that. Settings, Resolution follows speed, turns it off. */
const Beta = { res: 1, version: '0.9' };
{
  let slow = 0, fast = 0, avg = 1 / 60;
  Beta.speed = dt => {
    if (!Opt.dyn || document.hidden || Mode === 'title') return; avg += (dt - avg) * .05;
    if (avg > 1 / 50) { fast = 0; if (++slow > 90 && Beta.res > .7) { slow = 0; Beta.res = Math.max(.7, Beta.res - .1); resize(); } }
    else if (avg < 1 / 58) { slow = Math.max(0, slow - 1); if (++fast > 300 && Beta.res < 1) { fast = 0; Beta.res = Math.min(1, Beta.res + .1); resize(); } }
    else { slow = Math.max(0, slow - 1); fast = 0; }
  };
}
