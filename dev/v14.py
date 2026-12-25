import asyncio
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.75,shadow:0,model:1,ground:0,fx:.8,deco:.4,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:500])); shot=lambda n:pg.screenshot(path=f'/tmp/{n}.jpg',type='jpeg',quality=86,timeout=90000); ev=pg.evaluate
    await pg.goto('file:///home/claude/repo/game/index.html'); await pg.wait_for_timeout(3000); print('thumbs',await ev("Object.keys(WS.Game.thumbs()).length")); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await pg.wait_for_timeout(1500); await ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05)})()"); await pg.wait_for_timeout(1500)
    txt="(()=>document.querySelector('.se [aria-selected=true]').textContent+' | '+document.querySelector('.se em').textContent+' | '+[...document.querySelectorAll('#cards .lb,#cards .cell')].map(c=>c.className==='lb'?'['+c.textContent+']':c.querySelector('.n').textContent+(c.querySelector('.nd')?' ('+c.querySelector('.nd').textContent+')':'')).join('; '))()"
    async def look():
      for t in ['power','fac','def','weap','bots','cars','air','naval','titans','ships','travel']: await ev(f"WS.act('tab','{t}')"); print(await ev(txt)[:1] if False else await ev(txt))
    await look()
    await ev("""(()=>{WS.pause(true);const S=Sim.S,T=S.T[0],h=T.home,g=Sim.geo(S.W[h].f);T.res.metal=99999;const put=k=>{const T2=Sim.territory(0,h),l=[...T2.keys()].filter(x=>!Sim.canPlace(0,h,x,k,T2)).sort((a,b)=>Sim.dist(h,g.P[a],g.P[T.base])-Sim.dist(h,g.P[b],g.P[T.base]));if(l[0]!==undefined)Sim.addB(0,h,l[0],k,true);else console.log('nospot',k)};for(const k of ['power','power','power','power','power','power','power','power','power','power','power','power','botadv','vehadv','airadv','dockadv','port','yard','foundry','turret2','aa2','spire','tac','mendt','jammer','radar2','anti','ucannon','meteor','stasis','lance','wall','mortar','lobber','torp','torp2'])put(k);['mender2','fabcar2','ram','flak2','ward','nuketank','brute','crawl','tacbot','strafer','bomb2','angel','missair','fight2','lift','jam','swarm','surgeon'].forEach(k=>Sim.addU(0,k,h,T.base));['ofab','omega','anchor','rail','hammer','solsat','carry'].forEach(k=>Sim.addF(0,k,h));for(const u of S.U)if(u.k==='mender2'){u.auto=0}View.reset();WS.pause(false);WS.go(h,T.base)})()"""); await pg.wait_for_timeout(2500); await look(); await ev("WS.act('tab','cars')"); await pg.wait_for_timeout(500); await ev("View.C.want=View.C.dist=62"); await pg.wait_for_timeout(1500); await shot('s1')
    await ev("WS.act('tab','ships')"); await pg.wait_for_timeout(400); await pg.click('#cards [data-v=omega]'); await ev("WS.act('tab','weap')"); await pg.wait_for_timeout(500); await shot('s2')
    # fire each weapon through the real buttons
    await ev("Sim.S.B.forEach(b=>{if(Sim.B[b.k].chg)b.chg=1})"); await pg.wait_for_timeout(500)
    for k in ['stasis','meteor']:
      await pg.click(f'#cards [data-a=space][data-v={k}]'); await pg.wait_for_timeout(300); await pg.click('#pick .ws button >> nth=0'); await pg.wait_for_timeout(1500); print('mode',await ev("WS.mode&&WS.mode.t")); await pg.mouse.click(683,330); await pg.wait_for_timeout(2600 if k=='stasis' else 5200); await shot('s3' if k=='stasis' else 's4')
    # airlift
    print('airlift',await ev("(()=>{const l=Sim.S.U.filter(u=>u.o===0&&(u.k==='lift'||u.k==='ram'||u.k==='brute'));WS.sel(l.map(u=>u.id));return l.length})()")); await pg.wait_for_timeout(500); await pg.click('[data-a=airlift]'); await pg.mouse.click(860,250); await pg.wait_for_timeout(600); print(await ev("JSON.stringify(Sim.S.U.filter(u=>u.k==='lift').map(u=>[u.pick&&u.pick.length,u.to]))"))
    print('ERR',E[:4]); await b.close()
asyncio.run(main())
