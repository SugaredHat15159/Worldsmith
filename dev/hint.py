import asyncio
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); pg.set_default_timeout(60000); E=[]
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'low',auto:false,g:{res:.8,shadow:1,model:1,ground:2,fx:.8,deco:.6,sky:0,bloom:0,anim:1}}));localStorage.setItem('ws-2','1')")
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:500]))
    shot=lambda n:pg.screenshot(path=f'/tmp/w/{n}.jpg',type='jpeg',quality=85,timeout=90000); ev=pg.evaluate; W=pg.wait_for_timeout
    u=open('/home/claude/worldsmith/game/ui.js').read().replace('WS = {','WS = { __b: v => { sel = []; selF = []; selB = v; mode = null; ui(); },',1)
    async def h(r): await r.fulfill(body=u,content_type='text/javascript')
    await pg.route('**/ui.js',h)
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await W(2500); await pg.click('[data-v=setup]'); await pg.click('[data-a=start2][data-v=same]'); await pg.fill('#seed','18'); await pg.press('#seed','Tab'); await pg.click('[data-a=start]'); await W(1200)
    await ev("""(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);const S=Sim.S,h=S.T[0].home;window.H=h;const P=Sim.geo(S.W[h].f).P,sp=S.W[h].main.filter(t=>!Sim.canPlace(0,h,t,'factory')).sort((a,b)=>Sim.dist(h,P[a],P[S.T[0].base])-Sim.dist(h,P[b],P[S.T[0].base]));Sim.addB(0,h,sp[4],'factory',true);Sim.addB(0,h,sp[8],'lance',true);['x00','x01','x02'].forEach((k,i)=>{const u=Sim.addU(0,k,h,sp[12+i*4]);u.auto=0});for(let i=0;i<24;i++){const u=Sim.addU(0,i%2?'bot':'tank',h,sp[14+i%7]);u.auto=0}for(let i=0;i<40;i++)Sim.step(.05);WS.go(h,sp[12]);View.C.want=View.C.dist=34})()"""); await W(4000); await shot('g0')
    await ev("(()=>{const S=Sim.S,P=Sim.geo(S.W[H].f).P;S.T.push;const t=S.W[H].main.filter(t=>!Sim.canPlace(0,H,t,'factory')).sort((a,b)=>Sim.dist(H,P[a],P[S.T[0].base])-Sim.dist(H,P[b],P[S.T[0].base]))[3];const l=[0,1,2,3].map(()=>{const u=Sim.addU(0,'mender2',H,t);u.auto=0;return u});Sim.step(.05);window.R=Sim.exec(0,{a:'place',w:H,tile:t,k:'factory',ids:[l[0].id]});window.Q=S.B[S.B.length-1];Sim.exec(0,{a:'assist',ids:l.map(u=>u.id),id:Q.id});S.T[0].res.metal=900;S.T[0].res.energy=0;for(let i=0;i<80;i++)Sim.step(.05);WS.go(H,t);View.C.want=View.C.dist=40;WS.sel=Q.id})()"); await W(2500); print(await ev("R+' '+Q.k+' '+Q.wr+' '+Sim.S.T[0].sup+' '+Object.keys(WS)")); await shot('g2'); print(await ev("(()=>{const S=Sim.S;for(const u of S.U)if(Sim.U[u.k].titan)u.gone=true;S.B=S.B.filter(b=>b.k!=='lance');for(let i=0;i<10;i++)Sim.step(.05);WS.go(H,Q.tile);View.C.want=View.C.dist=22})()")); await W(3000);   await ev("WS.__b(Q.id)"); await W(800); await shot('g3'); print(await ev('document.body.innerText.match(/[^\\n]*built[^\\n]*/)?.[0]'))
    await ev("(()=>{const S=Sim.S;const b=S.B.find(b=>b.k==='lance');b.chg=1;const w=S.W.find(w=>w.id!==H&&w.kind!=='gas').id;Net.send({a:'lance',w:H,tile:S.T[0].base});View.system()})()"); await W(2500); await shot('g1')
    print(E); await b.close()
asyncio.run(main())
