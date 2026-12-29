import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,start='same',play=True,fog=False)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,9);S.T[0].res.metal=900;PH.u('x00',-17,9,-1.57);PH.u('x02',0,9,-1.57);PH.u('x01',16,8,-1.57);PH.b('factory',-27,2);PH.b('mine',-22,-8);for(let i=0;i<10;i++)PH.u('tank',-10+i*2.4,-6,-1.57);for(let i=0;i<24;i++)PH.u('bot',-9+i%12*1.6,-10-(i/12|0)*1.5,-1.57);PH.u('mender2',5,-3);PH.u('fabcar2',9,-3);PH.u('flak',14,-4);PH.u('brute',16,-6);PH.b('power',26,-4);PH.b('power',29,-7);PH.b('turret',22,-9);PH.b('radar',30,2);PH.b('botadv',-30,-10);PH.fl('ofab',10,30);PH.fl('corsair',-10,28);View.resync();PH.cam(-1.57,.42,54,5)})()")
    await g.fr(6); await g.shot('m0')
    await g.ev("(()=>{window.CAM=null;const c=View.C;c.want=c.dist=200;c.n.set(...PH.s.n)})()"); await g.fr(4,250); await g.shot('m1',ui=True)
    await g.ev("(()=>{View.C.want=View.C.dist=100})()"); await g.fr(4,250); await g.shot('m2',ui=True)
    await g.ev("(()=>{WS.__u([Sim.S.U.find(u=>u.k==='mender2').id]);View.C.want=View.C.dist=150})()"); await g.fr(4,250); await g.ev("document.querySelector('#cards [data-v=mine]').click()"); await g.pg.mouse.move(700,420); await g.fr(4,250); await g.shot('m3',ui=True)
    await g.ev("(()=>{View.C.want=View.C.dist=60;document.querySelector('#cards [data-v=power]').click()})()"); await g.fr(4,250); await g.pg.mouse.move(980,330); await g.fr(2,250); await g.pg.mouse.down(); await g.pg.mouse.move(1100,480,steps=4); await g.fr(2,250); await g.shot('m4',ui=True); await g.pg.mouse.up(); await g.fr(2,250)
    await g.ev("document.querySelector('#cards [data-v=goliath]').click()"); await g.pg.mouse.move(780,360); await g.fr(4,250); await g.shot('m5',ui=True)
    print(await g.ev("JSON.stringify({u:[...new Set(Sim.UK)].filter(k=>!View.GLYPHS[View.roleOf(k)]),f:Object.keys(Sim.F).filter(k=>!View.GLYPHS[View.shipOf(k)])})"))
    print(g.E)
asyncio.run(main())
