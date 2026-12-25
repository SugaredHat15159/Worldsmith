import asyncio,sys,json
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
Q=sys.argv[1] if len(sys.argv)>1 else 'high'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A); c=await b.new_context(viewport={'width':1280,'height':720}); pg=await c.new_page(); pg.set_default_timeout(200000); E=[]
    pg.on('pageerror',lambda e:E.append(str(e)[:300]+(e.stack or '')[:400]))
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'%s',auto:false}));localStorage.setItem('ws-2','1');localStorage.setItem('ws-conf',JSON.stringify({map:18,start:'same'}))"%Q)
    await pg.goto('file:///home/claude/repo/game/index.html'); await pg.wait_for_timeout(2500); await pg.evaluate("Menu.show('setup')"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(1500)
    print(await pg.evaluate("""()=>{const S=Sim.S;S.T[0].human=false;S.T[0].level='normal';Sim.exec(0,{a:'land',tile:S.T[0].base});S.T[1].mul=1;let n=0;const t=performance.now();while(S.t<780&&!S.over){Sim.step(.05);n++;Sim.drain()}S.T[0].human=true;View.reset();const c=Sim.cmdr(0);if(c)View.focus(c.w,c.tile);return [S.t|0,S.U.length,S.B.length,S.F.length,!!S.over,(performance.now()-t)/n]}"""))
    await pg.wait_for_timeout(3000)
    print('info',await pg.evaluate("JSON.stringify(View.info)"))
    print('BREAK',await pg.evaluate("""()=>{const o={};const W=View.W3;const cat=(m)=>{let p=m,i=-1;while(p){const k=W.findIndex(x=>x.root===p);if(k>=0){i=k;break}p=p.parent}const cur=i===View.C.w;if(m.isInstancedMesh)return (i>=0?'deco'+(cur?'':' other'):'inst');if(i>=0)return (m.geometry.attributes.aC?'ground':m.geometry.attributes.sh?'sea':'planetpart '+m.geometry.type)+(cur?'':' other');return 'other '+m.type+' '+m.geometry.type};View.scene.traverseVisible(m=>{if(!m.geometry||!(m.isMesh||m.isPoints))return;const g=m.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(m.isInstancedMesh?m.count:1);const k=cat(m);(o[k]||=[0,0]);o[k][0]++;o[k][1]+=n|0});return Object.entries(o).sort((a,b)=>b[1][1]-a[1][1]).map(([k,v])=>k+": "+v[0]+" draws "+v[1]).join(" ; ")}"""))
    print('MODELS',await pg.evaluate("JSON.stringify(Object.fromEntries([...new Set(Sim.S.B.map(b=>b.k))].map(k=>{const M=Models.bld(k,0),n=g=>g?(g.index?g.index.count:g.attributes.position.count)/3:0;return [k,[Sim.S.B.filter(b=>b.k===k).length,n(M.g),n(M.m)]]})))"),await pg.evaluate("JSON.stringify(Object.fromEntries([...new Set(Sim.S.U.map(b=>b.k))].map(k=>{const M=k[0]==='x'?0:Models.unit(k,0),g=M;return [k,g?(g.index?g.index.count:g.attributes.position.count)/3:0]})))"))
    s=await c.new_cdp_session(pg); await s.send('Profiler.enable'); await s.send('Profiler.setSamplingInterval',{'interval':500})
    f0=await pg.evaluate("window.__f=0,(function k(){window.__f++;requestAnimationFrame(k)})(),Sim.S.n"); await s.send('Profiler.start'); await pg.wait_for_timeout(int(__import__('os').environ.get('PT','9000'))); pr=(await s.send('Profiler.stop'))['profile']; fr=await pg.evaluate("[window.__f,Sim.S.n]")
    print('frames',fr[0],'ticks',fr[1]-f0)
    m={n['id']:n for n in pr['nodes']}; par={}
    for n in pr['nodes']:
      for ch in n.get('children',[]): par[ch]=n['id']
    self_={}; tot={}
    for i,d in zip(pr['samples'],pr['timeDeltas']):
      k=lambda n:n['callFrame']['functionName']+'@'+n['callFrame']['url'].split('/')[-1]+':'+str(n['callFrame']['lineNumber']+1)
      self_[k(m[i])]=self_.get(k(m[i]),0)+d; seen=set(); j=i
      while j:
        q=k(m[j]); 
        if q not in seen: tot[q]=tot.get(q,0)+d; seen.add(q)
        j=par.get(j)
    fm=fr[0]
    print('SELF ms/frame'); [print('  %.2f %s'%(v/1000/fm,k)) for k,v in sorted(self_.items(),key=lambda x:-x[1])[:22]]
    print('TOTAL ms/frame'); [print('  %.2f %s'%(v/1000/fm,k)) for k,v in sorted(tot.items(),key=lambda x:-x[1])[:34]]
    await pg.screenshot(path='/tmp/late.jpg',type='jpeg',quality=85,timeout=100000); print('ERR',E); await b.close()
asyncio.run(main())
