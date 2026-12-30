import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
W=int(sys.argv[1]); H=int(sys.argv[2]); t=sys.argv[3]
async def main():
  async with async_playwright() as p:
    g=await Game(W,H,"{res:1,shadow:2,model:2,ground:2,fx:.6,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg; k=pg.keyboard
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/p{t}{n}.png',timeout=180000)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);PH.b('factory',-14,16);PH.b('power',-4,18);PH.b('power',1,18);PH.b('silo',16,14);window.L=[];for(const [k,n] of [['fabcar2',1],['tank',4],['heavy',2],['arty',1],['flak2',1]])for(let i=0;i<n;i++)L.push(PH.u(k,L.length*3.4-12,2).id);for(let i=0;i<10;i++)Sim.step(.05);Sim.drain();View.focus(h,PH.s.t,62);WS.__u([L[0]])})()"); await g.fr(10,150)
    await k.press('x'); await g.fr(1,250); await pg.click('#cards [data-v=turret]'); await pg.mouse.move(W*.27,H*.62); await pg.mouse.down(); await pg.mouse.move(W*.5,H*.6,steps=4); await pg.mouse.move(W*.7,H*.55,steps=4); await g.fr(3,150); await sc(0); await pg.mouse.up(); await k.press('Escape')
    await pg.hover('#cards [data-v=howie]'); await g.fr(2,150); await sc(1)
    await pg.hover('#orders [data-v=patrol]'); await pg.click('#worlds [data-a=pinfo]'); await pg.hover('#orders [data-v=patrol]'); await g.fr(2,150); await sc(2); await k.press('Escape'); await k.press('Escape'); await k.press('Escape'); await g.fr(1,250); await pg.wait_for_timeout(500); await sc(3); print(g.E)
asyncio.run(main())
