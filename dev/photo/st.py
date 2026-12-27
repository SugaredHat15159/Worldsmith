import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:900])); await g.ev("PH.clear();WS.__u([]);WS.pause(true)")
    only=sys.argv[1:]
    async def seq(name,setup,ev,times,step=60):
      if only and name not in only: return
      await g.ev("(()=>{%s})()"%setup); await g.fr(4); await g.ev("(()=>{const s=PH.s;%s})()"%ev); t=0
      for T in times:
        n=int((T-t)*1000/step); await g.fr(n,step); t=T; await g.shot(f's_{name}_{T}',frames=0)
    base="PH.clear();PH.site(%d,0,5);PH.open(5);[['tank',-6,2],['heavy',5,5],['tank',3,-6]].forEach(q=>PH.u(q[0],q[1],q[2],1,1));PH.b('factory',9,-3,1);PH.b('turret',-9,-5,1);PH.cam(.7,.42,%d,2)"
    await seq('lance',base%(4,40),"View.event({k:'lance',w:s.w,tile:s.t,t:6,o:0,from:0,ft:5})",[2,5.4])
    await seq('burn',base%(4,40),"View.event({k:'burn',w:s.w,p:[...s.n],r:17})",[.3,1.2,6,30])
    await seq('nuke',base%(4,52),"View.event({k:'nuke',w:s.w,tile:s.t})",[.3,2,7,14])
    await seq('well',base%(5,40),"View.event({k:'lance',w:s.w,tile:s.t,t:6,o:0,from:0,ft:5,c:'#b48aff'});setTimeout(()=>0)",[4])
    await seq('hole',base%(5,40),"View.event({k:'well',w:s.w,p:[...s.n],r:24,o:0})",[2.5])
    await seq('stasis',base%(5,40),"View.event({k:'lance',w:s.w,tile:s.t,t:6,o:0,from:0,ft:5,c:'#9fe8ff'})",[5])
    await seq('freeze',base%(5,40),"Sim.S.U.forEach(u=>u.st=1e9);Sim.S.B.forEach(u=>u.st=1e9);View.event({k:'freeze',w:s.w,p:[...s.n],r:19})",[1.5])
    await seq('meteor',base%(4,40),"for(let i=0;i<7;i++){const p=PH.p(Math.cos(i*2.4)*i*1.6,Math.sin(i*2.4)*i*1.6);View.event({k:'impact',w:s.w,p,r:5.5})}",[.3,3])
    await seq('doom',base%(4,60),"PH.b('ragna',-3,6,0).fuse=Sim.S.t+9;View.C.jump=0",[3])
    await seq('dark',"PH.clear();PH.site(4,0,5);PH.open(12);'factory power port radar botfac lance'.split(' ').forEach((k,i)=>PH.b(k,(i%2)*8-4,(i>>1)*8-8));PH.cam(.6,.45,30,1)","Sim.S.T[0].sup=.3;const r=Sim.S.B.find(b=>b.k==='radar');WS.__b(r.id)",[3])
    print(g.E); await g.b.close()
asyncio.run(main())
