import asyncio,subprocess,time
from playwright.async_api import async_playwright
async def main():
  pr=subprocess.Popen(['xvfb-run','-a','node_modules/electron/dist/electron','.','--no-sandbox','--remote-debugging-port=9333','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],cwd='/home/claude/repo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
    async with async_playwright() as p:
      for _ in range(30):
        try: b=await p.chromium.connect_over_cdp('http://127.0.0.1:9333'); break
        except Exception: await asyncio.sleep(1)
      pg=b.contexts[0].pages[0]; pg.set_default_timeout(60000); E=[]; pg.on('pageerror',lambda e:E.append(str(e)[:200])); await pg.evaluate("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false}))"); await pg.reload(); await pg.wait_for_timeout(5000)
      print(await pg.inner_text('.foot')); await pg.click('[data-v=setup]'); await pg.click('[data-a=roll]'); await pg.click('[data-a=pace][data-v=quick]'); await pg.click('[data-a=start]'); await pg.wait_for_timeout(4000)
      print(await pg.evaluate("JSON.stringify({sys:Sim.S.sys,pace:Sim.S.pace,t:Sim.S.t,worlds:Sim.S.W.map(w=>w.kind).join()})")); await pg.evaluate("Net.send({a:'land',tile:Sim.S.T[0].base})"); await pg.wait_for_timeout(9000); print('landed',await pg.evaluate("!!Sim.cmdr(0)+' '+Sim.S.t.toFixed(1)")); await pg.evaluate("WS.act('menu')"); await pg.click('[data-v=saveas]'); await pg.click('[data-a=save]'); await pg.wait_for_timeout(500); await pg.click('[data-v=load]'); await pg.click('[data-a=load][data-v=ws-s1]'); await pg.wait_for_timeout(2500); print('loaded',await pg.evaluate("WS.Game.playing+' '+(Sim.S.t>0)+' '+Sim.S.W.length"),E)
  finally: pr.terminate()
asyncio.run(main())
