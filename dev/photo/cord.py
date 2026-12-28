import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=False); q=g.pg
    await q.evaluate("(()=>{const l=[];window.requestAnimationFrame=f=>{l.push(f);return 1};const f0=window.__f;window.RAF=()=>{const a=l.splice(0);window.__t+=60;for(const f of a)f(window.__t)};f0&&l.push(f0)})()")
    async def raf(n=3):
      for i in range(n): await q.evaluate("RAF()"); await q.wait_for_timeout(40)
    await q.click('[data-v=look]'); await raf(); await q.click('[data-a=cpage][data-v=orders]'); await raf()
    await q.click('[data-v="fire:back"]'); await q.click('[data-v="patrol:all"]'); await raf(); await q.screenshot(path='/tmp/ph/raw/o0.png')
    await q.click('[data-a=go][data-v=setup]'); await raf(); await q.click('[data-a=succ][data-v=sub]'); await q.click('[data-a=stores][data-v=lean]'); await q.click('#flee'); await raf(1); await q.screenshot(path='/tmp/ph/raw/o1.png')
    await q.click('[data-a=start]'); await raf(4)
    print(await q.evaluate("JSON.stringify([Sim.S.succ,Sim.S.flee,Sim.S.stores,Sim.S.T.map(t=>[t.res.metal,t.res.energy,t.brief])])"))
    await q.evaluate("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();const u=Sim.cmdr(0),t=Sim.S.W[u.w].main.find(t=>{const d=Sim.dist(u.w,Sim.geo(Sim.S.W[u.w].f).P[t],u.p);return d>14&&d<20});Net.send({a:'patrol',ids:[u.id],w:u.w,pts:[u.tile,t],loop:0});WS.__u([u.id])})()"); await raf(6)
    T="document.querySelector('[data-a=patcmd]')?.textContent"
    a=await q.evaluate(T); print('fs',await q.evaluate("Sim.cmdr(0).fs"),a); await q.click('[data-a=patcmd]'); await raf(6); print('after click',await q.evaluate(T),await q.evaluate("Sim.cmdr(0).pat.only")); await q.screenshot(path='/tmp/ph/raw/o2.png'); print(g.E); await g.b.close()
  im=Image.new('RGB',(1600,1350)); im.paste(Image.open('/tmp/ph/raw/o1.png').convert('RGB'),(0,0))
  for i,k in enumerate([0,2]): im.paste(Image.open(f'/tmp/ph/raw/o{k}.png').convert('RGB').resize((800,450)),(i*800,900))
  im.save('/tmp/ph/cord.jpg',quality=88)
asyncio.run(main())
