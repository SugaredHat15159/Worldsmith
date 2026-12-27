import asyncio,sys
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.8,shadow:1024?1:0,model:1,ground:2,fx:.8,deco:.6,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:600])); pg.on('console',lambda m:E.append(m.text[:500]) if m.type=='error' else None)
    shot=lambda n:pg.screenshot(path=f'/tmp/w/{n}.jpg',type='jpeg',quality=82,timeout=90000); ev=pg.evaluate; W=pg.wait_for_timeout
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await W(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await W(1200)
    await ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.S.T[0].res.metal=1000})()"); await W(1500); await ev("View.C.want=View.C.dist=58"); await W(800); await shot('c0')
    await pg.keyboard.press('b'); await W(300)
    await ev("act?0:0") if False else None
    print('tab',await ev("[...document.querySelectorAll('#cmd [data-a=build]')].map(b=>b.dataset.v).join()"))
    pt=await ev("""(()=>{const S=Sim.S,h=S.T[0].home,g=Sim.geo(S.W[h].f),b=g.P[S.T[0].base];const l=S.W[h].main.filter(t=>{const d=Sim.dist(h,g.P[t],b);return d>5&&d<17&&!Sim.lie(h,t,g.P[t],'factory')&&!S.W[h].ore[t]&&!S.W[h].occ[t]&&g.N[t].every(n=>!S.W[h].ore[n])});return l.map(t=>{const p=View.project(View.wp(h,g.P[t],0));return [p.x,p.y]}).filter(p=>p[1]>190&&p[1]<430&&p[0]>330&&p[0]<1000)})()"""); print(pt)
    async def build(k):
      await ev(f"WS.act('build','{k}')"); await W(300)
    x,y=pt[0]; await build('power'); await pg.mouse.move(x,y); await W(400); await shot('c1'); await pg.mouse.click(x,y); await W(200); await pg.mouse.click(x+7,y+4); await W(500)
    print('B',await ev("JSON.stringify(Sim.S.B.filter(b=>b.o===0).map(b=>[b.k,b.gh,b.at&&b.at.map(v=>+v.toFixed(3))]))"))
    await build('turret'); await pg.mouse.move(pt[1][0]-60,pt[1][1]); await pg.mouse.down(); await pg.mouse.move(pt[1][0],pt[1][1]+20); await pg.mouse.move(pt[1][0]+180,pt[1][1]+60); await W(500); await shot('c2'); await pg.mouse.up(); await W(300)
    print('n',await ev("Sim.S.B.filter(b=>b.o===0).length")); await pg.keyboard.press('Escape'); await W(7000); await shot('c3')
    print('E',E[:4])
    # orbit
    await ev("""(()=>{const S=Sim.S,h=S.T[0].home,P=Sim.geo(S.W[h].f).P;const t=S.W[h].main.find(t=>!Sim.canPlace(0,h,t,'port')&&Sim.dist(h,P[t],P[S.T[0].base])>8&&Sim.dist(h,P[t],P[S.T[0].base])<16);window.PT=t;Sim.addB(0,h,t,'port',true);const y=S.W[h].main.find(t=>!Sim.canPlace(0,h,t,'yard')&&Sim.dist(h,P[t],P[S.T[0].base])>14&&Sim.dist(h,P[t],P[S.T[0].base])<24);Sim.addB(0,h,y,'yard',true);for(const k of ['corsair','corsair','warden','hammer','omega','ofab','eye','lander'])Sim.addF(0,k,h,Sim.ring(h,S.T[0].base,3).size?[...Sim.ring(h,S.T[0].base,4).keys()][(Math.random()*30)|0]:0);for(const k of ['corsair','warden'])Sim.addF(1,k,h,[...Sim.ring(h,S.T[0].base,8).keys()].pop());S.T[0].res.metal=1000;Net.send({a:'ship',w:h,k:'corsair'});const b=S.B.find(b=>b.q&&b.q.length);b.q[0].left=.01;WS.go(h,t);View.C.want=View.C.dist=26})()"""); await W(1100); await shot('c4'); await W(900); await shot('c5')
    await ev("WS.go(Sim.S.T[0].home,PT);View.C.want=View.C.dist=84"); await ev("WS.act('space','fleet')"); await W(1600); await shot('c6'); print('sel',await ev("WS.selF.length"))
    q=await ev("(()=>{const f=Sim.S.F.find(f=>f.o===0&&f.k==='omega');const p=View.shipScreen(f);return p&&[p.x,p.y]})()"); print(q)
    if q: await pg.mouse.click(*q); await W(500); print('one',await ev("WS.selF.length")); await pg.mouse.click(900,300,button='right'); await W(1500); await shot('c7'); print(await ev("JSON.stringify(Sim.S.F.filter(f=>f.o===0).map(f=>[f.k,f.ord&&1,f.tg]))"))
    await pg.keyboard.press('p'); await pg.mouse.click(600,250); await pg.mouse.click(850,250); await pg.mouse.move(800,450); await W(300); await pg.mouse.click(800,450,button='right'); await W(1200); await shot('c8'); print('pat',await ev("Sim.S.F.filter(f=>f.rt).length"))
    await ev("WS.act('space','sail')"); await W(2500); await shot('c9'); tgt=await ev("(()=>{const S=Sim.S,w=S.W.find(w=>{const p=View.project(View.at(w.id));return w.id!==S.T[0].home&&!w.dead&&p.y>150&&p.y<650&&p.x>300&&p.x<1000});const p=View.project(View.at(w.id));return [p.x,p.y,w.id]})()"); await pg.mouse.move(tgt[0],tgt[1]); await W(400); await shot('c10'); await pg.mouse.click(tgt[0],tgt[1]); await W(1500); await shot('c11'); print('pods',await ev("Sim.S.pods.filter(p=>p.f).length+' sys '+View.C.sys"))
    print('ERR',E[:6]); await b.close()
asyncio.run(main())
