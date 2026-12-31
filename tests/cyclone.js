begin(0,0,{dagger:5});timers.length=0;zst='x';P.p.set(0,.1,0);const e=spawn('heavy',0,-3);e.K={...e.K,sp:0};e.hp=1e5;run(20);special();for(let i=0;i<200;i++){P.inv=9;step(1/60)}console.log('cyclone damage',1e5-e.hp|0);
// buying: only what you can pay for, and level 5 is the top
save.own={};save.nubs=100;buy('fart');buy('laser');console.log('bought',JSON.stringify(save.own),save.nubs);save.nubs=99999;for(let i=0;i<9;i++)buy('fart');console.log('capped',save.own.fart,99999-save.nubs);
