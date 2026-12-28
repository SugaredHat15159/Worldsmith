import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:1,model:1,ground:1,fx:.4,deco:.6,sky:1,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True); pg=g.pg
    await pg.evaluate("Net.send&&0"); await g.ev("(()=>{})()")
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("document.querySelector('[data-a=sysm][data-v=fathom]').click()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(4)
    z=await g.ev("Sim.S.T[0].spots[1]"); await pg.click(f'#worlds [data-v="{z[0]}"]'); await g.fr(20,60); await g.shot('w0',ui=True); await pg.mouse.click(800,430)
    for _ in range(30): await g.fr(1,200)
    await g.shot('w1',ui=True); G="[...document.querySelectorAll('#cards [data-a=build]')].map(b=>b.dataset.v).join()"; print(await g.ev(G)); await pg.hover('#cards .cell'); await g.fr(1,250)
    mn=await g.ev("Sim.S.W.findIndex(w=>w.moon)"); await pg.click(f'#worlds [data-v="{mn}"]'); await g.ev("View.C.want=View.C.dist=90"); await g.fr(8,60); await g.shot('w2',ui=True)
    # stall
    await g.ev("(()=>{const h=Sim.S.T[0].home;WS.go(h);const t=Sim.S.T[0];WS.pause(true);t.res.energy=0;t.res.metal=120;t.sup=.55;t.supM=1;t.wantE=310;t.inE=170;t.wantM=60;t.inM=48;const w=Sim.S.W[h];})()"); await g.fr(25,250); await g.shot('w3',ui=True); print(g.E)
    from PIL import Image
    im=Image.new('RGB',(3200,1800))
    for i in range(4): im.paste(Image.open(f'/tmp/ph/raw/w{i}.png').convert('RGB'),((i%2)*1600,i//2*900))
    im.resize((2240,1260)).save('/tmp/ph/w.jpg',quality=88)
asyncio.run(main())
