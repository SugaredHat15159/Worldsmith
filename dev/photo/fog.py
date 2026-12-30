import asyncio,sys
sys.path.insert(0,'/tmp/ph')
import lib; lib.G='/home/claude/worldsmith/game/'
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1440,860,"{res:1,shadow:2,model:1,ground:2,fx:.6,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=int(sys.argv[2]) if len(sys.argv)>2 else 18,play=True,fog=True)
    pg=g.pg
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;PH.at(h,S.T[0].base);PH.b('radar',6,6);PH.b('power',-6,6);PH.b('power',-10,6);PH.b('power',-6,10);for(let i=0;i<4;i++)PH.u('tank',30+i*4,-8,0,1);for(let i=0;i<3;i++)PH.u('tank',12,-6+i*4,0,1);for(let i=0;i<30;i++)Sim.step(.05);Sim.drain();View.C.dist=View.C.want=120})()"); await g.fr(14,200)
    t=sys.argv[1]
    await pg.screenshot(path=f'/tmp/ph/raw/fog{t}0.png',timeout=180000)
    await g.ev("View.C.dist=View.C.want=330"); await g.fr(5,200); await pg.screenshot(path=f'/tmp/ph/raw/fog{t}1.png',timeout=180000); print(g.E)
asyncio.run(main())
