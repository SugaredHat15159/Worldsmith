import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:1,model:1,ground:2,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,start='same',play=False,fog=False)
    await g.pg.evaluate("document.querySelector('[data-v=setup]').click()"); await g.pg.evaluate("(document.querySelector('[data-a=start2][data-v=same]')||{click(){}}).click()"); await g.pg.evaluate("document.querySelector('[data-a=start]').click()"); await g.pg.wait_for_timeout(500); await g.fr(4,250)
    await g.ev("(()=>{const z=Sim.S.T[0].spots[0];WS.go(z[0],z[1]);})()"); await g.fr(12,250); await g.shot('n0',ui=True)
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});Sim.S.T.forEach(t=>t.human=false);Sim.S.auto=1;const t0=Date.now();while(Sim.S.t<760&&Date.now()-t0<150000)Sim.step(.05);Sim.drain();WS.pause(true);View.resync();const h=Sim.S.T[0].home;WS.go(h,Sim.S.T[0].base);View.C.sys=false;View.C.want=View.C.dist=190})()"); await g.fr(8,250); await g.shot('n1',ui=True)
    await g.ev("(()=>{Sim.S.T[0].human=true;const u=Sim.S.U.find(u=>u.o===0&&Sim.builder(u));WS.__u([u.id]);View.C.want=View.C.dist=130})()"); await g.fr(4,250); await g.ev("document.querySelector('#cards [data-v=mine]').click()"); await g.pg.mouse.move(700,420); await g.fr(4,250); await g.shot('n2',ui=True)
    await g.ev("document.querySelector('#cards [data-v=power]').click()"); await g.pg.mouse.move(820,300); await g.fr(4,250); await g.shot('n3',ui=True)
    print(g.E)
    from PIL import Image
    s=Image.new('RGB',(2000,1500))
    for i in range(4): s.paste(Image.open(f'raw/n{i}.png' if 0 else f'/tmp/ph/raw/n{i}.png').convert('RGB').resize((1000,562)),(i%2*1000,i//2*563))
    s.paste(Image.open('/tmp/ph/raw/n1.png').convert('RGB').crop((1390,755,1600,870)).resize((680,372)),(0,1127)); s.paste(Image.open('/tmp/ph/raw/n1.png').convert('RGB').crop((600,250,1100,530)).resize((660,370)),(690,1127)); s.paste(Image.open('/tmp/ph/raw/n3.png').convert('RGB').crop((350,700,1050,900)).resize((640,183)),(1355,1127)); s.save('/tmp/ph/n.jpg',quality=90)
asyncio.run(main())
