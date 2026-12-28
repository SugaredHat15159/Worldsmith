import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    async def snap(n): 
      await g.shot(n); Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=86)
    print(await g.ev("Object.keys(PH).join()"))
    # walk
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}PH.site(h,0,6);window.gx=PH.u('x00',-6,0,-1.2);window.gt=PH.u('x03',8,0,-1.57);for(const u of [gx,gt])Sim.exec(0,{a:'order',ids:[u.id],w:h,tile:Sim.tileAt(h,PH.p(u===gx?-6:8,-22),u.tile)});for(let i=0;i<24;i++)PH.u('bot',-8+i%12*1.4,-12-(i/12|0)*1.4,-1.57,1).st=1e9;View.resync();PH.cam(-1.57,.3,50,7)})()""")
    for i in range(40): await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
    await snap('f1')
    # fire at each other
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}PH.u('x00',-9,0,-1.2).fs=2;window.zz=PH.u('x02',7,2,-1.4);for(let i=0;i<16;i++)PH.u('heavy',-9+i%8*2.6,-15-(i/8|0)*3,1.57,1);View.resync();PH.cam(-1.57,.34,54,6)})()""")
    for i in range(16): await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
    await snap('f2')
    await g.ev("(()=>{const u=Sim.S.U.find(u=>u.k==='x00');Sim.S.shots.push({t:.01,id:u.id,w:u.w,p:[...u.p],dmg:1e6,sp:0,o:1,by:'tank'})})()")
    for i in range(28):
      await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
      if i==17: await snap('f3')
      if i==25: await snap('f4')
    await g.ev("PH.cam(-1.57,.8,150,0)"); await g.fr(3); await g.shot('f5',ui=True); Image.open('/tmp/ph/raw/f5.png').convert('RGB').save('/tmp/ph/f5.jpg')
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}S.B.forEach(b=>b.gone=true);PH.b('foundry',-8,4);PH.b('vehadv',6,6);const f=PH.b('ragna',20,2);f.fuse=S.t+15;PH.fl('helios',2,8,-1.57);const b=S.B.find(b=>b.k==='foundry');b.q=[{k:'x02',left:3,div:0}];View.resync();PH.cam(-1.57,.3,70,9)})()"""); await snap('f6')
    print(g.E); await g.b.close()
asyncio.run(main())
