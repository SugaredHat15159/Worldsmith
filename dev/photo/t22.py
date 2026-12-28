import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    t0=time.time(); g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,start='same',play=True,fog=False); print('open',round(time.time()-t0,1))
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,9);window.mk=(k,x,y,pr)=>{const b=PH.b(k,x,y,0,false);b.prog=pr;b.pw=1;b.lead=1;return b};mk('goliath',-15,5,.55);mk('ironclad',0,8,.8);mk('thunderhead',18,5,.35);const g=mk('goliath',33,4,0);g.gh=1;for(const [k,x,y] of [['mender2',-16,-1],['mender2',-10,-2],['mender',-13,-3],['fabcar2',-3,-1],['fabcar',3,-1],['fabair2',10,-1]])PH.u(k,x,y,1.57);PH.b('factory',-26,2);PH.b('mine',-22,-8);for(let i=0;i<10;i++)PH.u('tank',-10+i*2.4,-9,1.57);for(let i=0;i<24;i++)PH.u('bot',-9+i%12*1.6,-13-(i/12|0)*1.5,1.57);View.resync();PH.cam(-1.57,.42,52,6)})()")
    await g.fr(6); await g.shot('q0',ui=False)
    await g.ev("(()=>{PH.cam(-1.57,.55,24,0,-22,-8)})()"); await g.shot('q1')
    await g.ev("(()=>{window.CAM=null;const c=View.C;c.want=c.dist=250;c.n.set(...PH.s.n)})()"); await g.fr(4); await g.shot('q2',ui=True)
    await g.ev("(()=>{const c=View.C;c.want=c.dist=120})()"); await g.fr(4); await g.shot('q3',ui=True)
    await g.ev("(()=>{WS.__u([Sim.S.U.find(u=>u.k==='mender2').id]);View.C.want=View.C.dist=60})()"); await g.fr(4,250); await g.ev("document.querySelector('#cards [data-v=goliath]').click()"); await g.pg.mouse.move(760,520); await g.fr(3,250); await g.pg.hover('#cards [data-v=goliath]'); await g.fr(2,250); await g.shot('q4',ui=True); await g.pg.mouse.move(760,480); await g.fr(3,250); await g.shot('q5',ui=True)
    # landing and system
    print(g.E)
    from PIL import Image
    for i in range(6): Image.open(f'/tmp/ph/raw/q{i}.png').convert('RGB').save(f'/tmp/ph/q{i}.jpg',quality=85)
asyncio.run(main())
