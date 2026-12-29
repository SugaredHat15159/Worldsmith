import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,9);window.HM=h;PH.b('factory',-14,2);PH.b('botadv',-12,10);PH.b('power',14,-4);PH.b('power',18,-1);const ids=[];for(let i=0;i<6;i++){const u=PH.u('mender2',-6+i*2.4,-6,1.57);ids.push(u.id)}Sim.S.T[0].res.metal=1000;const t=Sim.tileAt(h,PH.p(0,3));window.PE=Sim.exec(0,{a:'place',w:h,tile:t,p:PH.p(0,3),k:'goliath',ids});for(let i=0;i<200;i++){S.T[0].res.metal=900;S.T[0].res.energy=0;Sim.step(.05)}Sim.drain();View.resync();window.CAM=null;View.focus(h,t,60);View.C.sys=false;View.C.want=View.C.dist=62;WS.__u([Sim.cmdr(0).id])})()"); print(await g.ev("PE"))
    await g.fr(8,250); await g.shot('x0',ui=True)
    r=await g.ev("(()=>{const q=document.querySelector('.eff').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]})()"); await g.pg.mouse.move(*r); await g.fr(3,250); await g.shot('x1',ui=True); print(await g.ev("document.querySelector('#spd').textContent+' // '+document.querySelector('#why').textContent"))
    q=await g.ev("(()=>{const b=Sim.S.B.find(b=>b.k==='goliath'),p=View.project(View.wb(b,.3));return [p.x,p.y]})()"); await g.pg.mouse.move(q[0],q[1]); await g.fr(2,250); await g.pg.mouse.move(q[0]+3,q[1]+2); await g.fr(2,250); await g.shot('x2',ui=True); print('cur',await g.ev("document.querySelector('#cur').hidden+' '+document.querySelector('#cur').textContent"))
    await g.ev("document.querySelector('[data-a=free]').click()"); await g.ev("(()=>{for(let i=0;i<60;i++){Sim.S.T[0].res.metal=900;Sim.step(.05)}Sim.drain()})()"); await g.fr(3,250); print(await g.ev("document.querySelector('#why').textContent+' | '+document.querySelector('#feed').textContent"))
    # battle, with hits
    await g.ev("(()=>{PH.clear();for(const u of Sim.S.U)if(u.k==='cmdr')u.st=1e9;WS.__u([]);PH.site(HM,0,9);for(let i=0;i<30;i++){PH.u(i%6==5?'heavy':'tank',-10+i%10*2.2,-7-(i/10|0)*2.4,1.57,0);PH.u(i%6==5?'heavy':'tank',-10+i%10*2.2,6+(i/10|0)*2.4,-1.57,1)}PH.u('x00',14,-8,1.57,0);View.resync();View.C.want=View.C.dist=46})()"); await g.fr(4)
    for i in range(18): await g.ev("(()=>{Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,50)
    await g.shot('x3',ui=True,frames=0)
    print(g.E)
    from PIL import Image
    s=Image.new('RGB',(2000,1126))
    for i in range(4): s.paste(Image.open(f'/tmp/ph/raw/x{i}.png').convert('RGB').resize((1000,562)),(i%2*1000,i//2*563))
    s.save('/tmp/ph/x.jpg',quality=90)
asyncio.run(main())
