import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=False); q=g.pg
    async def raf(n=3):
      for i in range(n): await q.evaluate("(()=>{const f=window.__f;window.__f=null;window.__t+=60;f&&f(window.__t)})()"); await q.wait_for_timeout(60)
    # let every waiting frame run, the preview has its own loop
    await q.evaluate("(()=>{const l=[];window.requestAnimationFrame=f=>{l.push(f);return 1};window.RAF=()=>{const a=l.splice(0);window.__t+=60;for(const f of a)f(window.__t)}})()")
    await q.click('[data-v=look]'); 
    for i in range(3): await q.evaluate("RAF()")
    await q.screenshot(path='/tmp/ph/raw/m0.png')
    for v in ['frame:bastion','head:visor','back:fins','finish:black','trim:orange','light:amber','emblem:crown','drop:storm']: await q.click(f'[data-v="{v}"]')
    await q.fill('#name','Ironside')
    for i in range(3): await q.evaluate("RAF()")
    await q.screenshot(path='/tmp/ph/raw/m1.png'); print(await q.evaluate("localStorage.getItem('ws-look')+localStorage.getItem('ws-name')"))
    await q.click('[data-v=setup]'); await q.wait_for_timeout(300); await q.screenshot(path='/tmp/ph/raw/m2.png'); print(await q.evaluate("document.body.innerText.match(/workshop|design/gi)")); print(g.E); await g.b.close()
  im=Image.new('RGB',(1600,1350)); 
  for i in range(3): im.paste(Image.open(f'/tmp/ph/raw/m{i}.png').convert('RGB').resize((800,450) if i else (1600,900)),((0,0) if i==0 else ((i-1)*800,900)))
  im.save('/tmp/ph/cmenu.jpg',quality=88)
asyncio.run(main())
