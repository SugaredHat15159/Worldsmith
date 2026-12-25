import asyncio,sys
exec(open('/tmp/late.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A); c=await b.new_context(viewport={'width':960,'height':540}); pg=await c.new_page(); pg.set_default_timeout(280000); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    pg.on('console',lambda m:print('LOG',m.text[:300]) if m.type in('error','warning') else 0)
    await c.add_init_script("localStorage.setItem('ws-settings',JSON.stringify({q:'%s',auto:false}));localStorage.setItem('ws-2','1');localStorage.setItem('ws-conf',JSON.stringify({map:18,start:'same'}))"%Q)
    await pg.goto('file:///home/claude/repo/game/index.html'); await pg.wait_for_timeout(2500); await pg.evaluate("Menu.show('setup')"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(1000)
    print(await pg.evaluate("""()=>{requestAnimationFrame=()=>0;const S=Sim.S;S.T[0].human=false;S.T[0].level='normal';Sim.exec(0,{a:'land',tile:S.T[0].base});S.T[1].mul=1;while(S.t<700&&!S.over){Sim.step(.05);Sim.drain()}S.T[0].human=true;View.reset();const c=Sim.cmdr(0);View.focus(c.w,c.tile);View.C.dist=View.C.want=55;View.C.jump=0;return S.U.length}"""))
    print(await pg.evaluate("""()=>{const U={selB:0,floats:[],time:0},gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),f=()=>{View.draw(.016,[],U);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};const T=()=>{f();const t=performance.now();for(let i=0;i<4;i++)f();return Math.round((performance.now()-t)/4)};f();f();const o=[['all',T(),JSON.stringify(View.info)]];
      const all=[];View.scene.traverse(m=>{if(m.isMesh||m.isPoints||m.isSprite)all.push(m)});const w=View.W3[View.C.w];const G={ground:m=>m===w.m,sea:m=>w.water===m,cloud:m=>w.cloud===m,sky:m=>m.geometry&&m.geometry.type==='SphereGeometry'&&m.geometry.parameters.radius>5000,deco:m=>w.deco.some(d=>d.im===m),insts:m=>m.isInstancedMesh&&m.parent===View.scene,points:m=>m.isPoints,others:m=>View.W3.some((x,i)=>i!==View.C.w&&(()=>{let p=m;while(p){if(p===x.root)return true;p=p.parent}})()),air:m=>w.root===m.parent&&m.geometry.type==='IcosahedronGeometry'&&m!==w.water&&m!==w.cloud&&m!==w.lod};
      for(const k in G){const l=all.filter(G[k]);const old=l.map(m=>m.layers.mask);l.forEach(m=>m.layers.mask=0);o.push(['without '+k+' ('+l.length+')',T()]);l.forEach((m,i)=>m.layers.mask=old[i]);}return o.map(x=>x.join(' ')).join('\\n')}"""))
    await b.close()
asyncio.run(main())
