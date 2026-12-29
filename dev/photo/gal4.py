import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
def sv(n): Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/gal/{n}.jpg',quality=88)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1.2,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("window.HM=Sim.S.T[0].home;window.away=()=>{for(const u of Sim.S.U)if(u.k==='cmdr')u.st=1e9};window.fresh=(sea,skip)=>{PH.clear();for(const T of Sim.S.T)Object.assign(T.res,{metal:1000,energy:2000});WS.__u([]);away();PH.site(HM,sea,skip)}")
    async def run(n):
      for i in range(n): await g.ev("(()=>{for(const T of Sim.S.T)Object.assign(T.res,{metal:1000,energy:2000});Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,100)
    async def s(n,ui=False): await g.shot(n,ui=ui,frames=0); sv(n)
    async def scene(js,n,name,ui=False):
      try: await g.ev(js); await g.ev("View.resync()"); await g.fr(4); await run(n); await s(name,ui)
      except Exception as e: print(name,'FAIL',str(e)[:300])
    army="for(let i=0;i<36;i++){PH.u(i%9==8?'heavy':i%3==0?'tank':'bot',-10+i%12*1.8,-9-(i/12|0)*2.2,1.57,0);PH.u(i%9==8?'heavy':i%3==0?'tank':'bot',-10+i%12*1.8,9+(i/12|0)*2.2,-1.57,1)}"
    army="for(let i=0;i<48;i++){PH.u(i%8==7?'heavy':i%3==0?'tank':'bot',-12+i%16*1.6,-8-(i/16|0)*2,1.57,0);PH.u(i%8==7?'heavy':i%3==0?'tank':'bot',-12+i%16*1.6,8+(i/16|0)*2,-1.57,1)}[['factory',-14,-18],['vehadv',-5,-19],['botfac',4,-18],['botadv',12,-19]].forEach(q=>PH.b(...q));PH.u('x00',18,-10,1.57,0);PH.u('x11',2,14,-1.57,1);"
    await scene("fresh(0,9);"+army+"PH.cam(-1.35,.42,46,3)",16,'new-1-battle')
    await scene("fresh(0,9);for(let i=0;i<10;i++)PH.b(['power','factory','vehadv','turret','botfac'][i%5],-17+i%5*8.5,-5+(i/5|0)*10,1);View.event({k:'nuke',w:HM,tile:PH.s.t});PH.cam(.9,.2,85,12)",16,'new-2-nuke')
    await g.ev("window.CAM=null"); await g.b.close()
asyncio.run(main())
