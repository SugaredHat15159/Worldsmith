import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
src=sys.argv[1]; lib.G=src; tag=sys.argv[2]
async def main():
  async with async_playwright() as p:
    for q,gs in ([('high',None)]+([('low',"{res:.75,shadow:0,model:0,ground:0,fx:.4,deco:.35,sky:0,bloom:0,anim:0}"),('medium',"{res:.85,shadow:1,model:1,ground:1,fx:.7,deco:.7,sky:1,bloom:0,anim:1}")] if tag=='new' else [])):
      g=await Game(g=gs).open(p,fog=True); await g.ev("(()=>{Sim.S.auto=1;for(let i=0;i<20*60*8;i++){Sim.step(.05);Sim.drain();if(Sim.S.over)break}Sim.S.auto=0;View.resync();View.C.jump=0})()")
      await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.go(h,S.T[0].base);View.C.dist=View.C.want=52;View.C.jump=0})()"); await g.shot(f'w_{tag}_{q}_base',True,7)
      print(q,await g.ev("JSON.stringify(View.info)"),await g.ev("(()=>{const t=performance.now();for(let i=0;i<4;i++)FR(1);return Math.round((performance.now()-t)/4)})()"))
      if q=='high':
        await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.go(h,S.T[0].base);View.C.dist=View.C.want=110;View.C.jump=0})()"); await g.shot(f'w_{tag}_{q}_planet',True,7)
      print(g.E); await g.b.close()
    if tag=='new':
      g=await Game().open(p,play=False); await g.fr(6); await g.ev("[...document.querySelectorAll('#menu button')].find(b=>/workshop/i.test(b.textContent)).click()"); await g.pg.wait_for_timeout(1500); await g.ev("window.requestAnimationFrame=()=>1"); await g.shot('w_workshop',True,3); print(g.E); await g.b.close()
asyncio.run(main())
