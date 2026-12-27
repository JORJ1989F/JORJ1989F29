// Produced by Jack Orville Rose Jr. The settings the other tests do not cover.
import {launch} from '/home/claude/work/pw.mjs';const b=await launch(),p=await b.newPage();await p.goto('http://127.0.0.1:8137/work/snd/test.html');console.log(await p.evaluate(async()=>{const S={},a=new SSAudio(()=>S),W=ms=>new Promise(r=>setTimeout(r,ms)),o=[];a.init();await a.load('/jorj1989f29/games/stuffing-showdown-beta/');let run=setInterval(()=>a.update(),16);
a.play('match','c0');for(const v of[.65,0,1]){S.duckAmt=v;a.duck();await W(350);o.push('duck '+v+' -> music at '+a.duckG.gain.value.toFixed(2));await W(2200)}
for(const v of[false,true]){S.heartbeat=v;a.act=[];a.setDanger(true);await W(1300);o.push('heartbeat '+v+' -> beats '+a.act.filter(x=>x.n==='heart').length);a.setDanger(false)}
a.setDanger(true,'time');a.act=[];await W(1300);o.push('danger by time -> beats '+a.act.filter(x=>x.n==='heart').length);
for(const v of[false,true]){S.musicRush=v;await W(2300);o.push('rush '+v+' -> key +'+a.sg.k+', beat '+a.sg.spb.toFixed(3)+'s')}
for(const v of[false,true]){S.sfxVary=v;const r=new Set();for(let i=0;i<6;i++){a.act=[];a.sfx('hit',{force:1});r.add(a.act[0].s.playbackRate.value.toFixed(3)+a.act[0].s.buffer.length)}o.push('vary '+v+' -> different hits '+r.size+' of 6')}
return o.join('\n')}));await b.close();
