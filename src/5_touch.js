// ---- phone and tablet controls: left thumb runs, right thumb looks, plus buttons. TOUCH follows whatever was used last
const COARSE=matchMedia('(hover:none) and (pointer:coarse)').matches;let TOUCH=false;
const setTouch=on=>{if(TOUCH===on)return;TOUCH=on;document.body.classList.toggle('touch',on);if(on&&sun.shadow.mapSize.x>1024){sun.shadow.mapSize.set(1024,1024);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}if(cur==='shop')drawShop()};
// words for keys become words for buttons
const tt=s=>TOUCH?s.replace('Press F to swing','Tap the swing button').replace('Hold F and','Hold the swing button and').replace(/old Space/g,'old Jump').replace('Roll with Shift','Use the Roll button').replace('on right click','on the MAX button').replace('Press B','Tap Shop').replace('press Q','tap the clock'):s;
// ST is the stick, -1 to 1 each way. FING remembers what every finger is doing
const ST={id:null,x:0,y:0,cx:0,cy:0},FING=new Map(),STR=52;
function stickTo(x,y){let dx=x-ST.cx,dy=y-ST.cy;const d=hyp(dx,dy);if(d>STR){ST.cx+=dx*(1-STR/d);ST.cy+=dy*(1-STR/d);dx*=STR/d;dy*=STR/d}const m=Math.min(1,d/STR),k=m<.16?0:(m-.16)/.84/(m||1);ST.x=dx/STR*k;ST.y=-dy/STR*k;const s=$('stk');s.style.left=ST.cx+'px';s.style.top=ST.cy+'px';s.firstElementChild.style.transform=`translate(${dx}px,${dy}px)`}
function stickOff(){ST.id=null;ST.x=ST.y=0;const s=$('stk');s.style.left=s.style.top='';s.classList.remove('on');s.firstElementChild.style.transform=''}
function touchOff(){for(const f of FING.values())if(f.b)f.b.classList.remove('on');FING.clear();stickOff()}
const TB={fire:()=>K.fire=true,jump:()=>{K.Space=true;P.jb=.13},roll:()=>roll(),bonk:()=>{K.KeyF=true;bonk()},max:()=>special(),cry:()=>tantrum(),time:()=>timeOut()},TU={fire:()=>K.fire=false,jump:()=>K.Space=false,bonk:()=>K.KeyF=false};
const TTOP={pause:()=>pause(),shop:()=>openShop(),view:()=>nextView()};
addEventListener('touchstart',e=>{setTouch(true);if(mode!=='play')return;if(e.cancelable)e.preventDefault();snd();for(const t of e.changedTouches){if(mode!=='play')return;const b=t.target.closest&&t.target.closest('[data-t],.slot'),k=b&&b.dataset.t;
  if(k&&TTOP[k]){if(k!=='view'||!P.dead)TTOP[k]();continue}
  if(b&&!k){const w=b.id.slice(2);if(!P.dead&&WEP[w]){if(save.own[w])pickW(w);else note(tt(`Buy ${WEP[w].n} in the shop. Press B`))}continue}
  if(!k&&ST.id===null&&t.clientX<innerWidth*.45){ST.id=t.identifier;ST.cx=t.clientX;ST.cy=t.clientY;$('stk').classList.add('on');stickTo(t.clientX,t.clientY);continue}
  FING.set(t.identifier,{x:t.clientX,y:t.clientY,k,b});if(k){b.classList.add('on');if(!P.dead)TB[k]()}}},{passive:false});
addEventListener('touchmove',e=>{if(mode!=='play')return;if(e.cancelable)e.preventDefault();for(const t of e.changedTouches){if(t.identifier===ST.id){stickTo(t.clientX,t.clientY);continue}const f=FING.get(t.identifier);if(!f)continue;const s=.0062*clamp(700/innerWidth,.6,1.15);P.yaw-=clamp(t.clientX-f.x,-120,120)*s;P.pitch=clamp(P.pitch-clamp(t.clientY-f.y,-120,120)*s*.8,-1.25,1.2);f.x=t.clientX;f.y=t.clientY}},{passive:false});
const touchEnd=e=>{snd();for(const t of e.changedTouches){if(t.identifier===ST.id)stickOff();const f=FING.get(t.identifier);if(!f)continue;FING.delete(t.identifier);if(f.b)f.b.classList.remove('on');if(f.k&&TU[f.k]&&![...FING.values()].some(q=>q.k===f.k))TU[f.k]()}};addEventListener('touchend',touchEnd);addEventListener('touchcancel',touchEnd);
addEventListener('gesturestart',e=>e.preventDefault());document.addEventListener('visibilitychange',()=>{if(document.hidden&&TOUCH)pause()});
const PORT=matchMedia('(orientation:portrait) and (max-width:700px)');PORT.addEventListener&&PORT.addEventListener('change',()=>{if(PORT.matches&&TOUCH)pause()});
// thumbs are clumsy, so while attacking the aim leans gently toward an enemy that is nearly in the sights
function aimHelp(dt){if(!TOUCH||P.dead||!(K.fire||K.KeyF))return;const o=cam.position;let b=null,bs=.3;for(const e of enemies){if(e.shielded)continue;const c=cen(e),dx=c.x-o.x,dy=c.y-o.y,dz=c.z-o.z,h=hyp(dx,dz);if(h>55)continue;const a=wrapA(Math.atan2(-dx,-dz)+(view===1?PI:0)-P.yaw),q=Math.atan2(dy,h)-P.pitch,s=hyp(a,q);if(s<bs&&sees(o,c)){bs=s;b=[a,q]}}if(b){const r=1.1*dt,k=1-Math.exp(-7*dt);P.yaw+=clamp(b[0]*k,-r,r);P.pitch+=clamp(b[1]*k,-r,r)}}
function goFull(){if(!TOUCH||!document.fullscreenEnabled||document.fullscreenElement)return;try{document.documentElement.requestFullscreen().then(()=>screen.orientation.lock('landscape')).catch(()=>{})}catch(e){}}
const setIf=(e,k,v)=>{if(e['_'+k]!==v){e['_'+k]=v;k==='src'?e.src=v:k==='txt'?e.textContent=v:e.classList.toggle(k,v)}};
function touchHud(){const q=k=>$('t_'+k),mx=P.w&&isMax(P.w),cd=mx?Math.max(0,P.sp[P.w]||0):0;if(P.w)setIf(q('fire').firstElementChild,'src',ICON[P.w+(mx?'_gold':'')]);setIf(q('bonk').firstElementChild,'src',ICON[save.mq]);setIf(q('max'),'off',!mx||cd>0);setIf(q('max'),'txt',cd>0?''+Math.ceil(cd):'MAX');setIf(q('cry'),'off',P.rage<100);setIf(q('cry'),'rdy',P.rage>=100);q('time').hidden=!hasTO();setIf(q('time'),'off',P.toCd>0);setIf(q('time').lastElementChild,'txt',P.to>0?'':P.toCd>0?''+Math.ceil(P.toCd):'')}
