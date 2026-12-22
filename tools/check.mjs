// node tools/check.mjs         timetable: no gaps, every tape once a round, repeats far apart
// node tools/check.mjs tapes   also asks archive.org whether every file is still there and as long as lineup.js says
import fs from 'node:fs';
const read=f=>fs.readFileSync(new URL('../'+f,import.meta.url),'utf8');
const page=read('index.html'),engine=page.slice(page.indexOf('const EPOCH='),page.indexOf('const now='))+page.slice(page.indexOf('/* ---------- timetable'),page.indexOf('const hm='));
const {TAPES,CHANNELS,LOOP,EPOCH,slots}=new Function(read('lineup.js')+engine+'return {TAPES,CHANNELS,LOOP,EPOCH,slots}')();
let bad=0;const fail=m=>{bad++;console.log('PROBLEM',m)};

CHANNELS.forEach((c,i)=>{
  const all=[...c.tapes,...(c.shorts||[])],s=slots(i,EPOCH,EPOCH+60*86400),seen={};let near=Infinity;
  all.forEach(k=>TAPES[k]||fail(`CH ${i+1} wants "${k}", which is not in TAPES`));
  s.forEach((x,j)=>{
    if(j&&Math.abs(x.s-s[j-1].n)>1e-3)fail(`CH ${i+1} has a hole before ${x.k}`);
    if(x.k in seen)near=Math.min(near,x.s-seen[x.k]);seen[x.k]=x.e;
  });
  if(new Set(s.slice(0,all.length).map(x=>x.k)).size!==all.length)fail(`CH ${i+1} does not play every tape once a round`);
  console.log(`CH ${i+1} ${c.name}: ${all.length} tapes, a round takes ${(LOOP[i]/3600).toFixed(1)} h, nothing repeats within ${(near/3600).toFixed(1)} h`);
});

if(process.argv[2]==='tapes'){
  const sec=x=>String(x||0).split(':').reduce((a,b)=>a*60+ +b,0),keys=Object.keys(TAPES),meta={};
  const ask=id=>meta[id]??=(async()=>{for(let n=0;n<4;n++){try{const r=await fetch('https://archive.org/metadata/'+encodeURIComponent(id),{signal:AbortSignal.timeout(2e4)});if(r.ok)return r.json()}catch{}await new Promise(r=>setTimeout(r,1500*(n+1)))}return null})();
  await Promise.all(Array.from({length:8},async()=>{for(let k;k=keys.shift();){
    const t=TAPES[k],m=await ask(t.id);
    if(!m)fail(`${k}: archive.org did not answer`);
    else if(!m.files||m.is_dark)fail(`${k}: item ${t.id} is gone`);
    else for(const p of t.f){const f=m.files.find(x=>x.name===p.n);if(!f)fail(`${k}: no file ${p.n}`);else if(sec(f.length)+1<p.b)fail(`${k}: ${p.n} is ${f.length} long, the lineup says ${p.b}`)}
  }}));
  console.log(Object.keys(meta).length,'archive.org items checked');
}
console.log(bad?bad+' problems':'all good');process.exitCode=bad?1:0;
