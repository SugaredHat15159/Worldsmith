import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/bb{n}.png',timeout=180000); print(n,g.E[-3:],flush=True)
    print(await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);const w=S.W.find(w=>!w.moon&&w.kind!=='gas'&&w.id!==h&&!S.T.some(t=>t.home===w.id));window.X=w.id;View.focus(w.id,10,w.R*2.4);return [w.name,w.kind,w.R].join()})()")); await g.fr(10,200)
    run="(n=>{for(let i=0;i<n;i++)Sim.step(.05);for(const e of Sim.drain())View.fx?View.fx(e):0;})"
    print(await g.ev("Object.keys(View).filter(k=>/fx|event|on/.test(k)).join()"))
    await g.ev("(()=>{const S=Sim.S,m=S.W.find(w=>w.moon&&!w.ast&&w.id!==X);m.smash={from:Sim.pos(m.id),to:X,t:44.6,dur:45,by:1};Sim.addB(1,m.id,m.main[2],'engine',true)})()")
    await g.ev("WS.pause(false)"); await g.fr(12,60); print(await g.ev("Sim.S.W[X].dead")); await sc('0')
    for n,k in (('1',26),('2',14),('3',30),('4',60),('5',90)):
      await g.fr(k,60); await sc(n)
    await g.ev('(()=>{const w=Sim.S.W[X];for(let i=0;i<1200&&w.dead;i++)Sim.step(.05);View.focus(X,w.ore.findIndex(Boolean),w.R*2.2)})()'); await g.fr(40,300); await sc('6'); await g.ev("(()=>{const S=Sim.S,w=S.W[X];S.U.forEach(u=>u.o||0);const l=w.ore.map((o,t)=>o?t:-1).filter(t=>t>=0);for(let i=0;i<4;i++){const f=Sim.addF(i%2,i%3?'sift':'sift',X,l[i]);f.up=0}const a=Sim.addF(0,'warden',X,l[0]+3);a.up=0;const b=Sim.addF(0,'ofab',X,l[0]+6);b.up=0;View.focus(X,l[0],46);})()"); await g.fr(40,200); await sc('7'); await pg.keyboard.press('m'); await g.fr(30,200); await sc('8')
asyncio.run(main())
