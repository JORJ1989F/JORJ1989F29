// real-loop run through the main screens. node flow.mjs [q] [wh]
import {launch} from './pw.mjs';
const q=process.argv[2]||'low',[w,h]=(process.argv[3]||'1280x720').split('x').map(Number),url=process.argv[4]||'http://127.0.0.1:8100/jorj1989f29/games/stuffing-showdown-beta/index.html';
const b=await launch(),p=await b.newPage({viewport:{width:w,height:h}}),L=[];const t0=Date.now(),T=()=>((Date.now()-t0)/1000).toFixed(0)+'s';
p.on('pageerror',e=>L.push(T()+' PE '+e.stack.slice(0,500)));p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|GL Driver|swiftshader/i.test(m.text()))L.push(T()+' '+m.type()+' '+m.text().slice(0,400)+' '+((m.location()||{}).url||''));});p.on('response',r=>{if(r.status()>=400)L.push(r.status()+' '+r.url());});p.on('requestfailed',r=>L.push('FAIL '+r.url()+' '+r.failure().errorText));
const pic=n=>p.screenshot({path:`/home/claude/work/shots/flow/${n}.jpg`,type:'jpeg',quality:85,timeout:60000}).catch(e=>L.push('pic '+n+' '+e.message.slice(0,80)));const W=ms=>p.waitForTimeout(ms);
const scene=()=>p.evaluate(()=>__G.scene&&__G.scene.constructor.name);const until=async(n,ms=60000)=>{try{await p.waitForFunction(n=>window.__G&&__G.scene&&__G.scene.constructor.name===n&&!__G.trans,n,{timeout:ms});}catch(e){L.push('never reached '+n+', at '+await scene());}};
await p.addInitScript(q=>{if(!localStorage.getItem('stuffingShowdownBeta.v1'))localStorage.setItem('stuffingShowdownBeta.v1',JSON.stringify({v:1,settings:{quality:q},tut:true,stitches:30}));},q);
await p.goto(url,{waitUntil:'domcontentloaded'});await W(2500);await pic('1splash');await until('TitleScene',90000);await W(1500);await pic('2title');console.log(T(),'title');
if(!process.env.FAST){for(const s of ['ModesScene','StoryMapScene','WardrobeScene','ProfileScene','QuickSetupScene']){await p.evaluate(s=>__G.go(()=>new __G.S[s]()),s);await until(s);await W(900);await pic('3'+s);}
await p.evaluate(()=>__G.go(()=>new __G.LobbyScene('party')));await until('LobbyScene');await W(900);await pic('4lobby');
await p.evaluate(()=>__G.go(()=>new __G.S.SettingsScene(()=>new __G.S.TitleScene())));await until('SettingsScene');await W(600);await pic('5settings');console.log(T(),'menus');
}await p.evaluate(()=>{const S=new __G.S.QuickSetupScene();__G.save.data.quick.room='night';S.play();});await until('MatchScene',90000);await W(4500);await pic('6match');for(let i=0;i<6;i++){await p.keyboard.press('Space');await p.keyboard.down('KeyD');await W(300);await p.keyboard.up('KeyD');}
await p.keyboard.press('Escape');await W(500);await pic('7pause');await p.keyboard.press('Escape');console.log(T(),'match');
await p.evaluate(()=>{const m=__G.scene.match;__G.scene.pm=null;m.paused=false;for(let i=0;i<60*240&&!m.done;i++){for(const x of m.plushies)if(x.slot>0&&i%30==0)x.hp=Math.min(x.hp,5);m.update(1/60);}window.__st=m.state+' '+m.done;});console.log(await p.evaluate(()=>window.__st));await until('ResultsScene',40000);await W(2500);await pic('8results');console.log(T(),await scene(),await p.evaluate(()=>__G.audio.ok+' '+(window.SSAudio?'new sound':'old')));
console.log(L.length?[...new Set(L)].slice(0,25).join('\n'):'CLEAN');await b.close();
