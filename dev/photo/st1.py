import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); k=g.pg.keyboard; m=g.pg.mouse
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);for(const T of S.T){T.res.metal=900;T.res.energy=2000}PH.b('mstore',-9,3);PH.b('estore',-3,3);PH.b('deepr',3.5,3);PH.b('gun1',-9,-3);PH.b('gun1',-6,-3);PH.b('turret',-2,-3);PH.b('lmine',2,-3);PH.b('lmine',4,-4);PH.b('lmine',6,-3);PH.b('smine2',8.5,-3);PH.b('power',9,3);PH.u('tank',0,-7,0);PH.u('mender',4,-8);PH.u('bot',7,-7);View.resync();PH.cam(-1.57,.62,26)})()")
    await g.fr(8,120); await g.shot('st1a',ui=False,frames=2)
    await g.ev("PH.cam(-1.57,1.2,75)"); await g.ev("WS.__u([Sim.S.U.find(u=>u.k==='mender'&&u.o===0).id])"); await g.fr(4,200)
    tabs=await g.ev("[...document.querySelectorAll('#cards [data-a]')].map(e=>e.dataset.v).join()"); print(tabs[:300]); ck('stores in the economy group','mstore' in tabs and 'estore' in tabs); await g.shot('st1b',ui=True,frames=1)
    await k.press('x'); await g.fr(2,150); tabs=await g.ev("[...document.querySelectorAll('#cards [data-a]')].map(e=>e.dataset.v).join()"); ck('defence group',all(q in tabs for q in ['gun1','lmine','smine2','deepr']),tabs[:200])
    await g.pg.evaluate("document.querySelector('#cards [data-v=lmine]').click()"); await g.fr(2,120); n=await g.ev("Sim.S.B.length")
    await m.move(560,560); await m.down()
    for i in range(1,7): await m.move(560+i*60,560); await g.fr(1,40)
    await g.shot('st1c',ui=True,frames=1); await m.up(); await g.fr(2,150); d=await g.ev("Sim.S.B.length"); ck('a dragged line lays a row of mines',d-n>=4,d-n)
    ck('manual',await g.ev("!!View.GLYPHS.store&&!!View.GLYPHS.trap")); print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in ['st1a','st1b','st1c']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=85)
asyncio.run(main())
