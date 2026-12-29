import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False); k=g.pg.keyboard; m=g.pg.mouse
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,9);window.F=PH.u('mender',-10,-8).id;PH.b('botfac',-16,8);PH.b('power',-8,10);PH.b('power',-5,10);PH.b('turret',12,8);let x=-8;for(const u of ['bot','bot','bot','tank','tank','gren','flame','buggy','heavy','ram','snipe','arty'])PH.u(u,x+=2.2,0,1.57);View.resync();PH.cam(-1.57,1.0,60)})()")
    await g.fr(6,120); await g.ev("WS.__u([F])"); await g.fr(2,150); await g.shot('p29a',ui=True,frames=1)
    print(await g.ev("document.querySelector('[data-a=build][data-v=turret]')?1:0"))
    await g.ev("document.querySelector('[data-a=build][data-v=turret]').click()"); await g.fr(1,100)
    await m.move(420,640); await m.down(); await m.move(700,560,steps=4); await m.move(1150,520,steps=6); await g.fr(1,100); await g.shot('p29b',ui=True,frames=1)
    n=await g.ev("Sim.S.B.length"); await m.up(); await g.fr(1,100); print('placed',await g.ev("Sim.S.B.length")-n, await g.ev("(()=>{const l=Sim.S.B.filter(b=>b.k==='turret'&&b.gh);return l.slice(1).map((b,i)=>Sim.dist(b.w,Sim.bpos(b),Sim.bpos(l[i])).toFixed(1))+''})()"))
    await k.press('Escape')
    # a flight
    await g.ev("(()=>{window.CAM=null;const S=Sim.S,h=S.T[0].home,to=S.W.find(w=>w.id!==h&&w.parent===undefined&&w.kind!=='gas').id,b=S.W.filter(w=>w.parent===undefined&&w.kind!=='gas'&&w.id!==h);for(const w of b.slice(0,2)){const f=Sim.addF(0,'corsair',h,5);Sim.exec(0,{a:'sail',w:h,to:w.id,ids:[f.id]})}for(let i=0;i<300;i++){Sim.step(.05);Sim.drain()}console.log(S.pods.length)})()")
    await k.press('Tab'); await g.fr(25,120); await g.shot('p29c',ui=True,frames=2)
    print(g.E[:3])
asyncio.run(main())
