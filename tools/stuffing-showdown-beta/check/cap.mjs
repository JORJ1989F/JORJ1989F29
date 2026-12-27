// node cap.mjs <base url> <outdir> <quality low|medium|high> <w>x<h> room room ...   pictures of real matches, stepped by hand
import {launch} from './pw.mjs'; import fs from 'fs';
const [base,out,q,wh,...rooms]=process.argv.slice(2),[w,h]=wh.split('x').map(Number); fs.mkdirSync(out,{recursive:true});
const b=await launch(),p=await b.newPage({viewport:{width:w,height:h}}); const errs=[]; p.on('pageerror',e=>{errs.push('PE '+e.message);console.log('PE',e.stack.slice(0,700))}); p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|GL Driver|swiftshader/i.test(m.text())){errs.push(m.type()+' '+m.text().slice(0,900));if(errs.length<5)console.log(errs.at(-1).slice(0,1500));}}); p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url());});
await p.addInitScript(()=>{const L=[];window.__rq=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>L.push(f);window.cancelAnimationFrame=()=>{};window.__step=()=>{const a=L.splice(0);for(const f of a)f(performance.now());};window.__auto=setInterval(()=>{if(!window.__hold)window.__step();},50);});
await p.goto(base+(base.includes('?')?'&':'?')+'debug&g='+q,{waitUntil:'load'}); 
await p.waitForFunction(()=>window.__G&&window.__G.scene&&window.SS3D&&window.SS3D.ready,null,{timeout:170000});
await p.evaluate(q=>{const G=__G;G.debug=false;G.save.data.settings.quality=q;G.applySettings();window.__hold=1;const P=SS3D.P;window.__mute=v=>{if(v){P.render=()=>{};P.r.render2=P.r.render2||P.r.render;}else delete P.render;};window.__gr=G.render;},q);
for(const r of rooms){const t0=Date.now();
  await p.evaluate(r=>{const G=__G,S=G.S,story=/^c\d$/.test(r);const mk=(c,h)=>({human:h,source:h?G.p1Source?.(false):undefined,char:c,pal:0,hat:'none',diff:1});G.trans=null;const cfg={mode:'solo',slots:[mk('bear',true),mk('fox'),mk('bun'),mk('frog')],diff:1,seed:12345,skin:'classic'};if(story){cfg.mode='story';cfg.chapter=+r[1];}else cfg.room=r;G.render=()=>{};G.startMatch(cfg);window.__hold=0;},r);
  await p.waitForFunction(()=>window.__G.scene.match&&!__G.trans&&!(window.SS3D.busy>0),null,{timeout:120000});
  const t1=Date.now();const st=await p.evaluate(()=>{window.__hold=1;const G=__G,m=G.scene.match;let n=0;while(m.state!=='play'&&n++<900)G.tick(1/60);for(let i=0;i<75;i++)G.tick(1/60);G.toasts=[];G.render=window.__gr;const P=SS3D.P,R=P.r,rr=R.render;P.render=()=>{};R.render=()=>{};for(let i=0;i<14;i++){const t=performance.now();while(performance.now()-t<40);G.render();}delete P.render;R.render=rr;G.render();return{state:m.state,ex:SS3D.ex,calls:SS3D.P.calls,tris:SS3D.P.tris};});
  await p.evaluate(()=>new Promise(r=>__rq(()=>__rq(r)))); await p.screenshot({path:`${out}/${r}.jpg`,type:'jpeg',quality:88});
  console.log(r,JSON.stringify(st),((Date.now()-t0)/1000).toFixed(1)+'s load '+((t1-t0)/1000).toFixed(1));}
console.log('errors',errs.length,errs.slice(0,8)); await b.close();
