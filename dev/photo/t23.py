import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:1,model:1,ground:1,fx:.6,deco:.8,sky:1,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True); pg=g.pg
    await pg.evaluate("document.querySelector('[data-v=how]').click()"); await g.fr(2); await pg.evaluate("[...document.querySelectorAll('#menu button')].find(b=>b.textContent.trim()==='Markers').click()"); await g.fr(2); await pg.wait_for_timeout(300); await pg.screenshot(path='/tmp/ph/raw/r0.png')
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("document.querySelector('[data-a=start2][data-v=same]').click()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(4); await g.shot('r1',ui=True)
    z=await g.ev("Sim.S.T[0].spots[1]"); await pg.click(f'#worlds [data-v="{z[0]}"]'); await g.fr(20,60); await g.shot('r2',ui=True)
    # a grown match seen from far out
    await g.ev("(()=>{Net.send({a:'land',w:Sim.S.T[0].home,tile:Sim.S.T[0].base});Sim.S.auto=1;for(let i=0;i<20*600&&!Sim.S.over;i++){Sim.step(.05);if(i%50==0)Sim.drain()}Sim.drain();Sim.S.auto=0;View.resync();WS.pause(true);WS.go(Sim.S.T[0].home);WS.__u([]);View.C.want=View.C.dist=200})()"); await g.fr(12,250); await g.shot('r3',ui=True); print(g.E)
    from PIL import Image
    im=Image.new('RGB',(3200,1800))
    for i in range(4): im.paste(Image.open(f'/tmp/ph/raw/r{i}.png').convert('RGB'),((i%2)*1600,i//2*900))
    im.resize((2240,1260)).save('/tmp/ph/r.jpg',quality=88)
asyncio.run(main())
