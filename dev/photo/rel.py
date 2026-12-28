import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,6);PH.b('factory',-15,6);PH.b('vehadv',-4,9);PH.b('botadv',7,9);PH.b('foundry',19,6);PH.b('mine',-19,-4);PH.b('power',-12,-3);PH.b('turret',15,-5);for(let i=0;i<90;i++)PH.u('bot',-9+i%18*1.3,-6-(i/18|0)*1.3+(i%2)*.4,-1.57);for(let i=0;i<14;i++)PH.u('tank',-10+i*2.1,-14,-1.57);PH.u('x00',2,1,-1.57);View.resync();PH.cam(-1.57,.5,62)})()"""); await g.shot('r1'); print(g.E); await g.b.close()
    g=Game(1600,900)
    await g.open(p,seed=18,play=False)
    for q in ["[data-v=setup]","[data-a=sysm][data-v=fathom]","[data-a=start2][data-v=same]","[data-a=start]"]: await g.pg.evaluate(f"document.querySelector('{q}').click()")
    await g.pg.wait_for_timeout(500); await g.fr(3)
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(3)
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home,c=Sim.cmdr(0);PH.at(h,c.tile);PH.b('dockadv',-15,7);PH.b('dock',-3,11);PH.b('airfac',10,9);PH.b('radar',18,2);PH.b('power',-8,-2);PH.b('power',9,-2);PH.b('turret',-18,-4);PH.b('torp',15,-7);for(let i=0;i<8;i++)PH.u('skiff',-12+i*3,-9-(i%2)*2);for(let i=0;i<3;i++)PH.u('destro',-10+i*8,-15);PH.u('dread',0,-20);PH.u('sub',9,-19);PH.u('sub',-9,-19);View.resync();PH.cam(-1.3,.5,48)})()"""); await g.shot('r2'); print(g.E); await g.b.close()
    for n in ['r1','r2']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=86)
asyncio.run(main())
