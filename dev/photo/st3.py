import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:900])); await g.ev("PH.clear();WS.__u([]);WS.pause(true)")
    ti=await g.ev("(()=>{for(const T of Sim.S.T)for(let i=0;i<3;i++)if(T.titans[i].gun==='beam')return [T.i??Sim.S.T.indexOf(T),i,T.titans[i].name]})()"); print(ti)
    if ti:
      await g.ev("(()=>{PH.clear();PH.site(4,0,5);PH.open(12);window.T0=PH.u('x%d%d',-9,0,0,%d);PH.u('tank',9,2,3,0);PH.cam(1.5,.28,34,4)})()"%(ti[0],ti[1],ti[0])); await g.fr(4); await g.ev("View.event({k:'fire',id:T0.id,u:T0.k,o:T0.o,w:T0.w,a:[...T0.p],b:PH.p(9,2),t:.2})"); await g.fr(10,45); await g.shot('t_beam',frames=0)
    await g.ev("(()=>{PH.clear();PH.site(4,0,5);PH.open(12);window.L=[['heavy',0,0],['tank',4,3],['tank',-4,4],['bot',2,-5],['nuketank',-5,-4]].map(q=>PH.u(...q,1,1));PH.cam(.8,.4,26,1)})()"); await g.fr(4); await g.ev("L.forEach(u=>{u.gone=true;Sim.S.U=Sim.S.U.filter(q=>q!==u);View.event({k:'die',w:u.w,p:u.p,u:u.k,o:u.o})});[[-8,0],[8,-3]].forEach(q=>View.event({k:'boom',w:PH.s.w,p:PH.p(...q),r:3.6}))"); await g.fr(6,45); await g.shot('t_boom',frames=0); await g.fr(50,60); await g.shot('t_wrecks',frames=0)
    await g.ev("(()=>{PH.clear();PH.site(4,0,5);PH.open(9);const b=PH.b('dome',0,0);b.en=2200;const r=PH.b('radar',7,3);WS.__b(r.id);window.CAM=null;View.focus(4,PH.s.t,90);View.C.dist=View.C.want=90;View.C.jump=0;Sim.S.T.forEach(t=>t.sup=1)})()"); await g.fr(20,60); await g.ev("View.event({k:'shieldhit',w:4,p:PH.p(9,6),o:0,big:1})"); await g.fr(4,60); await g.shot('t_shield',frames=0)
    await g.ev("Sim.S.B.find(b=>b.k==='dome').en=7000"); await g.fr(30,60); await g.shot('t_radar',frames=0)
    await g.ev("(()=>{PH.clear();const S=Sim.S,m=S.W.findIndex(w=>w.moon&&w.parent===undefined?1:w.moon);S.W[m].smash={from:Sim.pos(m),to:0,t:36,dur:45,by:1};PH.site(0,0,4);window.CAM=null;View.focus(0,PH.s.t,120);View.C.dist=View.C.want=120;View.C.jump=0})()"); await g.fr(40,60); await g.shot('t_moon',frames=0)
    await g.ev("(()=>{const S=Sim.S;S.W.forEach(w=>delete w.smash);const P=w=>{const n=Sim.norm([View.cam.position.x-View.at(w).x,View.cam.position.y-View.at(w).y,View.cam.position.z-View.at(w).z]);return Sim.tileAt(w,n)};View.C.sys=true;View.C.sd=700;window.P=P})()"); await g.fr(20,60)
    await g.ev("(()=>{const G=w=>Sim.geo(Sim.S.W[w].f).P[P(w)];View.event({k:'lance',w:1,tile:P(1),t:6,o:0,from:0,ft:5});View.event({k:'nuke',w:0,tile:P(0)});View.event({k:'well',w:2,p:G(2),r:24,o:0});View.event({k:'freeze',w:3,p:G(3),r:19});for(let i=0;i<4;i++)View.event({k:'impact',w:4,p:Sim.geo(Sim.S.W[4].f).P[P(4)+i*3],r:5})})()"); await g.fr(9,90); await g.shot('t_sys',frames=0)
    print(g.E); await g.b.close()
asyncio.run(main())
