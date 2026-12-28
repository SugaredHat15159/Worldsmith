import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
AW="for(const u of S.U)if(u.k==='cmdr'){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}"
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    async def snap(n,ph): await g.shot(n); Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{ph}.jpg',quality=88)
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,6);"""+AW+"""PH.u('x00',-15,3,-1.3).fs=2;PH.u('x03',2,5,-1.57).fs=2;PH.u('x01',20,3,-1.8).fs=2;PH.u('x02',2,22,-1.57).fs=2;PH.b('factory',-28,14);PH.b('vehadv',30,14);for(let i=0;i<72;i++)PH.u('bot',-16+i%24*1.4,-8-(i/24|0)*1.4,-1.57);for(let i=0;i<14;i++)PH.u('tank',-17+i*2.6,-13.5,-1.57);for(let i=0;i<18;i++)PH.u('heavy',-20+i%9*5,-25-(i/9|0)*4,1.57,1);View.resync();PH.cam(-1.57,.34,74,8)})()""")
    for i in range(14): await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
    await snap('g1','titans'); print(g.E); await g.b.close()
    g=Game(1600,900); await g.open(p,seed=18,play=False)
    for q in ["[data-v=setup]","[data-a=sysm][data-v=fathom]","[data-a=start2][data-v=same]","[data-a=start]"]: await g.pg.evaluate(f"document.querySelector('{q}').click()")
    await g.pg.wait_for_timeout(500); await g.fr(3)
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(3)
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home,c=Sim.cmdr(0);PH.at(h,c.tile);"""+AW+"""window.tb=PH.u('x04',0,2,-1.1);PH.b('foundry',-20,10);PH.b('dockadv',-6,20);for(let i=0;i<9;i++)PH.u('skiff',-12+i*3,-13-(i%2)*2,-1.2);PH.u('destro',14,-7,-1.2);PH.u('destro',-14,-5,-1.2);PH.u('dread',13,8,-1.1);Sim.exec(0,{a:'order',ids:[tb.id],w:h,tile:Sim.tileAt(h,PH.p(9,-20),tb.tile)});PH.fl('helios',16,24,-1.2);View.resync();PH.cam(-1.57,.36,62,6)})()""")
    for i in range(16): await g.ev("Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,60)
    await snap('g2','tidebreaker'); print(g.E); await g.b.close()
asyncio.run(main())
