// every power-up: what it changes, then how often they drop, and that they are cleaned up
const go=(k,z=0)=>{begin(0,z,{gun:1});timers.length=0;zst='x';for(const p of props.slice())breakProp(p);items.slice().forEach(q=>scene.remove(q.m));items.length=0;P.inv=0;P.p.set(0,.1,0);run(10);if(k){dropPU(k,V(1,1,0));run(40);if(items.length)console.log(k,'NOT PICKED UP')}};const from=V(0,1,-20);
const dm=(x,z,kind='heavy')=>{const e=spawn(kind,x,z);e.K={...e.K,sp:0};e.cd=99;e.inv=0;e.hp=e.max=1e6;return e};
const cmp=(n,k,f)=>{go(null);const a=f();go(k);console.log(n,'without',a,'with',f())};
cmp('rapid: gun shots in 2s','rapid',()=>{const n=new Set();run(120,['fire'],()=>proj.forEach(q=>n.add(q)));return n.size});
cmp('double: 100 hit','double',()=>{const e=dm(0,-12);hurtE(e,100);return 1e6-e.hp});cmp('star: 40 hit','star',()=>{P.inv=0;const h=P.hp;hurtP(40,from);return h-P.hp});
cmp('fever: one nub','fever',()=>{NUB.clear();const n=save.nubs;dropNubs(V(0,1,-20),1);run(150);return save.nubs-n});
go(null);const g=[dm(6,-6,'grunt'),dm(-6,-6,'rusher')];g.forEach(e=>e.K={...e.K,sp:5});const st=g.map(e=>e.p.clone());dropPU('freeze',V(1,1,0));run(240);console.log('freeze: moved in 4s',g.map((e,i)=>e.p.distanceTo(st[i]).toFixed(1)).join());run(240);console.log('freeze: moved after 8s',g.map((e,i)=>e.p.distanceTo(st[i]).toFixed(1)).join());
go(null);const b=[dm(6,-6),dm(-10,8),dm(0,-30)];dropPU('stink',V(1,1,0));run(60);console.log('stink: damage near, mid, far',b.map(e=>1e6-e.hp|0).join());
for(const k in PUPS)if(PUPS[k].t){go(k);let n=0;while(PU(k)&&n<2000){step(1/60);n++}console.log(k,'lasts',(n/60).toFixed(1))}
go(null);dropPU('star',V(30,1,0));run(13.5*60);const a=items.length;run(60);console.log('left alone: after 13.5s',a,'after 14.5s',items.length);
let c={};go(null);P.inv=1e9;let d=0;for(let i=0;i<600;i++){killE(spawn('grunt',20,-20));for(const q of items.splice(0)){scene.remove(q.m);if(q.pu){d++;c[q.pu]=(c[q.pu]||0)+1}}PUFF.clear();CHUNK.clear();NUB.clear()}console.log('600 smashed:',d,JSON.stringify(c));
go('double');P.inv=0;P.pu.star=0;hurtP(1e6,from);run(200);console.log('after dying, active:',Object.keys(P.pu).filter(PU).length,'mode',mode);
