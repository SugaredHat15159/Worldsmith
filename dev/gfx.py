import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome')
    for d in sys.argv[1:]:
      c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); ev=pg.evaluate; W=pg.wait_for_timeout
      await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'high',auto:false}));localStorage.setItem('ws-2','1')")
      await pg.goto(f'file://{d}/index.html'); await W(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await W(1200)
      await ev("(()=>{Sim.S.auto=1;Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<20*480;i++){Sim.step(.05);if(i%50==0)Sim.drain()}Sim.drain();View.resync();WS.pause(true)})()"); await W(3000)
      for dist in (40,120):
        await ev(f"WS.go(Sim.S.T[0].home,Sim.S.T[0].base);View.C.want=View.C.dist={dist}"); await W(3500)
        r=await ev("""(()=>{const t0=performance.now();let n=0;const S=Sim.S;const a=[];const t=performance.now();for(let i=0;i<4;i++){View.draw(.016,[],{});}return JSON.stringify({u:S.U.length,b:S.B.length,f:S.F.length,info:View.info,ms:(performance.now()-t)/4|0})})()"""); print(d.split('/')[2],dist,r)
      await c.close()
    await b.close()
asyncio.run(main())
