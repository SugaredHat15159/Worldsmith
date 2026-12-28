import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    print(await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}
      const o=S.W.find(w=>w.id!==h&&!w.dead&&w.kind!=='gas'&&w.main.length>40);window.OW=o.id;const t=o.main.find(t=>!o.occ[t]&&!o.ore[t]);window.GG=Sim.addB(0,o.id,t,'gate',true);for(let i=0;i<6;i++)Sim.addB(0,h,S.W[h].main.filter(t=>!S.W[h].occ[t]&&!S.W[h].ore[t])[i*17+300]||5,'power',true);
      PH.site(h,0,6);window.FF=PH.fl('helios',0,2,-1.2);for(let i=0;i<10;i++)PH.u('heavy',-12+i%5*6,-16-(i/5|0)*3,1.57,1).st=1e9;View.resync();PH.cam(-1.57,.22,46,15);
      return [h,OW,Sim.exec(0,{a:'portal',id:FF.id,b:GG.id})]})()"""))
    async def go(n,shots,rich=True):
      for i in range(n):
        await g.ev("(()=>{Object.assign(Sim.S.T[0].res,{metal:1000,energy:2000});Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,100)
        if i in shots: await g.shot(shots[i]); Image.open(f'/tmp/ph/raw/{shots[i]}.png').convert('RGB').save(f'/tmp/ph/{shots[i]}.jpg',quality=90)
    await go(34,{30:'p0'}); await go(34,{33:'p1'})
    print(await g.ev("FF.pk"))
    await g.ev("""(()=>{const S=Sim.S,W=S.W[OW],P=Sim.geo(W.f).P,l=[];const near=W.main.filter(t=>!W.occ[t]&&Sim.dist(OW,P[t],P[GG.tile])<11);for(let i=0;i<46;i++)l.push(Sim.addU(0,i%6==5?'heavy':i%3==2?'tank':'bot',OW,near[i%near.length]).id);const n=near[0];window.XX=Sim.addU(0,'x00',OW,n);l.push(XX.id);window.ER=Sim.exec(0,{a:'launch',ids:l,w:Sim.S.T[0].home,tile:Sim.under(FF)})})()"""); print(await g.ev("ER"))
    await g.ev("PH.cam(-1.57,.12,44,11)"); await go(40,{9:'p2',16:'p2b',39:'p3'})
    print(await g.ev("[XX.w,Sim.S.U.filter(u=>u.w===Sim.S.T[0].home).length]"))
    await g.ev("PH.cam(-1.57,-.25,30,13)"); await g.shot('p4'); Image.open('/tmp/ph/raw/p4.png').convert('RGB').save('/tmp/ph/p4.jpg',quality=90)
    await g.ev("(()=>{WS.__f([FF.id])})()"); await g.ev("PH.cam(-1.57,.8,70,8)"); await g.fr(3); await g.shot('p5',ui=True); Image.open('/tmp/ph/raw/p5.png').convert('RGB').save('/tmp/ph/p5.jpg',quality=90)
    print(g.E); await g.b.close()
  im=Image.new('RGB',(1840,1554))
  for i,n in enumerate(['p0','p1','p2','p3','p4','p5']): im.paste(Image.open(f'/tmp/ph/{n}.jpg').resize((920,518)),((i%2)*920,i//2*518))
  im.save('/tmp/ph/p.jpg',quality=88)
asyncio.run(main())
