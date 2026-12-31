import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/s{n}.png',timeout=180000); print(n,g.E[-2:],flush=True)
    run="(n=>{for(let i=0;i<n;i++)Sim.step(.05);for(const e of Sim.drain())View.event(e)})"
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,16);PH.b('rock',-14,2);for(let i=0;i<8;i++)PH.u('tank',i*3-8,6,0,1);const u=PH.u('mender2',-9,-4);window.HK=Sim.tkinds(1)[0];const x=PH.u(HK,14,-6,0,1);x.hp=1;Sim.hurt(x,9,0);const y=PH.u(Sim.tkinds(1)[2],25,-4,0,1);y.hp=1;Sim.hurt(y,9,0);View.focus(h,PH.s.t,75)})()"); await g.fr(14,150); await g.ev(run+"(70)"); await g.fr(8,200); await sc('hulk')
    q=await g.ev("(()=>{const x=Sim.S.X.find(x=>x.hk==='goliath'),p=View.project(View.wp(x.w,x.p,.5));return [p.x,p.y]})()"); await pg.mouse.move(q[0],q[1]); await g.fr(4,250); await sc('label')
    print(await g.ev("(()=>{const b=Sim.S.B.find(b=>b.k==='rock');b.chg=1;const t=performance.now();return Sim.exec(0,{a:'super',k:'rock',w:PH.s.w,tile:Sim.tileAt(PH.s.w,PH.p(4,8),PH.s.t)})})()"))
    await g.ev(run+"(400)"); await g.fr(3,200); await sc('in1'); await g.ev(run+"(150)"); await g.fr(3,200); await sc('in2')
    await g.ev("window.T1=performance.now();"+run+"(60);window.T2=performance.now()"); print('step+rebuild ms',await g.ev("T2-T1")); await g.fr(3,200); await sc('hit'); await g.ev(run+"(100)"); await g.fr(10,300); await sc('after'); await g.ev("PH.cam(-1.2,.6,60,0)"); await g.ev(run+"(600)"); await g.fr(12,400); await sc('crater')
    await g.ev("(()=>{const c=Sim.cmdr(0);View.focus(c.w,c.tile,50);Sim.S.nukes.push({id:Sim.S.nid++,o:1,from:c.w,ft:0,to:c.w,tt:c.tile,t:0,dur:9});WS.pause(true)})()"); await g.fr(8,300); await sc('alarm'); await g.ev(run+"(200)"); await g.ev("(()=>{const c=Sim.cmdr(0);if(c)Sim.hurt(c,99999,1)})()"); await g.ev("WS.pause(false)"); await pg.wait_for_timeout(9000); await sc('end')
asyncio.run(main())
