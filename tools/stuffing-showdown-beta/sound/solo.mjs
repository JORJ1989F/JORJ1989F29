import {pool,f} from './run.mjs';import fs from 'fs';globalThis.window=globalThis;new Function(fs.readFileSync('/home/claude/jorj1989f29/games/stuffing-showdown-beta/js/audio.js','utf8'))();
const {TH}=SSAudio.parts,J=[],ks=Object.keys(TH).filter(k=>!TH[k].once),lv=+(process.argv[2]||1);for(const k of ks)for(const g of 'LMBCD')J.push({theme:k,level:TH[k].lv??lv,dur:32,solo:[k,g]});
const r=await pool(J,4);console.log('            lead  2nd  bass band drums');ks.forEach((k,i)=>console.log(k.padEnd(10),[0,1,2,3,4].map(j=>f(r[i*5+j].I??0)).join(' '),TH[k].ld.join()));
