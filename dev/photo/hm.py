import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
W=int(sys.argv[1]); H=int(sys.argv[2]); t=sys.argv[3]
async def main():
  async with async_playwright() as p:
    g=await Game(W,H,"{res:.5,shadow:0,model:0,ground:0,fx:.2,deco:0,sky:0,bloom:0,anim:0}").open(p,seed=18,play=False,fog=True); pg=g.pg
    ck=lambda s: g.ev(f"(()=>{{const e=document.querySelector(`{s}`);if(!e)return 'none '+`{s}`;e.dispatchEvent(new MouseEvent('click',{{bubbles:true}}));return ''}})()")
    async def sc(n): await pg.wait_for_timeout(700); await pg.screenshot(path=f'/tmp/ph/raw/m{t}{n}.png',timeout=180000); print(n,await g.ev("(()=>{const b=document.querySelector('#menu .body');return b?[b.scrollWidth-b.clientWidth,b.scrollHeight-b.clientHeight]:0})()"))
    await sc(0)
    for i,v in enumerate(['setup','war','mp','look','load','settings','keys','how']): print(await ck(f'[data-a=go][data-v={v}]')); await sc(i+1)
    print(g.E)
asyncio.run(main())
