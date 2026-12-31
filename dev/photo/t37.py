import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/t{n}.png',timeout=180000); print(n,g.E[-2:],flush=True)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);window.A=[PH.u('tank',-4,2),PH.u('bot',2,3)];window.H=PH.fl('hammer',8,-4);H.up=0;WS.__u([]);View.focus(h,PH.s.t,55)})()"); await g.fr(14,150)
    async def at(js): 
      q=await g.ev(js); await pg.mouse.move(q[0],q[1]); await g.fr(3,60); return q
    q=await at("(()=>{const p=View.shipScreen(H);return [p.x,p.y]})()"); await sc('ho'); 
    q=await at("(()=>{const p=View.unitScreen(A[0]);return [p.x,p.y]})()"); await sc('hu'); await pg.mouse.down(); await pg.mouse.up(); await g.fr(1,10); await sc('sel'); print(await g.ev("JSON.stringify(WS.sel||0)"))
    await g.ev("(()=>{const t=PH.s.t,w=PH.s.w;Sim.dig(w,PH.p(2,-26),15);for(const e of Sim.drain())View.event(e);const W=Sim.S.W[w];for(let i=0;i<4;i++)PH.u('tank',i*4-4,-26);View.focus(w,Sim.tileAt(w,PH.p(2,-26),t),62)})()"); await g.fr(12,250); await sc('dig'); await g.ev("PH.cam&&0"); 
    await g.ev("(()=>{const c=Sim.cmdr(0);Sim.S.nukes.push({id:Sim.S.nid++,o:1,from:c.w,ft:0,to:c.w,tt:c.tile,t:0,dur:4})})()"); await g.fr(4,100); await sc('al'); await g.ev("(()=>{for(let i=0;i<100;i++)Sim.step(.05);const c=Sim.cmdr(0);Sim.hurt(c,99999,1);for(let i=0;i<20;i++)Sim.step(.05)})()"); await g.fr(30,300); await sc('end')
    await pg.evaluate("WS.Game.quit()"); await g.fr(4,200)
    for v in ('home','single','cmdr','set'):
      if v!='home': await pg.evaluate("v=>document.querySelector(`#menu .list [data-v=${v}]`).click()",{'single':'setup','cmdr':'look','set':'settings'}[v])
      if v=='cmdr': await pg.evaluate("document.querySelector('#menu .subnav [data-v=how]').click()")
      if v=='set': await pg.evaluate("document.querySelector('#menu .subnav [data-v=keys]').click()")
      await g.fr(3,200); await sc('m'+v)
asyncio.run(main())
