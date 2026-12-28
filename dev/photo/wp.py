import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/worldsmith/game')
class Q(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/worldsmith/game',**k)
  def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8391),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':1100,'height':700}); E=[]; pg.on('pageerror',lambda e:E.append(str(e)))
    await pg.goto('http://127.0.0.1:8391/index.html'); await pg.wait_for_timeout(6000)
    await pg.evaluate("document.querySelector('#menu [data-v=shop]').click()")
    for i in range(5):
      await pg.evaluate(f"document.querySelector('[data-a=slot][data-v=\"{i}\"]').click()"); await pg.wait_for_timeout(6000); await pg.screenshot(path=f'/tmp/ph/w{i}.png',timeout=90000)
    print(E); await b.close()
asyncio.run(main())
