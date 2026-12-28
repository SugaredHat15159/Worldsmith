import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    base="const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}S.F=(S.F||[]).filter(f=>f.k!=='helios');PH.site(h,0,6);"
    await g.ev("(()=>{"+base+"window.ff=PH.fl('helios',0,2,-1.2);PH.b('gate',-12,2);PH.b('factory',12,4);for(let i=0;i<40;i++)PH.u('bot',-10+i%20*1.1,-6-(i/20|0)*1.3,-1.57);View.resync()})()")
    for i,c in enumerate(['-1.57,.3,42,19','-1.57,.95,46,18','-.5,-.08,42,20']):
      await g.ev(f"PH.cam({c})"); await g.shot(f'd{i}'); Image.open(f'/tmp/ph/raw/d{i}.png').convert('RGB').save(f'/tmp/ph/daystar-{i+1}.jpg',quality=90)
    await g.ev("PH.cam(1.9,.5,46,19)"); await g.shot('d3'); Image.open('/tmp/ph/raw/d3.png').convert('RGB').save('/tmp/ph/daystar-4.jpg',quality=90)
    await g.ev("(()=>{for(let i=0;i<16;i++)PH.u('heavy',-9+i%8*2.6,-3-(i/8|0)*3,1.57,1);PH.cam(-1.57,.35,62,12)})()")
    for i in range(24): await g.ev("Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)"); await g.fr(1,100)
    await g.shot('d4'); Image.open('/tmp/ph/raw/d4.png').convert('RGB').save('/tmp/ph/daystar-5.jpg',quality=90)
    print(g.E); await g.b.close()
  im=Image.new('RGB',(1840,1554))
  for i in range(5): im.paste(Image.open(f'/tmp/ph/daystar-{i+1}.jpg').resize((920,518)),((i%2)*920,i//2*518))
  im.save('/tmp/ph/day.jpg')
asyncio.run(main())
