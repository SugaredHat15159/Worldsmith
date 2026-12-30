import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:2,model:2,ground:2,fx:.6,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/q{n}.png',timeout=180000)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);PH.b('vehadv',10,14);window.L=[];for(const [k,n] of [['fabcar',1],['fabcar2',1],['tank',4],['heavy',2]])for(let i=0;i<n;i++)L.push(PH.u(k,L.length*3.4-12,2).id);for(let i=0;i<10;i++)Sim.step(.05);Sim.drain();View.focus(h,PH.s.t,62);WS.__u([Sim.cmdr(0).id])})()"); await g.fr(10,150); await sc(0)
    await g.ev("WS.__u([L[1]])"); await g.fr(3,250); await sc(1); await g.ev("WS.__b(Sim.S.B.find(b=>b.k==='vehadv').id)"); await g.fr(3,250); await sc(2); await g.ev("WS.__u([])"); await g.fr(3,250); await sc(3)
asyncio.run(main())
