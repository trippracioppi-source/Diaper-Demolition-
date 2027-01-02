// fingers: stick, look, every button, two at once, switching weapon, pause, and nothing left stuck
const fire_=(type,l,el)=>{const ts=l.map(([id,x,y])=>new Touch({identifier:id,target:el||$('c'),clientX:x,clientY:y}));const e=new TouchEvent(type,{changedTouches:ts,bubbles:true,cancelable:true});(el||$('c')).dispatchEvent(e);return e.defaultPrevented};
const dn=(id,x,y,el)=>fire_('touchstart',[[id,x,y]],el),mv=(id,x,y,el)=>fire_('touchmove',[[id,x,y]],el),up=(id,el)=>fire_('touchend',[[id,0,0]],el),go=n=>{for(let i=0;i<n&&mode==='play';i++){P.inv=9e9;step(1/60)}};
save.won=true;save.baby=5;begin(0,0,{gun:5,laser:2});timers.length=0;zst='x';for(const p of props.slice())breakProp(p);P.p.set(0,.1,20);go(5);const r=[];
r.push('prevented '+dn(1,120,300),'touch '+TOUCH,'keys hidden '+(getComputedStyle($('w_f')).display==='none'));mv(1,120,240);go(60);r.push('full stick '+P.mv.toFixed(1));mv(1,120,300);mv(1,120,218);mv(1,120,244);go(60);r.push('half '+P.mv.toFixed(1));up(1);go(40);r.push('let go '+P.mv.toFixed(1));
const y=P.yaw;dn(2,900,200);mv(2,950,210);r.push('look '+(P.yaw-y).toFixed(2));up(2);
dn(3,700,300,$('t_fire'));dn(4,100,300);mv(4,160,300);const x=P.p.x,s0=proj.length,y2=P.yaw;go(30);r.push('fire+run: shots '+(proj.length>s0),'moved '+(hyp(P.p.x-x)>1));mv(3,720,300,$('t_fire'));r.push('aim while firing '+(P.yaw!==y2));up(3,$('t_fire'));r.push('fire off '+!K.fire);up(4);
dn(5,800,350,$('t_jump'));go(12);r.push('jump '+(P.p.y>1));up(5,$('t_jump'));dn(5,800,350,$('t_jump'));go(2);r.push('double '+(P.jumps===2));up(5,$('t_jump'));go(120);
const tap=k=>{dn(9,700,300,$('t_'+k));go(1);up(9,$('t_'+k))};tap('roll');r.push('roll '+(P.roll>0));go(30);tap('bonk');r.push('bonk '+(P.bonk>0));tap('max');r.push('max '+(P.sp.gun>0));P.rage=100;tap('cry');r.push('tantrum '+(P.rage===0));tap('time');r.push('time out '+(P.to>0));const v=view;tap('view');r.push('view '+v+'>'+view);view=0;
dn(6,400,350,$('w_laser'));up(6);r.push('weapon '+P.w);dn(6,400,350,$('w_dagger'));up(6);r.push('not owned: '+$('note').textContent,P.w);
dn(7,700,300,$('t_fire'));dn(8,100,300);mv(8,100,250);tap('pause');r.push(mode,cur,'stuck '+(K.fire||ST.x||ST.y||FING.size?'YES':'no'));up(7);up(8);r.push('menu touch left alone '+!dn(1,300,300,$('resume')));$('resume').click();r.push(mode,'lock '+!!document.pointerLockElement);tap('shop');r.push(cur,$('shopt').textContent.slice(-20));$('shopb').click();
// aim help: leans to a near target, not to a far-off one
const aimT=a=>{for(const e of enemies.slice())dropE(e);P.p.set(0,.1,20);P.yaw=a;P.pitch=-.05;const e=spawn('grunt',0,0);e.hp=1e9;e.K={...e.K,sp:0};P.w='laser';go(3);K.fire=true;const y=P.yaw;go(50);K.fire=false;return y.toFixed(2)+'>'+P.yaw.toFixed(2)};r.push('aim near '+aimT(.15),'aim away '+aimT(1.2));
console.log(r.join(' | '));
