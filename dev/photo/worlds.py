# every kind of world, close and from high up. pl.py <gamedir> <tag> [close|high|both]
import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
lib.G=sys.argv[1]; tag=sys.argv[2]
async def main():
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:900])); await g.ev("PH.clear();WS.__u([])"); await g.fr(2)
    ks=await g.ev("Sim.S.W.map((w,i)=>[w.kind,i,w.R])"); seen=set(); print(ks)
    for k,i,R in ks:
      if k in seen or k=='gas': continue
      seen.add(k)
      # a view with a shore if there is one
      await g.ev(f"(()=>{{const W=Sim.S.W[{i}],G=Sim.geo(W.f);let b=-1,q=-1;for(let t=0;t<W.type.length;t++){{let a=0,n=0,m=0;for(const [x] of Sim.ring({i},t,3)){{n++;if(!W.type[x])a++;if(W.type[x]>3)m++}}const v=1-Math.abs(a/n-.4)*2-m/n*2;if(v>q){{q=v;b=t}}}}window.CAM=null;PH.at({i},b);PH.cam(1.1,.42,26,1)}})()"); await g.shot(f'g_{tag}_{k}_near',frames=5)
      await g.ev("WS.pause(true);window.CAM=null;View.focus(PH.s.w,PH.s.t,PH.s.R*1.9);View.C.dist=View.C.want=PH.s.R*1.9;View.C.jump=0"); await g.shot(f'g_{tag}_{k}_far',frames=6)
    print(g.E); await g.b.close()
asyncio.run(main())
