import asyncio,time
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
G='/home/claude/worldsmith/game/'
JS=r"""
window.PH={
 cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],
 // flat open ground (or open sea), away from everything
 site(w,sea,r=3,skip=0,types){const S=Sim.S,W=S.W[w],g=Sim.geo(W.f),used=[];for(const b of S.B)if(b.w===w)used.push(g.P[b.tile]);for(const x of S.X)if(x.w===w)used.push(g.P[x.tile]);for(const u of S.U)if(u.w===w)used.push(u.p);
  let c=[];for(let t=0;t<W.type.length;t++){if(!!sea!==!W.type[t])continue;let q=Math.abs(g.P[t][1])*2;for(const [x,d] of Sim.ring(w,t,r)){const y=W.type[x],k=1/(1+(d||0));q+=sea?(y?9*k:0):(!y?6*k:y>3?12*k:0)+(W.ore[x]?5*k:0)+Math.abs(y-W.type[t])*.6*k}for(const p of used)if(Sim.dist(w,p,g.P[t])<13)q+=8;c.push([q,t])}
  c.sort((a,b)=>a[0]-b[0]);const t=c.length?c[Math.min(skip,c.length-1)][1]:-1;if(t<0)return null;return PH.at(w,t)},
 at(w,t){const n=Sim.geo(Sim.S.W[w].f).P[t],e=Sim.norm(PH.cross(Math.abs(n[1])<.9?[0,1,0]:[1,0,0],n)),f=PH.cross(n,e);return PH.s={w,t,n,e,f,R:Sim.S.W[w].R}},
 p(x,y){const s=PH.s,k=1/s.R;return Sim.norm([0,1,2].map(i=>s.n[i]+(s.e[i]*x+s.f[i]*y)*k))},
 u(k,x,y,a=0,o=0){const s=PH.s,u=Sim.addU(o,k,s.w,s.t);u.p=PH.p(x,y);u.tile=Sim.tileAt(s.w,u.p,s.t);u.auto=0;u.post=u.tile;PH.dir(u,a);u.ph=1;return u},
 dir(u,a){const s=PH.s,d=[0,1,2].map(i=>s.e[i]*Math.cos(a)+s.f[i]*Math.sin(a)),k=Sim.dot(d,u.p);u.d=Sim.norm(d.map((v,i)=>v-u.p[i]*k))},
 b(k,x,y,o=0,done=true){const s=PH.s,p=PH.p(x,y),t=Sim.tileAt(s.w,p,s.t);const b=Sim.addB(o,s.w,t,k,done,p);if(k==='dome')b.en=7000;return b},
 fl(k,x,y,a=0,o=0){const s=PH.s,f=Sim.addF(o,k,s.w,s.t);f.p=PH.p(x,y);f.post=[...f.p];f.tile=Sim.tileAt(s.w,f.p,s.t);PH.dir(f,a);return f},
 cam(az,el,dist,h=0,x=0,y=0){const s=PH.s;View.focus(s.w,s.t,Math.max(14,dist));const C=View.C;C.sys=false;C.dist=C.want=Math.max(14,dist);C.jump=0;window.CAM=(cam,wp)=>{const c=wp[s.w],n=PH.p(x,y),r=s.R+h,ca=Math.cos(az)*Math.cos(el),sa=Math.sin(az)*Math.cos(el),q=[0,1,2].map(i=>n[i]*r+(s.e[i]*ca+s.f[i]*sa+n[i]*Math.sin(el))*dist);cam.up.set(...n);cam.position.set(q[0]+c.x,q[1]+c.y,q[2]+c.z);cam.lookAt(n[0]*r+c.x,n[1]*r+c.y,n[2]*r+c.z)}},
 open(r=4,x=0,y=0){View.__clear(PH.s.w,PH.p(x,y),r)},
 clear(){const S=Sim.S;for(const u of S.U)if(u.k!=='cmdr')u.gone=true;for(const b of S.B)b.gone=true;for(const f of S.F)f.gone=true;S.U=S.U.filter(u=>!u.gone);S.B=[];S.F=[];S.shots=[];S.nukes=[];S.wells=[];View.resync();for(const W of S.W)for(let i=0;i<W.occ.length;i++)W.occ[i]=0}
};
"""
class Game:
  def __init__(s,w=1920,h=1080,g=None): s.w,s.h=w,h; s.g=g or "{res:1,shadow:2,model:2,ground:2,fx:1.2,deco:1,sky:1,bloom:1,anim:1}"; s.E=[]
  async def open(s,p,seed=18,start='same',play=True,fog=False):
    s.b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); s.c=await s.b.new_context(viewport={'width':s.w,'height':s.h}); pg=s.pg=await s.c.new_page(); pg.set_default_timeout(180000)
    await s.c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'high',auto:false,g:%s}));localStorage.setItem('ws-2','1');window.requestAnimationFrame=f=>{window.__f=f;return 1};window.__t=1000;window.FR=(n=1,d=90)=>{for(let i=0;i<n;i++){__t+=d;const f=__f;f&&f(__t)}}"%s.g)
    pg.on('pageerror',lambda e:s.E.append(str(e)[:300]))
    v=open(G+'view.js').read(); i=v.index('function pose(dt)'); j=v.index('cam.updateMatrixWorld();',i); assert 'p.distanceTo(cam.position) < 9' in v and 'return { get scene()' in v; v=v[:j]+'if(window.CAM&&!C.cine)CAM(cam,wpos);'+v[j:]; v=v.replace('p.distanceTo(cam.position) < 9','p.distanceTo(cam.position) < 1').replace('return { get scene()','return { __clear: clearAt, get scene()')
    u=open(G+'ui.js').read().replace('WS = {','WS = { __b: v => { sel = []; selF = []; selB = v; mode = null; ui(); }, __u: v => { sel = v; selF = []; selB = 0; mode = null; ui(); }, __f: v => { sel = []; selF = v; selB = 0; mode = null; ui(); },',1)
    if not fog: assert 'function fog(w, v) {' in v; v=v.replace('function fog(w, v) {','function fog(w, v) { v = null;')
    pg.on('console',lambda m:m.type=='error' and s.E.append(m.text[:300])) if 0 else None
    if not fog: assert 'fogOn = true' in u; u=u.replace('fogOn = true','fogOn = false')
    async def hv(r): await r.fulfill(body=v,content_type='text/javascript')
    async def hu(r): await r.fulfill(body=u,content_type='text/javascript')
    await pg.route('**/view.js',hv); await pg.route('**/ui.js',hu)
    await pg.goto('file://'+G+'index.html'); await pg.wait_for_timeout(1500); print(s.E) if s.E else None; await s.ev(JS); await s.fr(6)
    if play:
      await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("(document.querySelector('[data-a=start2][data-v=%s]')||{click(){}}).click()"%start); await pg.evaluate("(()=>{const q=document.querySelector('#seed');q.value='%d';q.dispatchEvent(new Event('input',{bubbles:true}));q.dispatchEvent(new Event('change',{bubbles:true}))})()"%seed); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await s.fr(3)
      await s.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();%sWS.pause(true)})()"%('' if fog else 'Sim.S.fog=0;')); await s.fr(2)
    return s
  async def ev(s,j): return await s.pg.evaluate(j)
  async def fr(s,n=1,d=90):
    for _ in range(n): await s.pg.evaluate(f"FR(1,{d})")
  async def shot(s,name,ui=False,frames=5):
    t=time.time(); await s.fr(frames)
    await s.pg.screenshot(path=f'/tmp/ph/raw/{name}.png',timeout=180000,style=None if ui else '#hud,#ov,#fps,#menu,#pick,#upd{display:none!important}')
    print(name,round(time.time()-t,1),s.E[-1:],flush=True)
