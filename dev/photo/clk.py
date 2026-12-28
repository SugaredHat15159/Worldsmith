import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False); m=g.pg.mouse
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);S.U=S.U.filter(u=>u.k==='cmdr');for(const u of S.U){u.p=u.p.map(v=>-v);u.tile=Sim.tileAt(h,u.p,u.tile);u.st=1e9}
      const o=S.W.find(w=>w.id!==h&&!w.dead&&w.kind!=='gas'&&w.main.length>40);window.OW=o.id;window.H=h;const t=o.main.find(t=>!o.occ[t]&&!o.ore[t]);window.GG=Sim.addB(0,o.id,t,'gate',true);
      PH.site(h,0,6);window.A=PH.b('gate',-9,0);window.B2=PH.b('gate',9,2);window.L=[];for(let i=0;i<8;i++)L.push(PH.u(i%3?'bot':'tank',-9+i%4*2,-9-(i/4|0)*2.4,1.57));window.TT=PH.u('x00',24,-4,1.57);View.resync();PH.cam(-1.57,.75,36,1);
      window.at=(x)=>{const q=x.p?View.shipScreen(x)||View.unitScreen(x):View.project(View.wb(x,3.4));return [q.x,q.y]};window.panel=()=>document.querySelector('#hud').innerText.split('\\n').filter(l=>/link|Link|Open|energy|portal/i.test(l)).slice(0,9)})()"""); await g.fr(4)
    async def go(n):
      for i in range(n): await g.ev("(()=>{Object.assign(Sim.S.T[0].res,{metal:1000,energy:2000});Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,100)
    async def clk(js,b='left'):
      x,y=await g.ev(f"at({js})"); await m.move(x,y); await g.fr(1); await m.click(x,y,button=b); await g.fr(3)
    links="JSON.stringify(Sim.S.links||[])"
    await clk('A'); print('click A:',await g.ev('panel()'),await g.ev(links)); await g.shot('c0',ui=True)
    await clk('B2'); print('click B:',await g.ev('panel()'),await g.ev(links))
    await go(20); await g.shot('c1',ui=True); await go(34); print(await g.ev(links),await g.ev('panel()'))
    await g.ev("WS.__u(L.map(u=>u.id).concat(TT.id))"); await g.fr(2); await clk('A','right'); await go(16); await g.shot('c2',ui=True); await go(60); await g.shot('c3',ui=True)
    print('moved',await g.ev("[L.map(u=>Sim.dist(H,u.p,Sim.bpos(B2))|0),TT.w===H]"))
    # across planets: unlink, click A, go to the other planet, click its gate
    await clk('B2'); 
    await g.ev("document.querySelector('[data-a=unlink]').click()"); await g.fr(2); print('unlinked',await g.ev(links),await g.ev('panel()'))
    await clk('A'); await g.ev("(()=>{window.CAM=null;document.querySelector('[data-a=go][data-v=\"'+OW+'\"]').click()})()"); await g.fr(12); print('other planet:',await g.ev('panel()'),await g.ev('View.C.w===OW'))
    await g.ev("PH.at(OW,GG.tile)"); await g.ev("PH.cam(-1.57,.6,26,1)"); await g.fr(4); await clk('GG'); print('linked across:',await g.ev(links),await g.ev('[A.id,GG.id]')); await go(60); await g.shot('c4',ui=True); print(await g.ev('panel()'))
    print(g.E); await g.b.close()
  im=Image.new('RGB',(1840,1554))
  for i in range(5): im.paste(Image.open(f'/tmp/ph/raw/c{i}.png').convert('RGB').resize((920,518)),((i%2)*920,i//2*518))
  im.save('/tmp/ph/c.jpg',quality=88)
asyncio.run(main())
