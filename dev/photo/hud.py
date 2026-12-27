import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:1,model:1,ground:1,fx:.6,deco:.6,sky:1,bloom:0,anim:1}").open(p,seed=18,play=True,fog=True)
    await g.shot('h1',ui=True)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;for(const T of S.T){T.res.metal=900;}PH.site(h,0,4);const k=['factory','vehadv','port','power'];PH.b('factory',-9,0);PH.b('vehadv',-3,0);PH.b('port',4,0);PH.b('power',9,0);PH.b('power',9,5);const b=PH.b('botfac',2,8,0,false);b.prog=.45;const c=PH.b('power',-6,8,0,false);c.prog=.8;PH.u('fabcar',-3,5);PH.u('fabcar2',0,5);for(let i=0;i<5;i++)PH.u('tank',-6+i*2,-6);window.Y=PH.b('yard',0,2);PH.fl('ofab',6,6);PH.fl('omega',-8,4);View.resync();})()")
    await g.ev("(()=>{const u=Sim.S.U.find(u=>u.k==='fabcar2');PH.cam(-1.2,.8,34);WS.__u([u.id])})()"); await g.shot('h2',ui=True)
    await g.ev("(()=>{const b=Sim.S.B.find(b=>b.k==='vehadv');for(const k of ['heavy','heavy','fabcar2','ram'])console.log(Sim.exec(0,{a:'train',w:b.w,k,id:b.id}));WS.__b(b.id)})()"); await g.shot('h3',ui=True)
    await g.ev("(()=>{WS.__u(Sim.S.U.filter(u=>u.k==='tank').map(u=>u.id));PH.cam(-1.2,.6,60,8)})()"); await g.shot('h4',ui=True)
    await g.ev("(()=>{WS.__f(Sim.S.F.filter(u=>u.k==='ofab').map(u=>u.id));PH.cam(-1.2,.5,26,16)})()"); await g.shot('h5',ui=True)
    print(g.E)
    from PIL import Image
    for n in ['h1','h2','h3','h4','h5']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=82)
asyncio.run(main())
