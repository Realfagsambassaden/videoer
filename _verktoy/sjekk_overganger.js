// Lister elementer (vis(t0,t1)) som startet før en overgang og nå skjules etter den. Bruk: node _verktoy/sjekk_overganger.js pde/<film>
const {chromium}=require('playwright');(async()=>{const dir=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/'+dir+'/anim.html');await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const out=[];const ov=vis;
 window.vis=function(t0,t1,f){const v=ov(t0,t1,f);if(v===0){const a=kl((tv-M(t0))/0.35);const b=t1==null?1:kl((M(t1)+UT-tv)/UT);const p=iPause();if(Math.min(a,b)>0&&!p)out.push([tv.toFixed(1),t0,t1])}return v};
 for(const [pa,pb] of PAUSER){for(const dt of [0.6,3,8]){const t=M(pb)+dt;render(0,t)}}
 const s=new Set(out.map(x=>x[1]+'-'+x[2]));return [...s]});
console.log(dir, JSON.stringify(r));await b.close()})();
