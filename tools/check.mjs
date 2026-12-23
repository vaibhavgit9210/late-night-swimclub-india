// node tools/check.mjs         timetable: no gaps, every tape once a round, repeats far apart; both languages complete and drawable; which films join next January
// node tools/check.mjs tapes   also asks archive.org and dsource.in whether every file is still there, and as long as lineup.js says
import fs from 'node:fs';
const read=f=>fs.readFileSync(new URL('../'+f,import.meta.url),'utf8');
const page=read('index.html'),engine=page.slice(page.indexOf('const EPOCH='),page.indexOf('const now='))+page.slice(page.indexOf('/* ---------- timetable'),page.indexOf('const hm='));
const station=t=>new Function('now',read('lineup.js')+engine+'return {TAPES,CHANNELS,BUMPS,LOOP,EPOCH,YEAR,slots}')(()=>t);
const today=Date.now()/1e3,{TAPES,CHANNELS,BUMPS,LOOP,EPOCH,YEAR,slots}=station(today),all=c=>[...c.tapes,...(c.shorts||[])];
let bad=0;const fail=m=>{bad++;console.log('PROBLEM',m)};

CHANNELS.forEach((c,i)=>{
  const list=all(c),days=Math.max(60,3*LOOP[i]/86400),s=slots(i,EPOCH,EPOCH+days*86400),seen={};let near=Infinity;
  s.forEach((x,j)=>{
    if(j&&Math.abs(x.s-s[j-1].n)>1e-3)fail(`channel ${i+1} has a hole before ${x.k}`);
    if(x.k in seen)near=Math.min(near,x.s-seen[x.k]);seen[x.k]=x.e;
  });
  if(new Set(s.slice(0,list.length).map(x=>x.k)).size!==list.length)fail(`channel ${i+1} does not play every tape once a round`);
  console.log(`${i+1} ${c.en}: ${list.length} tapes, a round takes ${(LOOP[i]/3600).toFixed(1)} h, nothing repeats within ${(near/3600).toFixed(1)} h`);
});

const next=station(Date.UTC(YEAR+1,0,1,0,0,1)/1e3).CHANNELS.flatMap(all),on=new Set(CHANNELS.flatMap(all));
console.log(`on air: ${on.size} of ${Object.keys(TAPES).length} tapes. Joining on 1 January ${YEAR+1}: ${[...new Set(next)].filter(k=>!on.has(k)).map(k=>TAPES[k].t+' '+TAPES[k].y).join(', ')||'nothing'}`);
for(const k of on)if(TAPES[k].y>YEAR-61&&!TAPES[k].cc)fail(`${k} (${TAPES[k].y}) is not free yet`);

const hindi=/[\u0900-\u097f]/,dash=/[\u2013\u2014]/;
const odd=/[^\n -~\u00a0\u0900-\u097f\u00b7\u00d7\u00e9\u20b9\u2018\u2019\u201c\u201d\u2026\u2212]|\u092c\u094d\u091c\u093c/;          // what the pixel fonts do not have, or draw badly (see Lettering in CLAUDE.md)
const drawn=(k,...w)=>{const o=w.join('').match(odd);if(o)fail(`${k}: the pixel fonts cannot draw "${o[0]}"`)};
for(const [k,t] of Object.entries(TAPES)){
  if(!t.t||!t.th||!t.d||!t.dh||!hindi.test(t.dh)||!!t.by!==!!t.byh)fail(`${k}: words missing in one language`);
  if(dash.test([t.t,t.th,t.d,t.dh].join()))fail(`${k}: long dash`);
  drawn(k,t.t,t.th,t.d,t.dh,t.by,t.byh);
}
for(const x of [...CHANNELS.map(c=>[c.en,c.hi,c.enTag,c.hiTag]),...BUMPS.map(b=>[b.en,b.hi])]){if(x.some(w=>!w)||dash.test(x.join()))fail(`words: ${x[0]}`);drawn(x[0],...x)}

if(process.argv[2]==='tapes'){
  const sec=x=>String(x||0).split(':').reduce((a,b)=>a*60+ +b,0),keys=Object.keys(TAPES),meta={};
  const get=async(u,o)=>{for(let n=0;n<4;n++){try{const r=await fetch(u,{...o,signal:AbortSignal.timeout(2e4)});if(r.ok)return r}catch{}await new Promise(r=>setTimeout(r,1500*(n+1)))}return null};
  const ask=id=>meta[id]??=get('https://archive.org/metadata/'+encodeURIComponent(id)).then(r=>r&&r.json());
  await Promise.all(Array.from({length:8},async()=>{for(let k;k=keys.shift();){
    const t=TAPES[k];
    if(t.at){
      const r=await get('https://dsource.in/sites/default/files/'+t.f[0].n.split('/').map(encodeURIComponent).join('/'),{method:'HEAD'});
      if(!r||!/video/.test(r.headers.get('content-type')))fail(`${k}: dsource.in does not have ${t.f[0].n}`);
      continue;
    }
    const m=await ask(t.id);
    if(!m)fail(`${k}: archive.org did not answer`);
    else if(!m.files||m.is_dark)fail(`${k}: item ${t.id} is gone`);
    else for(const p of t.f){const f=m.files.find(x=>x.name===p.n);if(!f)fail(`${k}: no file ${p.n}`);else if(sec(f.length)+1<p.b)fail(`${k}: ${p.n} is ${f.length} long, the lineup says ${p.b}`)}
  }}));
  console.log(Object.keys(meta).length,'archive.org items and',Object.values(TAPES).filter(t=>t.at).length,'dsource.in files checked');
}
console.log(bad?bad+' problems':'all good');process.exitCode=bad?1:0;
