import asyncio
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.8,shadow:1,model:1,ground:2,fx:.8,deco:.6,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:500])); pg.on('console',lambda m:E.append(m.text[:400]) if m.type=='error' and 'ERR_' not in m.text else None)
    shot=lambda n:pg.screenshot(path=f'/tmp/w/{n}.jpg',type='jpeg',quality=85,timeout=90000); ev=pg.evaluate; W=pg.wait_for_timeout
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await W(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await W(1200)
    await ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);})()"); await W(900)
    # base with silo, well, a site with several builders
    await ev("""(()=>{const S=Sim.S,h=S.T[0].home,g=Sim.geo(S.W[h].f),P=g.P;window.H=h;const spots=S.W[h].main.filter(t=>!Sim.canPlace(0,h,t,'factory')).sort((a,b)=>Sim.dist(h,P[a],P[S.T[0].base])-Sim.dist(h,P[b],P[S.T[0].base]));window.SP=spots;const ks=['power','power','power','power','lab','silo','well'];ks.forEach((k,i)=>Sim.addB(0,h,spots[i*2],k,true));window.WELL=S.B.find(b=>b.k==='well');WELL.chg=1;S.T[0].res.metal=900;S.T[0].res.energy=1500;const f=[0,1,2,3].map(()=>Sim.addU(0,'fabcar2',h,spots[17]));f.forEach(u=>u.auto=0);window.F0=f.map(u=>u.id);Net.send({a:'place',w:h,tile:spots[16],k:'howie',ids:F0});WS.sel(F0)})()""")
    await W(600); await pg.keyboard.press('Control+1'); await pg.keyboard.press('Escape'); await W(300); await ev("WS.go(H,SP[16]);View.C.want=View.C.dist=40"); await W(5000); await shot('e0')
    await pg.keyboard.press('Shift+Digit1'); await W(400); print('group',await ev("document.querySelector('#hud').innerText.includes('4')"), 'arm', await ev("Net.send({a:'arm'})"))
    await ev("WS.act('tab','weap')"); await W(1500); await shot('e1')
    print('silo',await ev("Sim.S.B.find(b=>b.k==='silo').ug"))
    # gravity well over enemy tanks
    await ev("""(()=>{const S=Sim.S,P=Sim.geo(S.W[H].f).P;const at=SP[40];window.AT=at;[...Sim.ring(H,at,4).keys()].filter(t=>S.W[H].main.includes(t)).slice(0,26).forEach(t=>{const u=Sim.addU(1,'tank',H,t);u.auto=0;u.st=0});WS.go(H,at);View.C.want=View.C.dist=62;Net.send({a:'super',k:'well',w:H,tile:at})})()"""); 
    for i in range(80):
      await W(150)
      if await ev("(Sim.S.wells||[]).length")>0: break
    await shot('e2'); await W(2500); await shot('e3'); print('wells',await ev("JSON.stringify(Sim.S.wells||0)"))
    # dropship pickup
    await ev("""(()=>{const S=Sim.S;WS.go(H,SP[16]);View.C.want=View.C.dist=50;const f=Sim.addF(0,'lander',H,[...Sim.ring(H,SP[16],5).keys()].pop());const l=[0,1,2,3,4,5].map(i=>Sim.addU(0,'tank',H,SP[17]).id);const to=S.W.find(w=>w.id!==H&&w.kind!=='gas'&&!w.dead).id;window.R=Net.send({a:'launch',ids:l,w:to,tile:S.W[to].main[3]})})()""")
    for i in range(60):
      await W(500)
      if await ev("Sim.S.pods.length")>0: break
    await shot('e4'); print('pods',await ev("Sim.S.pods.length")); 
    await pg.keyboard.press('z'); await W(800); print('ERR',E[:5]); await b.close()
asyncio.run(main())
