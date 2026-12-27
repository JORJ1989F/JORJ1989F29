import fs from 'fs';const B='/home/claude/jorj1989f29/games/stuffing-showdown-beta/';
// pull ROOMS3 through a stub of three/kit so names can be checked without a browser
let t=fs.readFileSync(B+'js/r3/arenas.js','utf8'),r=fs.readFileSync(B+'js/r3/rooms.js','utf8');
const m=new Set(fs.readdirSync(B+'data/m').map(f=>f.replace('.bin',''))),toys=new Set(fs.readdirSync(B+'data/toys').map(f=>f.replace('.bin','')));
for(const [i,l] of t.split('\n').entries()){const c=/crowd: '([^']*)'/.exec(l);if(c)for(const w of c[1].split(/\s+/).filter(Boolean)){const k=/^[a-z0-9]+/.exec(w)[0],h=/\^(\w+)/.exec(w);if(!toys.has(k))console.log(i+1,'toy',w);if(h&&!m.has('h_'+h[1]))console.log(i+1,'hat',w);}
 for(const f of ['B','L','R','W','H','P','S','top','yard']){const q=new RegExp('[ {,]'+f+": '([^']*)'").exec(l);if(q)for(const w of q[1].trim().split(/\s+/).filter(Boolean)){if(w[0]==='_'||w==='-')continue;for(const p of w.split(/[+&]/)){const k=/^[a-zA-Z0-9_]+/.exec(p);if(k&&!m.has(k[0]))console.log(i+1,f,w);}}}}
