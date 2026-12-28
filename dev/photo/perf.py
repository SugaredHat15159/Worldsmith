import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:.5,shadow:0,model:0,ground:0,fx:.2,deco:0,sky:0,bloom:0,anim:0}").open(p,seed=18,play=True,fog=True)
    await g.ev("WS.pause(true)"); await g.ev("(()=>{View.C.want=View.C.dist=170})()"); await g.fr(20)
    for r in range(3):
      for lab in ('nodes on','nodes off'): print('T',lab,await g.ev("(()=>{let t=performance.now();for(let i=0;i<60;i++)FR(1,1);return (performance.now()-t)/60})()")); await g.pg.keyboard.press('n')
asyncio.run(main())
