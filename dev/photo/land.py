import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,6);const a=Sim.cmdr(0),b=Sim.cmdr(1);a.p=PH.p(-4,0);b.p=PH.p(5,1);for(const u of [a,b]){u.tile=Sim.tileAt(h,u.p,u.tile);PH.dir(u,-1.3)};S.T[0].look=Sim.outfit({frame:'lancer',head:'visor',back:'colours',finish:'black',trim:'orange',light:'amber',emblem:'crown'});for(let i=0;i<8;i++)PH.u(i%3?'bot':'tank',-8+i*2,-6-i%2,-1.4,i>3?1:0);View.reset();PH.open(9);WS.enter&&0;PH.cam(-1.57,.42,20,2)})()"""); await g.fr(4)
    await g.shot('l0',ui=True)
    for i,k in enumerate(['fire','beam','storm','smoke']):
      await g.ev("(()=>{Sim.S.T[0].look.drop='%s';View.event({k:'slam',w:Sim.S.T[0].home,p:[...Sim.cmdr(0).p],o:0})})()"%k); await g.fr(3,80); await g.shot(f'l{i+1}'); await g.fr(40,100)
    print(await g.ev("!!document.getElementById('pow')"),g.E)
    # Q W E R do nothing
    a=await g.ev("JSON.stringify([Sim.S.shots.length,Sim.S.U.map(u=>u.ord)])")
    for k in 'qwer': await g.pg.keyboard.press(k); await g.fr(1)
    print('keys idle',a==await g.ev("JSON.stringify([Sim.S.shots.length,Sim.S.U.map(u=>u.ord)])"),g.E); await g.b.close()
  im=Image.new('RGB',(1600,1800)); im.paste(Image.open('/tmp/ph/raw/l0.png').convert('RGB'),(0,0))
  for i in range(4): im.paste(Image.open(f'/tmp/ph/raw/l{i+1}.png').convert('RGB').resize((800,450)),((i%2)*800,900+i//2*450))
  im.save('/tmp/ph/land.jpg',quality=88)
asyncio.run(main())
