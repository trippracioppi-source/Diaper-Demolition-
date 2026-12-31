// one picture of each world with its enemies in front, and how much there is to draw
for(let w=0;w<7;w++){save.baby=0;begin(w*3,0);timers.length=0;zst='x';P.inv=1e9;let n=0;for(const k in SETS[w]){const e=spawn(k,(n-2)*3.4,20-(k==='heavy'?3:0));e.K={...e.K,sp:0};e.cd=99;n++}run(45);P.p.set(0,.1,33);P.yaw=0;P.pitch=-.03;run(30);snap(TH.name+' calls '+renderer.info.render.calls+' tris '+(renderer.info.render.triangles/1000|0)+'k')}
begin(6*3+2,3);timers.length=0;run(60);P.p.y=9;camera(1/60);snap('last arena');show();
