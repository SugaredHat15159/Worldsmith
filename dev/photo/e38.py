import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/cd{n}.png',timeout=180000); print(n,g.E[-3:],flush=True)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);const w=S.W.find(w=>!w.moon&&w.kind!=='gas'&&w.id!==h&&!S.T.some(t=>t.home===w.id));window.X=w.id;Sim.doom(X,1);Sim.drain();for(let i=0;i<930;i++)Sim.step(.05);Sim.drain();View.reset()})()")
    await g.ev("(()=>{const a=Sim.S.W.find(w=>w.ast);window.A=a.id;Sim.addB(0,a.id,a.main.find(t=>!a.ore[t]),'engine',true);const T=a.main;for(let i=0;i<5;i++){const t=T.filter(t=>a.ore[t])[i*3];Sim.addB(0,a.id,t,'mine',true)}View.focus(A,T.filter(t=>a.ore[t])[3],22)})()"); await g.fr(16,200); await sc('ast'); await g.ev('View.focus(A,90,34)'); await g.fr(10,150); await sc('ast2')
    await g.ev("(()=>{const h=Sim.S.T[1].home;const a=Sim.S.W[A];Sim.exec(0,{a:'smash',w:A,to:h,tile:Sim.S.W[h].main.find(t=>Sim.dist(h,Sim.geo(Sim.S.W[h].f).P[t],Sim.geo(Sim.S.W[h].f).P[Sim.S.T[1].base])>70)});a.smash.t=40.6;View.focus(h,Sim.S.T[1].base,90)})()"); await g.fr(10,150); await sc('fall')
    await g.ev("WS.pause(false)"); await g.fr(74,60); await sc('a0')
    for i in range(1,8):
      await g.fr(20,60); await sc('a%d'%i); print(await g.ev("JSON.stringify([View.C.cine&&View.C.cine.x,View.C.dist,Sim.S.t.toFixed(1),View.C.jump])"))
asyncio.run(main())
