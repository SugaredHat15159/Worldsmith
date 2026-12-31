import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/o{n}.png',timeout=180000); print(n,g.E[-2:],flush=True)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);for(let i=0;i<4;i++)PH.u('tank',i*3-6,3);window.H=PH.fl('hammer',2,-2);H.up=0;WS.__u([]);View.focus(h,PH.s.t,95)})()"); await g.fr(16,150)
    q=await g.ev("(()=>{const p=View.shipScreen(H);return [p.x,p.y]})()"); print(q); await pg.mouse.move(*q); await g.fr(4,80); await sc('ship'); await pg.mouse.down(); await pg.mouse.up(); await g.fr(2,60); await pg.mouse.move(300,600); await g.fr(5,150); await sc('shipsel')
    await g.ev("(()=>{const m=Sim.S.W.find(w=>w.moon&&w.parent!==Sim.S.T[0].home);m.smash={from:Sim.pos(m.id),to:Sim.S.T[0].home,t:3,dur:45,by:1};View.C.sys=true;window.MM=m})()"); await pg.keyboard.press('m'); await g.fr(12,250); print(await g.ev("View.C.sys")); await sc('sys1')
    if not await g.ev("View.C.sys"): await pg.keyboard.press('m'); await g.fr(14,250); await sc('sys1')
    for t in (28,38): await g.ev(f"MM.smash.t={t}"); await g.fr(5,250); await sc(f'sys{t}')
asyncio.run(main())
