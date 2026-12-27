// Produced by Jack Orville Rose Jr. Measures loudness and writes trims.json. node cal.mjs themes|levels|rooms|beds
import {pool,f} from './run.mjs';import fs from 'fs';import {execSync} from 'child_process';
globalThis.window=globalThis;new Function(fs.readFileSync('/home/claude/jorj1989f29/games/stuffing-showdown-beta/js/audio.js','utf8'))();
const {TH,RM,BD,compose}=SSAudio.parts,W=process.argv[2],P='trims.json',rd=()=>JSON.parse(fs.readFileSync(P)),T0=[-18.5,-16,-15.4,-15];
const tgt=(k,l)=>k==='cutscene'?-18:k==='map'||k==='credits'?-16.5:TH[k].once?-15.5:TH[k].lv!==undefined?-16.3:T0[l];
let J=[],M=[];const pj=(k,l,d)=>({...(TH[k].once?{jingle:k}:{play:/^boss/.test(k)?['boss','c'+k[4]]:TH[k].lv!==undefined?[k]:['match','@'+k]}),level:l,lift:l===3,dur:d});
const base=Object.keys(TH);
if(W==='themes')for(const k of base){const d=compose(k).secs;J.push({theme:k,level:1,dur:TH[k].once?d+.3:d+.2});M.push([k,TH[k].lv??1])}
if(W==='levels')for(const k of base)if(TH[k].lv===undefined)for(const l of[0,2,3]){J.push({theme:k,level:l,lift:l===3,dur:50});M.push([k,l])}
if(W==='rooms')for(const r of Object.keys(RM)){J.push({play:['match',r],level:1,dur:45});M.push([r])}
if(W==='beds'){for(const r of [...Object.keys(RM),...Object.keys(SSAudio.BEDS.reduce((o,b)=>(o[b.key]=1,o),{}))]){J.push({bed:r,dur:60,from:3});M.push([r])}J.push({bed:'menu',dur:60,from:3});M.push(['menu'])}
const res=await pool(J,4);const t=rd();let worst=0;const rows=[];
M.forEach(([k,l],i)=>{const r=res[i];if(r.err){console.log(k,r.err);return}rows.push([k,l,r]);const put=(o,d)=>{worst=Math.max(worst,Math.abs(d));return +(o+d).toFixed(1)};
 if(W==='themes'){(t.TRIM[k]=t.TRIM[k]||[0,0,0,0]);const d=tgt(k,l)-r.I;if(TH[k].lv!==undefined||process.argv[3]==='all')t.TRIM[k]=t.TRIM[k].map(x=>put(x,d));else t.TRIM[k][1]=put(t.TRIM[k][1],d)}
 if(W==='levels')t.TRIM[k][l]=put(t.TRIM[k][l],tgt(k,l)-r.I);
 if(W==='rooms')t.RTRIM[k]=put(t.RTRIM[k]||0,-16-r.I);
 if(W==='beds')t.BTRIM[k]=put(t.BTRIM[k]||0,-32-r.I)});
if(process.argv[3]!=='dry')fs.writeFileSync(P,JSON.stringify(t));fs.writeFileSync('res_'+W+'.json',JSON.stringify(rows));console.log(W,'worst step',worst.toFixed(1));
for(const [k,l,r] of rows)console.log(String(k).padEnd(15),l??'',f(r.I),'tp',f(r.tp),'min',f(r.min),'max',f(r.max),'gap',r.gap);
if(process.argv[3]!=='dry')execSync('python3 build.py');
