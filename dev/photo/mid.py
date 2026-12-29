import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("Sim.S.auto=1;Sim.S.T[0].human=true")
    for _ in range(48): await g.ev("for(let i=0;i<250;i++){Sim.step(.05);Sim.drain()}")
    await g.ev("(()=>{const S=Sim.S,u=Sim.cmdr(0);PH.at(u.w,u.tile);View.resync();PH.cam(-1.3,.95,70)})()"); await g.fr(20,60); await g.shot('mid1',ui=True,frames=2)
    # biggest fight
    print(await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;let b=null,m=-1;for(const u of S.U){if(u.w!==h||u.o)continue;let n=0,e=0;for(const v of S.U)if(v.w===h&&Sim.dist(h,u.p,v.p)<18)v.o?e++:n++;const q=Math.min(n,e*3)+e;if(q>m){m=q;b=u}}PH.at(h,b.tile);PH.cam(-1.3,.8,60);return [m,S.t,S.U.length]})()")); 
    for _ in range(12): await g.ev("for(let i=0;i<2;i++)Sim.step(.05)"); await g.fr(1,100)
    await g.shot('mid2',ui=True,frames=1); print(g.E[:3])
asyncio.run(main())
