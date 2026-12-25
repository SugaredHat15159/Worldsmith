import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A); pg=await b.new_page(viewport={'width':1400,'height':930}); pg.on('pageerror',lambda e:print('ERR',str(e)[:400])); pg.on('console',lambda m:print(m.text[:600]) if m.type in('error','warning') else 0)
    await pg.goto('file:///tmp/ms.html')
    for k in sys.argv[1:]: await pg.evaluate(k+'()'); await pg.wait_for_timeout(600); await pg.screenshot(path=f'/tmp/ms{k}.jpg',type='jpeg',quality=85)
    await b.close()
asyncio.run(main())
