import asyncio
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1280,'height':720}); pg.set_default_timeout(90000); E=[]
    U='file:///home/claude/repo/game/index.html'; shot=lambda q,n:q.screenshot(path=f'/tmp/{n}.png',timeout=90000)
    await pg.close()
    # ---- two players
    h=await b.new_page(viewport={'width':640,'height':420}); g=await (await b.new_context(viewport={'width':640,'height':420})).new_page()
    for q,n in ((h,'H'),(g,'G')):
      q.set_default_timeout(90000); await q.add_init_script("localStorage.setItem('ws-look',JSON.stringify({frame:'%s',emblem:'%s'}));localStorage.setItem('ws-brief',JSON.stringify({fire:'back',patrol:'all'}));localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.5,shadow:0,model:0,ground:0,fx:.2,deco:0,sky:0,bloom:0,anim:0}}))"%(('bastion','crown') if n=='G' else ('lancer','star'))); q.on('pageerror',lambda e,n=n:E.append(n+str(e)[:300])); await q.goto(U); await q.wait_for_timeout(1500);  await q.click('[data-v=mp]'); await q.fill('#name','Alex' if n=='H' else 'Sam<b>')
    await h.click('[data-a=host]'); await h.click('#longi summary'); await h.click('[data-a=invite]'); await h.wait_for_selector('#icode',timeout=20000); code=await h.input_value('#icode'); print('invite length',flush=True) or print('len',len(code))
    await g.click('[data-v=mp]') if await g.is_visible('[data-v=mp]') else None; await g.click('[data-v=join]'); await g.click('#longj summary'); await g.fill('#icode','WS-garbage'); await g.click('[data-a=answer]'); await g.wait_for_timeout(300); print('bad code ->',await g.inner_text('#err'))
    await g.fill('#icode',code); await g.click('[data-a=answer]'); await g.wait_for_function("document.getElementById('rcode').value.length>50",timeout=20000); rep=await g.input_value('#rcode'); await h.fill('#acode',rep); await h.click('[data-a=accept]'); await g.wait_for_function("/Connected/.test(document.getElementById('menu').textContent)",timeout=30000); await h.wait_for_timeout(500); await h.click('[data-a=coop]'); await h.wait_for_timeout(500); await shot(h,'m1'); await shot(g,'m2')
    await h.click('[data-a=stores][data-v=rich]'); await h.click('[data-a=succ][data-v=sub]'); await g.wait_for_timeout(600); print('GUEST SEES',await g.evaluate("document.querySelector('#menu .sheet').innerText.slice(0,330)")); await h.click('[data-a=sysm][data-v=random]'); await h.click('[data-a=start2][data-v=same]'); await h.click('[data-a=begin]'); await g.wait_for_function("WS.Game.playing",timeout=30000); await h.wait_for_timeout(3000)
    for q in (h,g): await q.evaluate("(()=>{const T=Net.me,w=Sim.S.T[T].home,l=Sim.S.W[w].main.filter(t=>Sim.zone(T,t));Net.send({a:'land',tile:l[3]})})()")
    await g.wait_for_function('Sim.S.land===0&&!!Sim.cmdr(Net.me)',timeout=60000)
    await g.evaluate("""(()=>{const T=Net.me,w=Sim.S.T[T].home,t=Sim.territory(T,w),x=[...t.keys()].find(x=>!Sim.canPlace(T,w,x,'mine',t));Net.send({a:'place',w,tile:x,k:'mine'})})()"""); await h.evaluate("Net.chat('hello <i>')"); await h.wait_for_timeout(3000)
    st="JSON.stringify({me:Net.me,n:Sim.S.n,b:Sim.S.B.map(b=>b.o+b.k).join(),sys:Sim.S.sys,w:Sim.S.W.map(w=>w.name+w.type.reduce((a,b)=>a*3+b|0,0)).join(),doc:Sim.S.T.map(t=>t.doc),names:Sim.S.T.map(t=>t.name),war:Sim.S.war,look:Sim.S.T.map(t=>Object.values(t.look).join('/')),brief:Sim.S.T.map(t=>Object.values(t.brief).join('/')),rule:[Sim.S.succ,Sim.S.flee,Sim.S.stores],repairs:Net.repairs})"; print('H',await h.evaluate(st)); print('G',await g.evaluate(st)); await shot(g,'m3')
    p="(()=>{const w=Sim.S.T[Net.me].home;Net.ping(w,Sim.geo(Sim.S.W[w].f).P[10])})()"; await g.evaluate(p); await h.wait_for_timeout(700); await h.evaluate(p); await h.wait_for_timeout(700); print('pings at host',await h.evaluate("WS.pings.map(x=>x.from).join()"),'at guest',await g.evaluate("WS.pings.map(x=>x.from).join()"),'colours',await h.evaluate("Sim.S.T.map(t=>t.col).join()"),await g.evaluate("Sim.S.T.map(t=>t.col).join()"))
    # force a difference and see it repaired
    await g.evaluate("Sim.S.T[0].res.metal-=900"); 
    for i in range(40):
      await h.wait_for_timeout(1000)
      if await h.evaluate("Net.repairs")>0: break
    await h.wait_for_timeout(3000); print('repairs',await h.evaluate("Net.repairs"),'metal H/G',await h.evaluate("Sim.S.T[0].res.metal|0"),await g.evaluate("Sim.S.T[0].res.metal|0"))
    await h.close(); await g.wait_for_selector('[data-a=nalone]',timeout=60000); await g.click('[data-a=nalone]'); await g.wait_for_timeout(1500); print('after host left',await g.evaluate("Net.role+' me '+Net.me+' humans '+Sim.S.T.map(t=>t.human)+' playing '+WS.Game.playing"))
    print('ERR',E[:6]); await b.close()
asyncio.run(main())
