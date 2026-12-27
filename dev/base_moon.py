import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'high',auto:false}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:600])); pg.on('console',lambda m:E.append(m.text[:500]) if m.type=='error' else None)
    shot=lambda n:pg.screenshot(path=f'/tmp/w/{n}.jpg',type='jpeg',quality=85,timeout=90000); ev=pg.evaluate; W=pg.wait_for_timeout
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await W(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','21'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await W(1200)
    await ev("(()=>{Sim.S.auto=1;Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<20*560;i++){Sim.step(.05);if(i%50==0)Sim.drain()}Sim.drain();Sim.S.auto=0;View.resync();WS.sel([])})()"); await W(1500)
    print(await ev("[Sim.S.over,Sim.S.U.length,Sim.S.F.length].join()"))
    await ev("WS.go(Sim.S.T[0].home,Sim.S.T[0].base);View.C.want=View.C.dist=44"); await W(5000); await shot('d0')
    # fill an area with turrets on open ground near home
    pt=await ev("""(()=>{const S=Sim.S,h=S.T[0].home,g=Sim.geo(S.W[h].f);let best=null;for(const t of S.W[h].main){if(Sim.dist(h,g.P[t],g.P[S.T[0].base])>45)continue;let n=0;for(const q of Sim.ring(h,t,2).keys())if(!Sim.canPlace(0,h,q,'turret'))n++;if(!best||n>best[1])best=[t,n]}WS.go(h,best[0]);View.C.want=View.C.dist=34;return best})()"""); print(pt); await W(1500)
    await ev("WS.act('build','turret')"); await W(300); print('mode',await ev("WS.mode&&WS.mode.b")); p2=await ev(f"(()=>{{const h=Sim.S.T[0].home,p=View.project(View.wp(h,Sim.geo(Sim.S.W[h].f).P[{pt[0]}],0));return [p.x,p.y]}})()")
    await pg.keyboard.down('Shift'); await pg.mouse.move(*p2); await pg.mouse.down(); await pg.mouse.move(p2[0]+40,p2[1]+20); await pg.mouse.move(p2[0]+190,p2[1]+30); await W(400); await shot('d1'); await pg.mouse.up(); await pg.keyboard.up('Shift'); await W(700); await pg.keyboard.press('Escape'); await W(600); await shot('d2')
    # moon base
    await ev("""(()=>{const S=Sim.S,w=S.W.find(w=>w.moon).id,g=Sim.geo(S.W[w].f),c=S.W[w].main.find(t=>!Sim.lie(w,t,g.P[t],'factory')&&!S.W[w].ore[t]&&!S.W[w].occ[t]);let n=0;const ks=['port','turret','turret','factory','cannon','power','power','radar','turret'];for(const t of Sim.ring(w,c,4).keys()){if(n>=ks.length)break;if(S.W[w].occ[t]||S.W[w].ore[t]||!S.W[w].type[t]||S.W[w].type[t]===4)continue;Sim.addB(0,w,t,ks[n++],true)}for(const k of ['corsair','corsair','warden','omega','hammer'])Sim.addF(0,k,w,c);for(const k of ['corsair','warden','rail'])Sim.addF(1,k,w,[...Sim.ring(w,c,3).keys()].pop());WS.go(w,c);View.C.want=View.C.dist=60})()"""); await W(3500); await shot('d3')
    print('ERR',E[:6]); await b.close()
asyncio.run(main())
