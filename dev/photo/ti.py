import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    s=await g.ev("""(()=>{const T=THREE,o={},m=(g,s)=>{g.computeBoundingBox();const b=g.boundingBox;return [(b.max.x-b.min.x)*s,(b.max.z-b.min.z)*s,b.max.y*s,b.min.y*s,g.attributes.position.count/3].map(x=>+x.toFixed(1))};Sim.S.T[0].titans.forEach((t,i)=>o[t.name]=m(Models.titan(t,0),View.sizeOf('x0'+i)));o.day=m(Models.ship('helios',0),2.1);const b=Models.bld('ragna',0);o.spike=m(b.g,2.3);o.dread=m(Models.unit('dread',0),1);return o})()"""); 
    for k,v in s.items(): print(k,v)
    W=sys.argv[1:] or ['0','1','2','3','4','all']
    for i in W:
      if i=='all':
        await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U.length=0;PH.site(h,0,6);PH.u('x00',-14,2,-1.57);PH.u('x03',0,4,-1.57);PH.u('x01',14,2,-1.57);PH.u('x02',4,14,-1.57);PH.b('factory',-24,8);PH.b('ragna',20,14);PH.fl('helios',-8,16,-1.57);for(let i=0;i<60;i++)PH.u('bot',-13+i%20*1.4,-9-(i/20|0)*1.4,-1.57);for(let i=0;i<10;i++)PH.u('tank',-12+i*2.6,-14,-1.57);View.resync();PH.cam(-1.57,.4,80,9)})()""")
      else:
        await g.ev(f"""(()=>{{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U.length=0;PH.site(h,0,6);PH.u('x0{i}',0,0,-1.1);for(let i=0;i<24;i++)PH.u('bot',-8+i%12*1.4,-9-(i/12|0)*1.4,-1.57);View.resync();PH.cam(-1.57,.3,46,8)}})()""")
      await g.shot('t'+i); Image.open(f'/tmp/ph/raw/t{i}.png').convert('RGB').save(f'/tmp/ph/t{i}.jpg',quality=88)
    print(g.E); await g.b.close()
asyncio.run(main())
