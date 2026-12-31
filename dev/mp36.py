import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']
U='file:///home/claude/worldsmith/game/index.html'
ok=lambda n,c,x='':print(('ok   ' if c else 'FAIL ')+n,x,flush=True)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); E=[]; W=600
    async def ctx(n):
      import tempfile; c=await p.chromium.launch_persistent_context(tempfile.mkdtemp(),args=A,executable_path='/usr/bin/google-chrome',viewport={'width':1280,'height':720}); await c.add_init_script("if(!localStorage.getItem('ws-relay')){localStorage.setItem('ws-relay','ws://127.0.0.1:9001');localStorage.setItem('ws-name','%s');localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.4,shadow:0,model:0,ground:0,fx:.2,deco:0,sky:0,bloom:0,anim:0}}))}"%n); k0=await c.new_page(); await k0.goto('file:///home/claude/worldsmith/game/style.css'); await k0.evaluate("localStorage.getItem('x')"); return c
    D={}
    async def page(c,n):
      import json
      if c not in D:
        D[c]={}
        await c.expose_binding('__dump',lambda src,s:D[c].__setitem__('s',s))
        await c.add_init_script("setInterval(()=>{try{const o={};for(const k of Object.keys(localStorage))o[k]=localStorage[k];if(o.zz)__dump(JSON.stringify(o))}catch{}},700)")
      q=await c.new_page(); q.set_default_timeout(90000); await (q.add_init_script('if(!localStorage.getItem("zz")){const o='+D[c]['s']+';for(const k in o)localStorage.setItem(k,o[k])}') if D[c].get('s') else asyncio.sleep(0)); q.on('pageerror',lambda e:E.append(n+str(e)[:400])); await q.goto(U); print('MARK',n,await q.evaluate("(()=>{const z=localStorage.getItem('zz');localStorage.setItem('zz','1');return z+' '+Object.keys(localStorage).join()})()"),flush=True); await q.wait_for_timeout(1200); await q.click('[data-v=mp]'); await q.wait_for_timeout(300); return q
    ca,cb,cc=await ctx('Alex'),await ctx('Sam'),await ctx('Kim'); h=await page(ca,'H'); g=await page(cb,'G'); shot=lambda q,n:q.screenshot(path=f'/tmp/36{n}.png')
    await h.click('[data-a=host]'); await h.wait_for_function("Net.room&&Net.room.ok"); code=await h.evaluate("Net.room.code"); ok('room opens',True,code); await shot(h,'a')
    await g.click('[data-v=join]'); await g.fill('#rcin','abc'); await g.press('#rcin','Enter'); await g.wait_for_timeout(300); ok('short code refused',await g.inner_text('#err'),await g.inner_text('#err')); await shot(g,'b')
    await g.fill('#rcin',code.lower().replace('-',' ')); await g.click('[data-a=enter]'); await g.wait_for_function("/Connected/.test(document.getElementById('menu').textContent)"); ok('joined by room code',True)
    # a third by the same code
    k=await page(cc,'K'); await k.click('[data-v=join]'); await k.fill('#rcin',code); await k.click('[data-a=enter]'); await k.wait_for_function("/Connected/.test(document.getElementById('menu').textContent)"); ok('second friend, same code',True); await h.wait_for_timeout(400); await shot(h,'c')
    await k.click('[data-a=close]'); await k.close(); await h.wait_for_function("document.querySelectorAll('#slots .slot').length<4||true"); await h.wait_for_timeout(1500); n=await h.evaluate("Net.links.length"); ok('leaving the lobby frees the seat',n==1,n)
    await h.click('[data-a=coop]'); await h.click('[data-a=sysm][data-v=random]'); await h.click('[data-a=start2][data-v=same]'); await h.click('[data-a=begin]'); await g.wait_for_function("WS.Game.playing")
    await h.wait_for_timeout(2000)
    for q in (h,g): await q.evaluate("(()=>{const T=Net.me,w=Sim.S.T[T].home,l=Sim.S.W[w].main.filter(t=>Sim.zone(T,t));Net.send({a:'land',tile:l[3]})})()")
    for i in range(20):
      await h.wait_for_timeout(3000); x=[await q.evaluate("JSON.stringify([Net.role,Sim.S.n,Sim.S.t,Sim.S.land,!!Sim.cmdr(Net.me),Sim.S.T.map(t=>[t.human,t.ready]),document.getElementById('net').innerText])") for q in (h,g)]
      if i%4==0: print(x,E,flush=True)
      if await g.evaluate('Sim.S.land===0&&!!Sim.cmdr(Net.me)'): break
    await h.wait_for_timeout(3000)
    print('stored',await g.evaluate("[localStorage.getItem('ws-room'),Net.lastRoom,Net.role]"))
    gi=await g.evaluate("Net.me"); st="JSON.stringify([Sim.S.T.map(t=>[t.name,t.human]),Net.repairs])"
    # 1. Sam's game dies without a word
    async def same(tag):
      # both must have the same state at the same step
      for i in range(60):
        a=await h.evaluate("Sim.S.n"); 
        await h.wait_for_timeout(500)
        r=await h.evaluate("Net.repairs")
      return r
    await g.evaluate("window.dispatchEvent=()=>{};Net.bye=()=>{};0"); await cb.set_offline(False)
    await g.wait_for_timeout(6000)
    await g.evaluate("(()=>{const o=Net.send;return 0})()")
    # kill the connection from below: close the page without beforeunload
    await g.close(run_before_unload=False); 
    await h.wait_for_function("!document.getElementById('net').hidden",timeout=30000); t=await h.inner_text('#net'); ok('host sees the drop',('lost connection' in t),t.replace('\n',' | ')); await shot(h,'d'); ok('match pauses',await h.evaluate("document.getElementById('clk').textContent.includes('Resume')"))
    n0=await h.evaluate("Sim.S.n"); await h.wait_for_timeout(1500); ok('stands still',n0==await h.evaluate("Sim.S.n"))
    g=await page(cb,'G2'); print('at new page',await g.evaluate("localStorage.getItem('ws-room')"),(await g.inner_text('#menu'))[:300]); ok('rejoin offered',await g.is_visible('[data-a=rejoin]')); await shot(g,'e'); await g.click('[data-a=rejoin]'); await g.wait_for_function("WS.Game.playing"); await g.wait_for_timeout(1500); ok('back in own side',await g.evaluate("Net.me")==gi,await g.evaluate(st)); await shot(g,'f')
    ok('match goes on',await h.evaluate("document.getElementById('net').hidden")); 
    n0=await g.evaluate("Sim.S.n"); await g.wait_for_timeout(8000); n1=await g.evaluate("Sim.S.n"); ok('guest runs along',n1-n0>60,(n0,n1)); ok('no repair needed',await h.evaluate("Net.repairs")==0,await h.evaluate(st))
    # 2. drop, computer takes over, return later
    await g.close(run_before_unload=False); await h.wait_for_function("!document.getElementById('net').hidden",timeout=30000); await h.click('#net [data-a=non]'); await h.wait_for_function("!Sim.S.T[%d].human"%gi); await h.wait_for_timeout(6000); ok('computer plays on',await h.evaluate("Sim.S.U.filter(u=>u.o===%d&&!u.gone).every(u=>u.auto)"%gi))
    await h.evaluate("WS.menu?WS.menu():0"); [await h.keyboard.press('Escape') or await h.wait_for_timeout(400) for _ in range(4) if not await h.is_visible('[data-v=people]')]; await h.wait_for_timeout(300); await h.click('[data-v=people]'); await h.wait_for_timeout(300); await shot(h,'g'); print((await h.inner_text('#menu .sheet'))[:400].replace('\n',' | '))
    # 3. somebody else knocks
    k=await page(cc,'K2'); await k.click('[data-v=join]'); await k.fill('#rcin',code); await k.click('[data-a=enter]'); await h.wait_for_function("!document.getElementById('net').hidden",timeout=40000); await k.wait_for_timeout(500); print('KIM',await k.inner_text('#jst')); await shot(h,'h'); print('HOST',(await h.inner_text('#net')).replace('\n',' | '))
    ai=await h.evaluate("Sim.S.T.findIndex((t,i)=>i&&!t.human&&i!==%d)"%gi); await h.click(f'#net [data-v="0.{ai}"]'); await k.wait_for_function("WS.Game.playing"); await k.wait_for_timeout(1000); ok('newcomer has the side',await k.evaluate("Net.me")==ai,await k.evaluate(st)); ok('units stop acting by themselves',await k.evaluate("Sim.S.U.filter(u=>u.o===Net.me).every(u=>!u.auto)"))
    g=await page(cb,'G3'); print('G3',await g.evaluate("JSON.stringify([localStorage.getItem('ws-room'),localStorage.getItem('ws-name')])"),(await g.inner_text('#menu'))[:260].replace(chr(10),' | '),E); await shot(g,'g3'); await g.click('[data-a=rejoin]'); await g.wait_for_function("WS.Game.playing"); await g.wait_for_timeout(8000); ok('Sam back after the computer',await h.evaluate("Sim.S.T[%d].human"%gi),await h.evaluate(st))
    # 4. guest loses only the connection, game stays open
    await g.evaluate("window.__p=1"); await h.evaluate("Net.links.find(l=>l.team===%d).pc.close()"%gi); await g.wait_for_function("/lost|left/.test(document.getElementById('net').textContent)",timeout=40000); await shot(g,'i'); print('G',(await g.inner_text('#net')).replace('\n',' | ')); await g.wait_for_function("document.getElementById('net').hidden",timeout=60000); ok('comes back by itself',await g.evaluate("window.__p===1&&Net.me===%d"%gi)); await h.wait_for_timeout(6000); ok('host agrees',await h.evaluate("Sim.S.T[%d].human&&document.getElementById('net').hidden"%gi),await h.evaluate(st))
    # 5. the host leaves and hosts again
    await h.evaluate("WS.Game.quit()"); await g.wait_for_function("!document.getElementById('net').hidden",timeout=30000); await g.wait_for_timeout(500); print('G',(await g.inner_text('#net')).replace('\n',' | ')); await shot(g,'j'); await h.click('[data-v=mp]'); await shot(h,'k'); n0=await g.evaluate("Sim.S.n")
    await h.click('[data-a=rehost]'); await h.wait_for_function("!document.getElementById('net').hidden"); await h.wait_for_timeout(300); await shot(h,'l'); await h.wait_for_function("Net.seats.filter((s,i)=>i&&s&&s.here).length===2",timeout=60000); await h.wait_for_timeout(500); await shot(h,'m'); ok('both come back to the resumed match',True,(await h.inner_text('#net')).replace('\n',' | ')); await h.click('[data-a=nstart]'); await h.wait_for_timeout(8000); a=await h.evaluate("Sim.S.n"); c=await g.evaluate("Sim.S.n"); ok('runs for all',a>n0 and abs(a-c)<40 and abs(a-await k.evaluate("Sim.S.n"))<80,(n0,a,c)); ok('no repairs',await h.evaluate("Net.repairs")==0,await h.evaluate(st))
    # 6. host crashes; saved every minute, on closing at the latest
    print("BEFORE",await h.evaluate("JSON.stringify([Object.keys(localStorage).map(k=>[k,localStorage[k].length]),!!Sim.S.over,Net.role,WS.Game.playing,Sim.S.t])")); await h.close(run_before_unload=True); await asyncio.sleep(9); h=await page(ca,'H2'); print('KEYS',await h.evaluate("JSON.stringify(Object.keys(localStorage).map(k=>[k,localStorage[k].length]))")); ok('saved after closing',await h.is_visible('[data-a=rehost]')); await h.click('[data-a=rehost]'); await h.wait_for_function("Net.seats.filter((s,i)=>i&&s&&s.here).length===2",timeout=60000); await k.close(run_before_unload=False); await h.wait_for_function("Net.seats.filter((s,i)=>i&&s&&s.here).length===1",timeout=30000); await h.wait_for_timeout(400); await h.click('[data-a=nstart]'); await h.wait_for_timeout(4000); ok('missing one is played by the computer',not await h.evaluate("Sim.S.T[%d].human"%ai),await h.evaluate(st))
    # 7. deliberate leave does not pause
    await g.evaluate("WS.Game.quit()"); await h.wait_for_function("!Sim.S.T[%d].human"%gi,timeout=20000); ok('leaving does not pause',await h.evaluate("document.getElementById('net').hidden&&!Net.held")); await g.click('[data-v=mp]'); await g.click('[data-a=rejoin]'); await g.wait_for_function("WS.Game.playing"); ok('and can return',True)
    # 8. host gone for good: play on alone
    await h.evaluate("WS.Game.quit()"); await g.wait_for_selector('[data-a=nalone]'); await g.click('[data-a=nalone]'); await g.wait_for_timeout(1500); ok('play on alone',await g.evaluate("Net.role==='solo'&&Sim.S.T.filter(t=>t.human).length===1&&document.getElementById('net').hidden"))
    print('ERR',E); await b.close()
asyncio.run(main())
