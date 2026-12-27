import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p,fog=True); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:300]))
    await g.ev("Sim.S.auto=1")
    for i in range(16):
      await g.ev("(()=>{for(let i=0;i<1100&&!Sim.S.over;i++){Sim.step(.05);const e=Sim.drain();if(i>1000)for(const x of e||[])View.event(x)}View.resync();const S=Sim.S,c=S.B[%d%%S.B.length]||S.U[0];View.C.sys=%s;View.focus(c.w,c.tile,40+%d*8);View.C.jump=0})()"%(i*7,'true' if i%5==4 else 'false',i%9))
      await g.fr(12,50)
      if i%6==5: await g.ev("View.set?0:0")
      print(i,await g.ev("JSON.stringify([Sim.S.t|0,Sim.S.U.length,Sim.S.B.length,Sim.S.over?1:0,View.info,Math.round(performance.memory.usedJSHeapSize/1e6)])"),g.E[-2:],flush=True)
    await g.b.close()
asyncio.run(main())
