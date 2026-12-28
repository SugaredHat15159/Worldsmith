import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:1,model:1,ground:1,fx:.4,deco:.6,sky:1,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True); pg=g.pg
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("document.querySelector('[data-a=start2][data-v=apart]').click()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(4)
    for i in range(3):
      z=await g.ev(f"Sim.S.T[0].spots[{i}]"); 
      if i: await g.ev("document.querySelector('[data-a=sys]').click()"); await g.fr(5)
      await pg.click(f'#worlds [data-v="{z[0]}"]'); 
      for n in (3,20,40): await g.fr(n,60); print(z,n,await g.ev(f"(()=>{{const p=View.project(View.wp({z[0]},Sim.geo(Sim.S.W[{z[0]}].f).P[{z[1]}],.5));return [p.x|0,p.y|0,View.C.dist|0,View.C.want|0]}})()"))
      await g.shot(f'f{i}',ui=True)
    # timing of the node overlay
    print(await g.ev("(()=>{const c=document.querySelector('#ov').getContext('2d');let t=performance.now();for(let i=0;i<200;i++)FR(0);return Sim.S.W.map(w=>w.name+':'+w.ore.filter(o=>o).length).join()})()"))
    print(g.E)
    from PIL import Image
    im=Image.new('RGB',(1600,900))
    for i in range(3): im.paste(Image.open(f'/tmp/ph/raw/f{i}.png').convert('RGB').resize((800,450)),((i%2)*800,i//2*450))
    im.save('/tmp/ph/f.jpg',quality=88)
asyncio.run(main())
