import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
OK=[];BAD=[]
def ck(n,v,x=''):
  (OK if v else BAD).append(n); print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:0,model:1,ground:0,fx:.4,deco:.3,sky:1,bloom:0,anim:1}").open(p,seed=18,play=True,fog=False); m=g.pg.mouse; k=g.pg.keyboard
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);for(const T of S.T){T.res.metal=900;}PH.site(h,0,4);PH.b('factory',-9,0);PH.b('vehadv',-3,0);PH.b('port',4,0);PH.b('power',9,5);const b=PH.b('power',2,8,0,false);b.prog=.1;for(let i=0;i<8;i++)PH.u('tank',-6+i*1.5,-9);PH.u('fabcar',-3,5);PH.u('fabcar2',0,5);PH.fl('ofab',6,6);PH.fl('corsair',-8,4);PH.fl('corsair',-8,7);View.resync();window.cards=()=>[...document.querySelectorAll('#cards .grp.on .cell, #cards .grp:not(:has(button.gl)) .cell, #cards .grp .cell')].map(e=>e.dataset.v);window.tabs=()=>[...document.querySelectorAll('#cards .gl[data-v]')].map(e=>e.dataset.v);window.ids=k=>Sim.S.U.filter(u=>u.o===0&&u.k===k).map(u=>u.id)})()")
    step="for(let i=0;i<%d;i++){Sim.step(.05)}Sim.drain()"
    async def allc():
      o=[]
      for t in await g.ev("tabs()"):
        await g.pg.evaluate(f"document.querySelector('#cards .gl[data-v={t}]').click()"); await g.fr(1,250); o+=await g.ev("cards()")
      return o
    async def drag(a,b,button='left',mod=None,pts=None):
      if mod: await k.down(mod)
      await m.move(*a); await g.fr(1); await m.down(button=button); 
      for q in (pts or [((a[0]*(4-i)+b[0]*i)/4,(a[1]*(4-i)+b[1]*i)/4) for i in range(1,5)]): await m.move(*q); await g.fr(1)
      return
    async def drop(button='left',mod=None): await m.up(button=button); await g.fr(1,250); 
    # menus
    for u,want in [('cmdr',None),('fabcar','vehadv'),('fabcar2','howie')]:
      await g.ev(f"WS.__u(ids('{u}'))"); await g.fr(2,250); c=await allc(); leg=await g.ev(f"Sim.builds('{u}')"); ck('menu '+u,all(x in leg for x in c) and (want is None or want in c) and 'yard' not in c,len(c)); 
      if u=='cmdr': ck('commander has no Tier 2',not any([await g.ev(f"!!Sim.BRANCHOF['{x}']") for x in c]))
    await g.ev("WS.__u(ids('fabcar'))"); await g.pg.evaluate("document.querySelector('#cards .gl[data-v=fac]').click()"); await g.fr(1,250); await g.shot('d1',ui=True)
    ck('one line says what Tier 2 needs','Tier 2 needs' in await g.ev("document.querySelector('#gate').textContent"),await g.ev("document.querySelector('#gate').textContent"))
    await g.ev("WS.__u(ids('tank'))"); await g.fr(2,250); ck('tanks hide the build panel',await g.ev("document.querySelector('#cmd').hidden"))
    await g.ev("WS.__u([])"); await g.fr(2,250); await k.press('v'); await g.fr(1,250); ck('V picks a factory',await g.ev("document.querySelector('#ctx h2').textContent"),await g.ev("cards().join()"))
    await k.press('1'); await g.fr(1,250); ck('key 1 queues',await g.ev("Sim.S.B.some(b=>b.o===0&&b.q&&b.q.length===1)"))
    await g.pg.evaluate("document.querySelectorAll('#cards .cell')[1].dispatchEvent(new MouseEvent('click',{bubbles:true,shiftKey:true}))"); await g.fr(1,250); ck('shift adds five',await g.ev("Sim.S.B.some(b=>b.o===0&&b.q&&b.q.length===6)"))
    await g.pg.evaluate("document.querySelectorAll('#cards .cell')[1].dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true}))"); await g.fr(1,250); ck('right-click removes',await g.ev("Sim.S.B.some(b=>b.o===0&&b.q&&b.q.length===5)"))
    # patrol from the factory
    await g.ev("PH.cam(-1.57,1.2,46)"); await g.fr(2); await k.press('p'); await g.fr(1); await drag((600,300),(760,420)); await drop(); ck('factory patrol',await g.ev("Sim.S.B.some(b=>b.so&&b.so.pts&&b.so.pts.length>2)"),await g.ev("JSON.stringify(Sim.S.B.map(b=>b.so).filter(Boolean))"))
    # spread
    await g.ev("WS.__u(ids('tank'))"); await g.fr(1); await drag((500,560),(1000,560),'right'); await g.shot('d2',ui=True,frames=1); await drop('right'); ck('right-drag spreads',await g.ev("new Set(Sim.S.U.filter(u=>u.k==='tank').map(u=>u.ord&&u.ord.tile)).size>=5"),await g.ev("JSON.stringify(Sim.S.U.filter(u=>u.k==='tank').map(u=>u.ord&&u.ord.tile))"))
    # patrol area and route
    await k.press('p'); await drag((700,300),(800,420)); await g.shot('d3',ui=True,frames=1); await drop(); ck('patrol area',await g.ev("Sim.S.U.some(u=>u.k==='tank'&&u.pat&&u.pat.loop&&u.pat.pts.length>2)"),await g.ev("JSON.stringify(Sim.S.U.filter(u=>u.k==='tank').map(u=>u.pat&&u.pat.off))"))
    await k.press('p'); await drag((400,300),(1000,320),mod='Shift',pts=[(500,280),(600,300),(700,360),(800,380),(900,340),(1000,320)]); await drop(); await k.up('Shift'); ck('patrol route by shift-drag',await g.ev("Sim.S.U.some(u=>u.k==='tank'&&u.pat&&u.pat.pts.length>=3&&!u.pat.loop)"),await g.ev("JSON.stringify(Sim.S.U.find(u=>u.k==='tank').pat)"))
    # circle help
    await g.ev("WS.__u(ids('fabcar'))"); await k.press('i'); await drag((800,450),(1100,450)); await drop(); ck('circle assists',await g.ev("Sim.S.U.find(u=>u.k==='fabcar').cq.length>0"))
    # line of turrets with a bill
    await g.pg.evaluate("document.querySelector('#cards .gl[data-v=def]').click()"); await g.fr(1,250); n=await g.ev("Sim.S.B.length"); await k.press('1'); await g.fr(1,250); await drag((420,640),(900,660)); await g.shot('d4',ui=True,frames=1); await drop(); ck('line of blueprints',await g.ev("Sim.S.B.length")>n+2,await g.ev("Sim.S.B.length")-n); await k.press('Escape')
    # orbit
    await g.ev("WS.__f(Sim.S.F.filter(f=>f.k==='ofab').map(f=>f.id));PH.cam(-1.2,.9,60,10)"); await g.fr(2,250); ck('orbital menu',await g.ev("cards().includes('yard')"),await g.ev("cards().join()")); await g.pg.evaluate("document.querySelector('#cards [data-v=yard]').click()"); await g.fr(1); await m.move(700,400); await g.fr(2); await g.shot('d5',ui=True,frames=1); n=await g.ev("Sim.S.B.length"); await drag((640,400),(1050,420)); await g.shot('d6',ui=True,frames=1); await drop(); ck('yards placed in orbit',await g.ev("Sim.S.B.filter(b=>b.k==='yard').length")>=2,await g.ev("Sim.S.B.filter(b=>b.k==='yard').length")); await k.press('Escape')
    await g.ev("WS.__f(Sim.S.F.filter(f=>f.k==='corsair').map(f=>f.id))"); await k.press('p'); await drag((640,300),(900,420)); await drop(); ck('orbital patrol area',await g.ev("Sim.S.F.some(f=>f.k==='corsair'&&f.rt&&f.rt.l.length===6)"))
    await drag((500,500),(900,500),'right'); await drop('right'); ck('ships spread',await g.ev("Sim.S.F.filter(f=>f.k==='corsair').every(f=>f.ord)"))
    # run it
    await g.ev("for(let i=0;i<60*20;i++){Sim.S.T[0].res.metal=900;Sim.S.T[0].res.energy=1900;Sim.step(.05)}Sim.drain()"); await g.fr(2,250); ck('yard gets built',await g.ev("Sim.S.B.some(b=>b.k==='yard'&&b.prog>0)"),await g.ev("JSON.stringify(Sim.S.B.filter(b=>b.k==='yard').map(b=>b.prog))"))
    await g.ev("PH.cam(-1.2,.5,40,14)"); await m.move(760,420); await g.fr(2,250); await g.shot('d7',ui=True)
    await k.press('F2'); await g.fr(1); ck('F2 hides everything',await g.ev("getComputedStyle(document.querySelector('#top')).visibility==='hidden'")); await k.press('F2'); await g.fr(1); ck('F2 brings it back',await g.ev("getComputedStyle(document.querySelector('#top')).visibility==='visible'"))
    await k.press('f'); await g.fr(1); await k.press('Shift+F2'); await g.fr(1)
    await g.pg.click('#mini',position={'x':60,'y':40}); await g.fr(4,250); print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in ['d1','d2','d3','d4','d5','d6','d7']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=80)
asyncio.run(main())
