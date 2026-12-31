// pictures: Bubu front, every backpack from behind, the diaper launcher firing
const set=(b,p,w,l)=>{save.baby=b;save.pack=p;save.eq=['regen','speed','luck'];save.ab={regen:1,speed:1,luck:1};begin(0,0,{[w]:l});timers.length=0;zst='x';for(const q of props.slice())breakProp(q);CHUNK.clear();PUFF.clear();P.p.set(0,.1,0);run(40);PUFF.clear()};
const look=(t,f,x=1.1,d=4)=>{P.face=f;rigP(1/60);baby.visible=true;cam.position.set(x,2.2,d);cam.lookAt(0,1.3,0);snap(t)};
set(0,null,'missiles',1);look('Bubu',0);set(1,null,'gun',1);look('Crashout',0);Object.keys(PACKS).forEach((k,i)=>{set(i%5,k,'missiles',i===2?5:1);look(PACKS[k].n,PI)});
set(4,'jetpack','missiles',5);for(let i=0;i<3;i++){const e=spawn('grunt',i*4-4,-16);e.K={...e.K,sp:0}}P.inv=1e9;P.pitch=-.02;run(10);run(22,['fire']);snap('Diaper Launcher '+proj.length);show();
