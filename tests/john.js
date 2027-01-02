// John is locked until the last boss falls, then his Time Out slows everyone but him
const r=[];showMap();showPick();selB=5;drawPick();r.push('locked '+$('choose').disabled);$('choose').onclick=null;BABIES;document.querySelector('#choose').click();r.push('still baby '+save.baby);
begin(20,3,{gun:5});winLevel();r.push($('rt').textContent,'won '+save.won,$('rnext').textContent,'hidden '+$('rnext').hidden,'msg '+$('rp').textContent.includes('unlocked John'));$('rnext').click();r.push(cur,$('pn').textContent,'locked '+$('choose').disabled);$('choose').click();r.push('baby '+save.baby);winCheck=(()=>{begin(20,3,{gun:5});winLevel();return $('rnext').hidden+' '+$('rp').textContent.includes('unlocked')})();r.push('second win: next hidden, msg '+winCheck);console.log(r.join(' > '));var winCheck;
const key=c=>{dispatchEvent(new KeyboardEvent('keydown',{code:c}));dispatchEvent(new KeyboardEvent('keyup',{code:c}))};
const walk=q=>{begin(0,0,{gun:1});timers.length=0;zst='x';for(const p of props.slice())breakProp(p);P.p.set(0,.1,30);P.inv=9e9;const e=spawn('rusher',0,0);e.hp=1e9;run(60);const z=e.p.z,pz=P.p.x;if(q)key('KeyQ');run(60,['KeyD']);return 'enemy '+(e.p.z-z).toFixed(1)+' John '+(P.p.x-pz).toFixed(1)+' on '+(P.to>0)};
console.log('1s normal:',walk(0),'| Time Out:',walk(1));
const shots=q=>{begin(0,0,{gun:1});timers.length=0;zst='x';P.inv=9e9;run(10);SHOT.clear();shootAt(V(0,30,0),V(1,0,0),10,1);if(q)key('KeyQ');run(60);return SHOT.a[0]?SHOT.a[0].p.x.toFixed(1):'gone'};console.log('shot moved: normal',shots(0),'slow',shots(1));
begin(0,0,{gun:1});P.inv=9e9;key('KeyQ');let n=0;while(P.to>0&&n<2000){run(1);n++}const a=P.toCd;key('KeyQ');const no=P.to>0;let m=0;while(P.toCd>0&&m<3000){P.inv=9e9;run(1);m++}key('KeyQ');console.log('lasts',(n/60).toFixed(1),'s; again at once',no,'; back after',(m/60).toFixed(1),'s',P.to>0);
save.baby=0;begin(0,0,{gun:1});key('KeyQ');console.log('Bubu can:',P.to>0);
// every mega boss fight runs through two Time Outs without trouble
save.baby=5;MEGA.forEach((b,w)=>{const lv=w*3+2;begin(lv,LEVELS[lv]&&L?3:3,{gun:5});P.inv=9e9;let t=0;for(let i=0;i<1500;i++){P.inv=9e9;if(i%500===300){P.toCd=0;timeOut()}step(1/60);if(P.to>0)t++}console.log(b,'bosses',bosses.length,'slow frames',t,'finite',bosses.every(x=>isFinite(x.p.x+x.p.z)))});
save.won=false;showMap();showPick();selB=5;drawPick();running=true;
