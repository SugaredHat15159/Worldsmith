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
    ca,cb=await ctx('Alex'),await ctx('Sam'); h=await page(ca,'H'); g=await page(cb,'G')
    await h.click('[data-a=host]'); await h.wait_for_function("Net.room&&Net.room.ok"); code=await h.evaluate("Net.room.code")
    await g.click('[data-v=join]'); await g.fill('#rcin',code); await g.click('[data-a=enter]'); await g.wait_for_function("/Connected/.test(document.getElementById('menu').textContent)"); ok('joined',True)
    await h.click('[data-a=game][data-v=stand]'); await h.click('[data-a=skill][data-v=easy]'); await h.click('[data-a=goal][data-v="10"]'); await h.click('[data-a=land][data-v=ice]'); await h.wait_for_timeout(900)
    ok('guest reads the rules',await g.evaluate("/Last stand/.test(document.getElementById('menu').textContent)"),await g.inner_text('#menu .lead >> nth=1')); await h.screenshot(path='/tmp/ph/raw/whost.png'); await g.screenshot(path='/tmp/ph/raw/wguest.png')
    await h.click('[data-a=begin]'); await g.wait_for_function("WS.Game.playing"); await h.wait_for_timeout(1500)
    ok('both on one side',await g.evaluate("Sim.S.T.filter(t=>!t.horde).every(t=>t.side===0)&&Sim.S.W.length===1&&!!Sim.S.st"),await g.evaluate("JSON.stringify(Sim.S.T.map(t=>[t.name,t.side,t.col]))"))
    for q in (h,g): await q.evaluate("Net.send({a:'land',tile:Sim.S.T[Net.me].base})")
    await h.wait_for_function("Sim.S.land===0"); await h.wait_for_timeout(2500); await g.evaluate("Net.send({a:'wave'})"); await h.wait_for_function("Sim.S.st.n===1",timeout=90000); ok('a guest can call the wave',True)
    await h.wait_for_timeout(25000); x=[await q.evaluate("JSON.stringify([Sim.S.n,Sim.S.st.n,Sim.waveLeft(),Net.repairs])") for q in (h,g)]; ok('runs on both without repairs',all('0]' in y[-3:] for y in x),x)
    st=await h.evaluate("(()=>{const l=[];return 1})()"); ok('no errors',not E,E)
    await b.close()
asyncio.run(main())
