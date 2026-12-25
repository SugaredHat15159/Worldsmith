import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '1366x768').split('x')); pre=sys.argv[2] if len(sys.argv)>2 else 'm'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A); c=await b.new_context(viewport={'width':W,'height':H}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.75,shadow:0,model:1,ground:0,fx:.8,deco:.4,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1');localStorage.setItem('ws-conf',JSON.stringify({map:18}))")
    pg.on('pageerror',lambda e:E.append(str(e)[:300])); 
    async def shot(n):
      await pg.wait_for_timeout(500); await pg.screenshot(path=f'/tmp/{pre}_{n}.jpg',type='jpeg',quality=88,timeout=90000)
    await pg.goto('file:///home/claude/repo/game/index.html'); await pg.wait_for_timeout(3000); await shot('main')
    for v in ['setup','shop','settings','how','load','mp']:
      await pg.evaluate(f"Menu.show('{v}')"); await shot(v)
      print(v, await pg.evaluate("(()=>{const e=document.querySelector('#menu .body');return e?[e.scrollHeight,e.clientHeight,e.scrollWidth-e.clientWidth]:0})()"))
    await pg.evaluate("Menu.show('end',{win:true,why:'cmdr',min:18,who:'Vex',teams:[{name:'You',kills:210,lost:122,made:302,mined:20311,techs:0},{name:'Vex',dead:1,kills:122,lost:210,made:260,mined:15000,techs:0}]})"); await shot('end')
    await pg.evaluate("Object.defineProperty(Net,'available',{value:true,configurable:true})"); 
    for v in ['mp','join']:
      await pg.evaluate(f"Menu.show('{v}')"); await shot(v+'2')
    await pg.evaluate("Menu.show('mp')"); await pg.click('[data-a=host]'); await shot('host')
    await pg.evaluate("Net.solo(0);Menu.show('setup')"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(1500); await pg.evaluate("Net.send({a:'land',tile:Sim.S.T[0].base})"); await pg.wait_for_timeout(2500); await pg.evaluate("for(let i=0;i<120;i++)Sim.step(.05)"); await pg.wait_for_timeout(1500); await shot('play'); await pg.click('#nav button:last-child'); await shot('pause'); await pg.evaluate("Menu.show('saveas')"); await shot('save'); await pg.evaluate("Menu.show('pause')"); await pg.click('[data-a=resume]'); await pg.evaluate("(()=>{const h=Sim.S.T[0].home,T=Sim.territory(0,h),t=[...T.keys()].find(x=>!Sim.canPlace(0,h,x,'port',T));Sim.addB(0,h,t,'port',true)})()"); await pg.evaluate("WS.act('tab','travel')"); await pg.wait_for_timeout(600); await pg.click('#cards [data-v=send]'); await shot('pick'); await pg.click('#pick [data-v="-1"]'); await pg.evaluate("WS.act('dip')"); await pg.click('[data-a=mini]'); await shot('mini'); await pg.keyboard.press('b'); await shot('open')
    print('ERR',E); await b.close()
asyncio.run(main())
