import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); k=g.pg.keyboard; m=g.pg.mouse
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);for(const T of S.T){T.res.metal=700;T.res.energy=2000}window.M=PH.u('medic',-8,-2).id;window.G=PH.u('surgeon',0,-2).id;window.A=PH.u('angel',8,0).id;PH.b('gun1',-9,5);PH.b('turret',-4,5);for(const u of S.U)u.cd=99;const e=PH.b('factory',9,9,1);e.hp=60;window.E=e.id;S.X.push({id:S.nid++,w:h,tile:Sim.tileAt(h,PH.p(5,-7)),m:90,till:S.t+900});window.at=id=>{const u=Sim.unit(id),q=View.unitScreen(u);return [q.x,q.y]};window.pt=(x,y)=>{const q=View.project(View.wp(h,PH.p(x,y),0));return [q.x,q.y]};View.resync();PH.cam(-1.57,1.05,46)})()")
    await g.fr(6,120); V="[...document.querySelectorAll('#cards [data-a=build]')].map(e=>e.dataset.v).join()"
    await g.ev("WS.__u([M])"); await g.fr(2,150); ck('Patch shows only mines and gates',await g.ev(V)=='lmine,gate' or await g.ev(V)=='gate,lmine',await g.ev(V))
    t=await g.ev("document.querySelector('#ctx').innerText"); ck('Patch can capture, not reclaim',await g.ev("!!document.querySelector('[data-a=seize]:not([disabled])')&&!document.querySelector('[data-a=salv]:not([disabled])')"))
    await g.shot('st2a',ui=True,frames=1)
    await g.ev("WS.__u([G])"); await g.fr(2,150); v=await g.ev(V); ck('Surgeon shows defences',all(q in v.split(',') for q in ['turret','aa','radar','wall','gun1','lmine']) and 'power' not in v,v); ck('Surgeon reclaims',await g.ev("!!document.querySelector('[data-a=salv]:not([disabled])')"))
    n=await g.ev("Sim.S.B.length"); await k.press('1'); await g.fr(1,100)
    for q in [(560,620),(640,650),(500,560),(700,700)]:
      await m.click(*q); await g.fr(1,150)
      if await g.ev("Sim.S.B.length")>n: break
    ck('Surgeon places a gun',await g.ev("Sim.S.B.length")>n and await g.ev("(Sim.unit(G).jobs||[]).length")==1); await k.press('Escape'); await g.fr(1)
    await g.ev("WS.__u([A])"); await g.fr(2,150); ck('Halo has no build grid',await g.ev(V)=='' ,await g.ev(V)); await k.press('e'); await g.fr(1); ck('E asks for wreckage',await g.ev("!!WS.mode")); await k.press('Escape')
    await g.ev("WS.__u([M])"); await k.press('o'); await g.fr(1); q=await g.ev("(()=>{const q=View.project(View.wb(Sim.bld(E),1));return [q.x,q.y]})()"); await m.click(*q); await g.fr(1,150); ck('O and a click captures',await g.ev("Sim.unit(M).cap===E||(Sim.unit(M).cq||[]).some(c=>c.id===E)"))
    await g.ev("(()=>{for(let i=0;i<340;i++){const e=Sim.bld(E);if(e&&e.o===1)e.hp=60;Sim.step(.05)}})()"); await g.fr(4,150); await g.shot('st2b',ui=True,frames=2)
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in ['st2a','st2b']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=85)
asyncio.run(main())
