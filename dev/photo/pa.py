import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:0,model:1,ground:0,fx:.4,deco:.3,sky:1,bloom:0,anim:1}").open(p,seed=18,play=True,fog=False); m=g.pg.mouse; k=g.pg.keyboard
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);for(const T of S.T){T.res.metal=900;}PH.site(h,0,5);window.HS=h;for(let i=0;i<5;i++)PH.u('tank',-8+i*3,-4);for(let i=0;i<4;i++)PH.u('bot',-6+i*3,1);PH.u('mender',-6,6);PH.u('mender',2,6);PH.u('mender',-2,8);const c=Sim.cmdr(0);c.p=PH.p(7,4);c.tile=Sim.tileAt(c.w,c.p,c.tile);c.post=c.tile;const f=PH.b('factory',-14,4);window.TI=PH.u(Object.keys(Sim.U).find(k=>Sim.U[k].titan),18,2).id;const L=PH.fl('lander',4,-10);L.up=0;PH.fl('corsair',-12,-10).up=0;const q=PH.b('ucannon',14,-8);window.UC=q.id;q.sh=Array.from({length:6},()=>({k:'tank',hp:50,sup:100,div:0}));for(const u of S.U)u.cd=99;View.resync();
      window.at=id=>{const u=Sim.unit(id),q=u?View.unitScreen(u):View.shipScreen(S.F.find(f=>f.id===id));return [q.x,q.y]};window.of=k=>S.U.filter(u=>u.o===0&&u.k===k).map(u=>u.id);window.SEL=()=>WS.picked;window.kinds=()=>{const n={};for(const i of SEL().sel){const u=Sim.unit(i);n[u.k]=(n[u.k]||0)+1}return JSON.stringify(n)};PH.cam(-1.57,1.15,52)})()""")
    await g.fr(4,120)
    async def clk(q,mods=(),button='left',n=1):
      for x in mods: await k.down(x)
      await m.move(*q); await g.fr(1,40)
      for i in range(n): await m.down(button=button); await m.up(button=button)
      for x in mods: await k.up(x)
      await g.fr(1,120)
    async def wait(ms=400): await g.pg.wait_for_timeout(ms)
    K=lambda: g.ev("kinds()")
    T=await g.ev("of('tank').map(at)"); Bt=await g.ev("of('bot').map(at)")
    await clk(T[0]); ck('click takes one',await K()=='{"tank":1}',await K()); await wait()
    await clk(T[1],['Shift']); await wait(); await clk(Bt[0],['Shift']); ck('Shift adds',await K()=='{"tank":2,"bot":1}',await K()); await wait()
    await clk(T[1],['Shift']); ck('Shift again keeps it',await K()=='{"tank":2,"bot":1}'); await wait()
    await clk(T[1],['Alt']); ck('Alt takes out',await K()=='{"tank":1,"bot":1}',await K()); await wait()
    await clk(T[2],['Control']); ck('Ctrl takes the kind',await K()=='{"tank":5}',await K()); await wait()
    await clk(Bt[1],['Control','Shift']); ck('Ctrl+Shift adds the kind',await K()=='{"tank":5,"bot":4}',await K()); await wait()
    await clk(Bt[1],n=2); ck('double click takes the kind',await K()=='{"bot":4}',await K()); await wait()
    await clk(Bt[0]); await clk(T[0]); ck('two quick clicks on different kinds is not a double click',await K()=='{"tank":1}',await K()); await wait()
    await clk((60,450),['Shift']); ck('Shift on empty ground keeps the selection',await K()=='{"tank":1}')
    async def drag(a,b,mods=(),up=True):
      for x in mods: await k.down(x)
      await m.move(*a); await m.down()
      for i in range(1,6): await m.move(a[0]+(b[0]-a[0])*i/5,a[1]+(b[1]-a[1])*i/5); await g.fr(1,40)
      if up: await m.up()
      for x in mods: await k.up(x)
      await g.fr(1,120)
    box=lambda: g.ev("WS.dragging")
    al=await g.ev("[...of('tank'),...of('bot'),...of('mender'),...of('cmdr')].map(at)"); a=(min(q[0] for q in al)-20,min(q[1] for q in al)-20); b=(max(q[0] for q in al)+20,max(q[1] for q in al)+20)
    await drag(a,b,up=False); ck('box is live',await box()); await g.shot('pa1',ui=True,frames=1); await m.up(); await g.fr(1,100); s=await K(); ck('box takes fighters and builders, not the Commander','cmdr' not in s and '"tank":5' in s and '"mender":3' in s,s); ck('box is gone',not await box())
    await drag(b,a,['Alt']); ck('Alt box takes the Commander, dragged backwards','cmdr' in await K(),await K())
    c=al[-1]; await drag((c[0]-25,c[1]-25),(c[0]+25,c[1]+25)); ck('box round the Commander alone takes it',await K()=='{"cmdr":1}',await K())
    mb=await g.ev("of('mender').map(at)"); await drag((mb[0][0]-14,mb[0][1]-14),(mb[0][0]+14,mb[0][1]+14),['Shift']); ck('Shift box adds',await K()=='{"mender":1,"cmdr":1}' or await K()=='{"cmdr":1,"mender":1}',await K())
    # broken drags
    for name,js in [('Escape',None),('window loses focus',"window.dispatchEvent(new Event('blur'))"),('pointercancel',"document.querySelector('#gl').dispatchEvent(new PointerEvent('pointercancel',{pointerId:1}))"),('lost capture',"document.querySelector('#gl').releasePointerCapture(1)")]:
      was=await K(); await drag(a,b,up=False)
      if js: await g.pg.evaluate(js)
      else: await k.press('Escape')
      await m.move(500,500); await g.fr(1,60); ck('drag ended by '+name+' leaves nothing',not await box() and await K()==was,await K()); await m.up(); await g.fr(1,60); ck('  and the late mouseup does nothing',await K()==was)
    await wait(); await clk(T[0]); await drag(a,b); ck('next box works',' "'.strip() in await K() and '"tank":5' in await K())
    await drag((800,300),(800,896),up=False); await m.move(800,1200); await m.move(1700,1200); await m.up(); await g.fr(1); ck('box let go outside the window ends',not await box())
    # orders
    await wait(); await clk(T[2],['Control']); await k.press('m'); await g.fr(1); await clk((500,640)); ck('M moves',await g.ev("of('tank').every(i=>{const o=Sim.unit(i).ord;return o&&o.run&&!o.am})"),await g.ev("JSON.stringify(Sim.unit(of('tank')[0]).ord)"))
    await k.press('a'); await g.fr(1); await clk((520,600)); ck('A attack-moves',await g.ev("of('tank').every(i=>Sim.unit(i).ord&&Sim.unit(i).ord.am)")); await k.press('s'); await g.fr(1); ck('S stops',await g.ev("of('tank').every(i=>!Sim.unit(i).ord)"))
    t=await g.ev("SEL().sel.map(i=>Sim.unit(i).ms)"); ck('idle units hold position by default',set(t)=={1},t); await k.press('j'); await g.fr(1); ck('J changes it',set(await g.ev("SEL().sel.map(i=>Sim.unit(i).ms)"))=={2}); await k.press('h'); await g.fr(1); ck('H fire orders',set(await g.ev("SEL().sel.map(i=>Sim.unit(i).fs)"))=={1})
    await k.press('Control+3'); await k.press('Escape'); await g.fr(1); ck('Escape clears',await K()=='{}'); await k.press('3'); await g.fr(1); ck('3 recalls group 3',await K()=='{"tank":5}',await K())
    await g.pg.evaluate("document.querySelector('#ctx .pick,#ctx')"); 
    # one builder, one job
    await wait(); mb=await g.ev("of('mender').map(at)"); await clk(mb[0]); ck('one builder',await K()=='{"mender":1}'); await k.press('1'); await g.fr(1,120); n=await g.ev("Sim.S.B.length"); print('mode',await g.ev("WS.mode&&WS.mode.b"))
    for q in [(420,560),(450,500),(520,680),(900,700),(1000,640)]:
      await clk(q)
      if await g.ev("Sim.S.B.length")>n: break
    ck('placed',await g.ev("Sim.S.B.length")>n); ck('only that one goes',await g.ev("of('mender').filter(i=>(Sim.unit(i).jobs||[]).length).length")==1 and await g.ev("!(Sim.cmdr(0).jobs||[]).length")); await k.press('Escape'); await k.press('Escape')
    await k.press('f'); await g.fr(1); ck('F idle Fabricator',await K()=='{"mender":1}'); await k.press('Alt+c'); await g.fr(1); ck('Alt+C Commander',await K()=='{"cmdr":1}')
    await g.ev("PH.cam(-1.57,1.15,60)"); await g.fr(2,120)
    # dropship
    await g.ev("WS.__f(Sim.S.F.filter(f=>f.k==='lander').map(f=>f.id))"); tp=await g.ev("at(TI)"); await m.move(*tp); await g.fr(2,60); await m.move(tp[0]+1,tp[1]); await g.fr(1); ck('Titan: the pointer says why',"heavy" in (await g.ev("document.querySelector('#cur').textContent")),await g.ev("document.querySelector('#cur').textContent")); await g.shot('pa2',ui=True,frames=1)
    await clk(tp,button='right'); ck('Titan is not picked up',await g.ev("!Sim.S.F.find(f=>f.k==='lander').get"))
    q=await g.ev("at(of('bot')[0])"); await clk(q,button='right'); ck('right-click fetches one',await g.ev("!!Sim.S.F.find(f=>f.k==='lander').get"))
    await g.ev("for(let i=0;i<400;i++)Sim.step(.05)"); await g.fr(2,120); ck('on board',await g.ev("(Sim.S.F.find(f=>f.k==='lander').cargo||{}).k==='bot'")); await g.shot('pa3',ui=True,frames=2)
    await k.press('u'); await g.fr(1); await clk((620,560)); ck('U and click sets it down',await g.ev("!!Sim.S.F.find(f=>f.k==='lander').put")); await g.ev("for(let i=0;i<600;i++)Sim.step(.05)"); await g.fr(2,120); ck('set down',await g.ev("!Sim.S.F.find(f=>f.k==='lander').cargo&&of('bot').length===4"))
    # cannon
    await g.ev("WS.__b(UC)"); await g.fr(2,150); await g.shot('pa4',ui=True,frames=1); txt=await g.ev("document.querySelector('#hud').textContent"); ck('cannon panel','Fire 6 of 16' in txt); ck('cannon builds vehicles and bots',await g.ev("document.querySelectorAll('#cards .cell').length")>6)
    await g.pg.evaluate("document.querySelector('[data-a=volley]').click()"); await g.fr(1); await clk((560,600)); ck('fired',await g.ev("Sim.S.pods.length")==6)
    # camera
    d=await g.ev("Sim.S.W.map(w=>w.id).length"); await k.press('Control+Shift+Digit2'); w0=await g.ev("View.C.w"); await k.press(','); await g.fr(2); w1=await g.ev("View.C.w"); ck('comma goes to the next planet',w1!=w0 or d<2,(w0,w1)); await k.press('Backspace'); await g.fr(2); ck('Backspace goes back',await g.ev("View.C.w")==w0); await k.press(','); await g.fr(1); await k.press('Alt+Digit2'); await g.fr(1); ck('Alt+2 returns to the kept view',await g.ev("View.C.w")==w0)
    await k.press('Tab'); await g.fr(1); ck('Tab shows the system',await g.ev("View.C.sys")); await k.press('Tab'); await g.fr(1)
    await g.ev("WS.__u(of('tank').slice(0,2))"); n=await g.ev("Sim.S.U.length"); await k.press('Delete'); await g.fr(1); ck('Delete asks first',await g.ev("Sim.S.U.length")==n); await k.press('Delete'); await g.ev("Sim.step(.05)"); ck('then destroys',await g.ev("Sim.S.U.filter(u=>!u.gone).length")==n-2)
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in ['pa1','pa2','pa3','pa4']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=80)
asyncio.run(main())
