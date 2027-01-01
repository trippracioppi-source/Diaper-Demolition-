// pictures of each close-up weapon mid swing, first person saber, and the six power-ups
const set=(k,l,v=0)=>{save.baby=MLK.indexOf(k)%5;save.ml={rattle:1,[k]:l};save.mq=k;begin(0,0,{gun:1});view=v;timers.length=0;zst='x';for(const q of props.slice())breakProp(q);P.inv=1e9;P.p.set(0,.1,0);run(40);CHUNK.clear();PUFF.clear();NUB.clear()};
for(const k of MLK){set(k,k==='mlhammer'?3:1);NUB.clear();bonk();run(k==='mlgloves'?6:11);baby.visible=true;cam.position.set(3.2,2.9,-4.2);cam.lookAt(0,1.2,-.6);snap(MEL[k].n)}
set('mlsaber',3,2);NUB.clear();bonk();run(11);snap('Glow Saber, first person, gold');set('mlhammer',1,2);NUB.clear();bonk();run(8);snap('Hammer, first person');
set('rattle',1);Object.keys(PUPS).forEach((k,i)=>dropPU(k,V(i*1.9-4.75,1,-7)));run(3);baby.visible=false;cam.position.set(0,2.6,0);cam.lookAt(0,.8,-7);snap('power-ups');show();
