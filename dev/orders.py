import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.75,shadow:0,model:1,ground:1,fx:.8,deco:.4,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:600])); pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None)
    shot=lambda n:pg.screenshot(path=f'/tmp/w/{n}.jpg',type='jpeg',quality=82,timeout=90000); ev=pg.evaluate
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await pg.wait_for_timeout(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await shot('a0'); await pg.click('[data-a=start]'); await pg.wait_for_timeout(1200)
    await ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05)})()"); await pg.wait_for_timeout(1500)
    # a fight next to home, wrecks, a site, patrols
    print(await ev("""(()=>{WS.pause(true);const S=Sim.S,T=S.T[0],h=T.home,g=Sim.geo(S.W[h].f),P=g.P,b=P[T.base];const l=S.W[h].main.filter(t=>{const d=Sim.dist(h,P[t],b);return d>8&&d<30&&!S.W[h].occ[t]&&!S.W[h].ore[t]&&S.W[h].type[t]<4});
    window.L=l;for(const [i,k] of ['power','power','botfac','factory','radar'].entries())Sim.addB(0,h,l[i*7],k,true);const f=[];for(let i=0;i<4;i++)f.push(Sim.addU(0,'mender',h,l[i]).id);const a=[];for(let i=0;i<10;i++)a.push(Sim.addU(0,i%3?'tank':'bot',h,l[60+i]).id);for(let i=0;i<12;i++){S.X.push({id:S.nid++,w:h,tile:l[30+i*3],m:20+i*18,till:S.t+170})}Sim.addB(0,h,l[90],'power');
    for(let i=0;i<9;i++)Sim.addU(1,i%2?'tank':'fight',h,S.W[h].main.find(t=>{const d=Sim.dist(h,P[t],P[l[28]]);return d>30+i&&d<33+i&&S.W[h].type[t]<4})).st=1e9;
    window.F=f;window.AA=a;WS.pause(false);return l.length})()"""))
    await pg.wait_for_timeout(1500); await ev("WS.go(Sim.S.T[0].home,L[40]);View.C.want=View.C.dist=62;WS.sel(AA)"); await pg.wait_for_timeout(800)
    await pg.keyboard.press('p'); 
    for xy in [(500,300),(760,250),(900,420)]: await pg.mouse.click(*xy); await pg.wait_for_timeout(600)
    await pg.mouse.move(700,450); await pg.wait_for_timeout(300); await shot('a1'); await pg.mouse.click(700,450,button='right'); await pg.wait_for_timeout(300)
    print('pat',await ev("JSON.stringify(AA.map(i=>Sim.unit(i)&&Sim.unit(i).pat&&Sim.unit(i).pat.pts.length))"))
    await ev("WS.sel(F)"); await pg.keyboard.press('p'); await pg.mouse.move(640,330); await pg.mouse.down(); await pg.mouse.move(700,350); await pg.mouse.move(760,380); await pg.mouse.up(); await pg.wait_for_timeout(5000); await shot('a2')
    print('fab',await ev("JSON.stringify(F.map(i=>{const u=Sim.unit(i);return [u.pat&&u.pat.pts.length,u.pj&&u.pj.k,Math.round(Sim.S.T[0].mined)]}))"))
    # reclaim, queue
    await pg.keyboard.press('j'); await pg.wait_for_timeout(200); await pg.keyboard.press('Escape')
    await ev("(()=>{Sim.S.T[0].res.energy=0;for(const k of [100,104,108,112])Sim.addB(0,Sim.S.T[0].home,L[k]||L[50],'turret');Net.send({a:'assist',ids:F,id:Sim.S.B[Sim.S.B.length-1].id})})()"); await pg.wait_for_timeout(5000); await shot('a3')
    # zoom
    for i in range(14): await pg.mouse.wheel(0,240)
    await pg.wait_for_timeout(1800); print('sys after plain scroll',await ev("View.C.sys")); await shot('a4')
    await pg.keyboard.down('Shift')
    for i in range(6): await pg.mouse.wheel(0,240)
    await pg.keyboard.up('Shift'); await pg.wait_for_timeout(2500); print('sys after shift',await ev("View.C.sys")); await shot('a5')
    q=await ev("(()=>{const p=View.project(View.scene?Object.assign(View.wp(Sim.S.T[0].home,Sim.geo(Sim.S.W[Sim.S.T[0].home].f).P[0],0)):0);return [p.x,p.y]})()"); await pg.mouse.move(q[0],q[1])
    for i in range(12): await pg.mouse.wheel(0,-200)
    await pg.wait_for_timeout(2500); print('sys after scroll in',await ev("[View.C.sys,View.C.w,Sim.S.T[0].home].join()"))
    # history
    await ev("(()=>{for(let i=0;i<20*150;i++)Sim.step(.05)})()"); await pg.wait_for_timeout(1500); await ev("WS.go(Sim.S.T[0].home,L[40])"); n=await ev("Sim.S.n"); hh=await ev("Sim.hash()"); await pg.keyboard.press('l'); await pg.wait_for_timeout(2500); await shot('a6'); print('hist',await ev("[Sim.past,Sim.S.n,WS.hist.want].join()"),n)
    await pg.click('#hist [data-a=hplay]'); await pg.wait_for_timeout(1500); print('playing',await ev("Sim.S.n")); await ev("(()=>{const r=document.querySelector('#hist input');r.value=600;r.dispatchEvent(new Event('input'))})()"); await pg.wait_for_timeout(2500); print('scrub',await ev("Sim.S.n")); await shot('a7')
    await pg.click('#hist [data-a=hnow]'); await pg.wait_for_timeout(800); print('back',await ev("[Sim.past,Sim.S.n,Sim.hash()].join()"),n,hh)
    await pg.keyboard.press('l'); await pg.wait_for_timeout(2500); m=await ev("Sim.S.n"); await pg.click('#hist [data-a=hbranch]'); await pg.wait_for_timeout(300); await shot('a8'); await pg.click('#pick .ws button >> nth=0'); await pg.wait_for_timeout(2500); print('branch',await ev("[Sim.past,Sim.S.n,Net.me].join()"),m)
    await ev("(()=>{const c=Sim.cmdr(1);c.hp=0.1;c.st=1e9;for(let i=0;i<4;i++)Sim.addU(0,'heavy',c.w,c.tile);})()"); await pg.wait_for_timeout(9000); await shot('a9'); 
    if await pg.query_selector('[data-a=watch]'):
      await pg.click('[data-a=watch]'); await pg.wait_for_timeout(3000); print('watch',await ev("[Sim.past,Sim.S.n].join()")); await shot('a10'); await pg.click('#hist [data-a=hnow]'); await pg.wait_for_timeout(800); print('menu',await ev("document.getElementById('menu').hidden"))
    print('ERR',E[:6]); await b.close()
asyncio.run(main())
