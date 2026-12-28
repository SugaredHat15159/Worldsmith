import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    base="const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}PH.site(h,0,6);"
    await g.ev("(()=>{"+base+"PH.u('x01',0,0,-1.1);for(let i=0;i<24;i++)PH.u('bot',-8+i%12*1.4,-9-(i/12|0)*1.4,-1.57);View.resync();PH.cam(-1.57,.6,44,8)})()"); await g.shot('k0')
    await g.ev("(()=>{"+base+"PH.u('x01',0,-2,-1.3).fs=2;for(let i=0;i<14;i++)PH.u('heavy',-9+i%7*3,-13-(i/7|0)*3,1.57,1);View.resync();PH.cam(-1.57,.4,50,6)})()")
    for i in range(14): await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
    await g.shot('k1')
    await g.ev("(()=>{"+base+"PH.u('x01',0,0,-1.1);View.resync();PH.cam(-1.57,.9,120,0)})()"); await g.shot('k2')
    await g.ev("(()=>{const T=Sim.S.T[0];for(const gun of ['cannon','beam','rockets','flame'])for(const mod in Sim.PARTS.mod)for(const armour in Sim.PARTS.armour)Models.titan({body:'hover',gun,mod,armour},0);Object.assign(Sim.U.x01,{gun:'cannon'});T.titans[1]=Sim.design({name:'t',body:'hover',gun:'cannon',mod:'hangar',armour:'heavy'});"+base+"PH.u('x01',0,0,-1.1);View.resync();PH.cam(-1.57,.5,44,8)})()"); await g.shot('k3')
    print(g.E); await g.b.close()
  im=Image.new('RGB',(1840,1040))
  for i in range(4):
    a=Image.open(f'/tmp/ph/raw/k{i}.png').convert('RGB'); a.save(f'/tmp/ph/k{i}.jpg',quality=90); im.paste(a.resize((920,518)),((i%2)*920,i//2*520))
  im.save('/tmp/ph/k.jpg',quality=88)
asyncio.run(main())
