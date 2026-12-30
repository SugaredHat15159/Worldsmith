import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:0,model:1,ground:0,fx:.4,deco:.3,sky:1,bloom:0,anim:1}").open(p,seed=18,play=True,fog=False); m=g.pg.mouse; k=g.pg.keyboard
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);for(const T of S.T)T.res.metal=900;PH.site(h,0,5);for(let i=0;i<4;i++)PH.u('tank',-8+i*2.4,-4);PH.u('buggy',-8,2);PH.u('fabcar',4,-2);PH.u('fabcar',4,3);const e=PH.u('tank',9,8,0,1);e.st=1e9;View.resync();window.ids=k=>S.U.filter(u=>u.o===0&&u.k===k).map(u=>u.id);window.U1=k=>S.U.find(u=>u.o===0&&u.k===k);window.xy=u=>{const p=View.unitScreen(u);return [p.x,p.y]};PH.cam(-1.57,1.15,46)})()"); await g.fr(4)
    n=lambda:g.ev("(document.querySelector('#ctx h2')||{textContent:'(nothing)'}).textContent"); xy=lambda e:g.ev(f"xy({e})")
    a=await xy("Sim.S.U.filter(u=>u.o===0&&u.k==='tank')[0]"); b=await xy("Sim.S.U.filter(u=>u.o===0&&u.k==='tank')[2]")
    await m.click(*a); await g.fr(2,250); ck('click selects one',await n()=='Mauler',await n()); await k.down('Shift'); await m.click(*b); await g.fr(1,250); ck('shift adds','2 ' in await n(),await n()); await k.up('Shift'); await k.down('Alt'); await m.click(*b); await k.up('Alt'); await g.fr(1,250); ck('alt takes away',await n()=='Mauler',await n())
    ck('war plan is gone',not await g.ev("document.querySelector('#plan').textContent"))
    t=await g.ev("[...document.querySelectorAll('#orders .oi')].map(b=>b.getAttribute('aria-label')).join()"); ck('stance buttons','Fire at will' in t and 'Hold position' in t,t)
    await k.press('h'); await k.press('h'); await g.fr(1,250); await k.press('j'); await g.fr(1,250); t=await g.ev("[...document.querySelectorAll('#orders .oi')].map(b=>b.getAttribute('aria-label')).join()"); ck('stance keys','Hold fire' in t and 'Roam' in t,t); ck('stance reached the rules',await g.ev("Sim.S.U.some(u=>u.fs===2&&u.ms===2)"))
    await k.press('h'); await k.press('j'); await k.press('j')
    await k.press('Control+a'); await g.fr(1,250); ck('Ctrl+A picks fighters only',(await n()).startswith('5 '),await n())
    await k.down('Control'); await m.click(1000,300,button='right'); await k.up('Control'); await g.fr(1,250); ck('ctrl right-click advances',await g.ev("ids('tank').every(i=>Sim.unit(i).ord&&Sim.unit(i).ord.am)")); 
    await k.down('Shift'); await m.click(800,250,button='right'); await k.up('Shift'); await g.fr(1); ck('shift queues',await g.ev("ids('tank').every(i=>Sim.unit(i).cq.length===2)")); await k.press('Shift+P'); await g.fr(1); await m.click(700,300); await g.fr(1); await m.click(900,350); await g.fr(1); await m.click(500,500,button='right'); await g.fr(1); ck('shift+P queues a patrol',await g.ev("ids('tank').every(i=>Sim.unit(i).cq.length===3&&Sim.unit(i).cq[2].k==='patrol')"),await g.ev("JSON.stringify(U1('tank').cq.map(c=>c.k))"))
    await k.press('s'); await g.fr(1); await k.press('a'); await g.fr(1); await m.click(1000,350); await g.fr(1); ck('T and click advances',await g.ev("U1('tank').ord.am===1"))
    await k.press('s'); e=await xy("Sim.S.U.find(u=>u.o===1&&u.k==='tank')"); await m.click(*e,button='right'); await g.fr(1); ck('right-click enemy attacks',await g.ev("U1('tank').ord.tg>0")); await k.press('s')
    await g.ev("WS.__u([ids('fabcar')[0]])"); await g.fr(1,250); f=await xy("Sim.unit(ids('fabcar')[1])"); await m.click(*f,button='right'); await g.fr(1,250); ck('right-click friend assists',await g.ev("Sim.unit(ids('fabcar')[0]).esc===ids('fabcar')[1]")); await g.shot('ctl1',ui=True)
    await g.ev("window.P0=Sim.S.U.filter(u=>u.o===0).map(u=>[u.id,[...u.p]])"); await g.ev("for(let i=0;i<20*60;i++)Sim.step(.05);Sim.drain()"); w=await g.ev("Math.max(...P0.filter(x=>Sim.unit(x[0])).map(([i,p])=>Sim.dist(PH.s.w,Sim.unit(i).p,p)))"); ck('nobody wanders for a minute',w<.6,w)
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    Image.open('/tmp/ph/raw/ctl1.png').convert('RGB').save('/tmp/ph/ctl1.jpg',quality=85)
asyncio.run(main())
