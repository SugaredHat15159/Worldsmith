import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False); L=[]
    for i,(d,az,el,dist,h) in enumerate([(-1.1,-1.57,.3,40,9),(-1.1,-1.57,.95,46,6),(1.9,-1.57,.45,42,8),(-1.57,-1.57,-.02,40,8)]):
      await g.ev(f"""(()=>{{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){{u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile)}}PH.site(h,0,6);PH.u('x01',0,0,{d});for(let i=0;i<24;i++)PH.u('bot',-8+i%12*1.4,-9-(i/12|0)*1.4,-1.57);View.resync();PH.cam({az},{el},{dist},{h})}})()"""); await g.shot(f'j{i}'); Image.open(f'/tmp/ph/raw/j{i}.png').convert('RGB').save(f'/tmp/ph/j{i}.jpg',quality=90)
    print(g.E, await g.ev("(()=>{const q=Models.titan(Sim.S.T[0].titans[1],0);q.computeBoundingBox();return JSON.stringify([q.boundingBox,q.attributes.position.count/3])})()")); await g.b.close()
  im=Image.new('RGB',(1840,1240))
  for i in range(4): im.paste(Image.open(f'/tmp/ph/j{i}.jpg').crop((200,60,1400,870)).resize((920,620)),((i%2)*920,i//2*620))
  im.save('/tmp/ph/j.jpg',quality=88)
asyncio.run(main())
