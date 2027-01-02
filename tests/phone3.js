// phone pictures. Run with SIZE=844,477. phone1 fight, phone2 pause, phone3 pick, phone4 map, phone5 shop, phone6 win, phone7 boss
setTouch(true);save.won=true;save.baby=5;save.ab={regen:1,speed:1};save.eq=['regen','speed'];save.nubs=12345;const shot=()=>{draw();hud(true);marks();const u=$('c').toDataURL();document.body.style.background='url('+u+') 0 0/100% 100%';$('c').style.display='none';console.log(innerWidth+'x'+innerHeight,'sideways scroll',document.documentElement.scrollWidth>innerWidth)};
const fight=(l,z)=>{begin(l,z,{gun:5,laser:2,dagger:3});save.pack='jetpack';P.inv=9e9;P.rage=100;P.pu={double:5};run(300,['KeyW']);combo.n=9};
save.won=false;save.baby=0;showMap();showPick();selB=5;drawPick();for(let i=0;i<99;i++)stageStep(1/60);shot();
