// Produced by Jack Orville Rose Jr. Plays the engine for real in a page and checks how it behaves.
import {launch} from '/home/claude/work/pw.mjs';const b=await launch(),p=await b.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&!/404/.test(m.text())&&er.push(m.text()));await p.goto('http://127.0.0.1:8137/work/snd/test.html');
const r=await p.evaluate(async()=>{const out=[],S={},say=(k,v)=>out.push(k+': '+(typeof v==='object'?JSON.stringify(v):v)),W=ms=>new Promise(r=>setTimeout(r,ms));
 // count nodes
 let made=0;const oc=AudioContext.prototype.createGain;const cnt=['createGain','createBufferSource','createStereoPanner','createOscillator'];for(const n of cnt){const o=BaseAudioContext.prototype[n];BaseAudioContext.prototype[n]=function(){made++;return o.call(this)}}
 const a=new SSAudio(()=>S);a.sfx('hit');a.play('menu');a.update();a.voice(3,1);a.duck();a.setTension(.5);a.bed('c0');a.pause(true);a.pause(false);a.setDanger(true);a.setDanger(false);say('before init',a.ok);
 a.init();say('ctx',a.ctx.state);say('classic until loaded',!!a.song&&a.mode);a.sfx('hit');a.sfx('step_soft');a.sfx('ko');a.sfx('nonsense');a.voice(2,1.4);
 const an=a.ctx.createAnalyser();an.fftSize=8192;a.master.connect(an);const rms=()=>{const d=new Float32Array(8192);an.getFloatTimeDomainData(d);return +(10*Math.log10(d.reduce((s,v)=>s+v*v,0)/8192+1e-12)).toFixed(1)};
 const pr=[];say('load',await a.load('/jorj1989f29/games/stuffing-showdown-beta/',v=>pr.push(v)));say('progress',[pr.length,pr[pr.length-1],pr.every((v,i)=>!i||v>=pr[i-1])]);say('second load',await a.load('x'));
 let run=1;const loop=()=>{a.update();if(run)requestAnimationFrame(loop)};loop();await W(1500);say('title sounds',[a.sg&&a.sg.id,rms()]);const sg=a.sg;a.play('menu');say('same key keeps playing',a.sg===sg);
 a.play('match','cave');a.bed('cave');await W(1500);say('cave',[a.sg.id,a.sg.room,rms(),a.sg.L]);a.setTension(.5);await W(2600);say('level at .5',a.sg.L);a.setTension(.9);await W(2600);say('level at .9',a.sg.L);a.setDanger(true);await W(2600);say('danger',[a.sg.L,a.sg.k,a.act.some(x=>x.n==='heart')]);a.setDanger(false);a.setTension(.1);await W(4200);say('calm again',[a.sg.L,a.sg.k]);
 S.musicLayers=false;a.apply();a.setTension(.9);await W(2600);say('layers off stays',a.sg.L);S.musicLayers=true;
 a.pause(true);await W(700);const q=rms();a.pause(false);await W(700);say('pause vs play',[q,rms()]);S.pauseMusic='off';a.pause(true);a.bed(null);await W(1500);say('pause off',rms());a.pause(false);S.pauseMusic='soft';
 S.soundtrack='classic';a.apply();await W(900);say('live switch to classic',[!!a.song,!!a.sg,rms()]);S.soundtrack='new';a.apply();await W(1200);say('back',[!!a.song,a.sg&&a.sg.id]);
 S.menuMusic=false;a.apply();say('fight music kept',!!a.sg);a.play('menu');await W(900);say('menu music off',[!!a.sg,rms()]);S.menuMusic=true;a.apply();await W(400);say('menu music on',a.sg&&a.sg.id);
 a.play('match','c3');await W(300);a.jingle('victory');await W(1200);say('victory',[a.sg&&a.sg.id,a.sg&&a.sg.shift,rms()]);await W(8500);say('victory ended',a.sg===null);a.play('results');await W(600);a.jingle('defeat');await W(900);say('defeat',a.sg&&a.sg.id);
 for(const k of ['select','lobby','map','cutscene','credits','title','boss'])a.play(k,k==='boss'?'c3':undefined);say('boss3',a.sg.id);a.play('boss','volcano');say('boss for volcano (ch4)',a.sg.id);
 const caps=[];a.onCaption=(t,x,n)=>caps.push(t);S.soundCaptions=true;a.sfx('siren',{x:-.5});a.sfx('hit');S.soundCaptions=false;await W(50);a.sfx('warn');say('captions',caps);
 a.chicken=true;a.voice(3,1.3);a.sfx('squeak');a.chicken=false;S.narrBeeps=false;const n0=a.act.filter(x=>x.n==='voice').length;await W(700);a.act=[];a.voice(1,1);const n1=a.act.length;a.voice(1,.7);say('announcer off',[n1,a.act.length]);S.narrBeeps=true;
 for(const e of SSAudio.EFFECTS){a.sfx(e.name,{x:Math.random()*2-1})}say('limit',a.act.length);
 for(const t of SSAudio.TRACKS){if(!a.test(t.key))say('test fails',t.key)}for(const t of SSAudio.BEDS)if(!a.test(t.key))say('bed fails',t.key);for(const t of Object.keys(SSAudio.ROOMS)){a.play('match',t);a.bed(t)}a.test(null);say('after test',[a.songKey,a.roomKey,a.bedKey]);
 a.play('match','c4');a.bed('stormdeck');a.setTension(.9);await W(3000);const m0=made;await W(5000);say('new nodes per second',(made-m0)/5);say('waiting to be removed',a.dying.length);
 // suspended for a while
 await a.ctx.suspend();const z=performance.now();await W(1200);a.wake();await W(600);say('after sleep',[a.ctx.state,rms()]);
 // long gap without update
 run=0;await W(2500);run=1;loop();await W(500);say('after 2.5 s without update',[a.sg.id,rms()]);
 // hidden
 Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));await W(300);say('hidden',a.ctx.state);Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'));await W(400);say('shown',a.ctx.state);
 S.muteHidden=false;Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));run=0;await W(1800);say('hidden, setting off',[a.ctx.state,rms(),!!a._bg]);Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'));say('timer gone',!a._bg);
 const b=new SSAudio(()=>null);b.init();say('missing files',await b.load('/nothing/'));b.play('match','c0');b.update();b.sfx('hit');b.sfx('ko');b.bed('c0');b.voice(3,1);b.jingle('defeat');say('falls back',[b.mode,b.state]);
 const c=new SSAudio();c.init();c.play('menu');c.update();say('no settings ok',c.ok);return out});
console.log(r.join('\n'));console.log('errors',er);await b.close();
