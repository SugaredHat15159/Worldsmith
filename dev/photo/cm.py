import asyncio,sys,base64
from playwright.async_api import async_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
JS="""(L)=>{const T=THREE,cw=460,ch=470,n=4,rows=Math.ceil(L.length/n),r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(cw*n,ch*rows);r.toneMapping=T.ACESFilmicToneMapping;r.shadowMap.enabled=true;const s=new T.Scene();s.background=new T.Color('#2b3238');Models.light(r,s);s.add(new T.HemisphereLight('#c9d8e0','#3a332d',.7));const d=new T.DirectionalLight('#fff4e2',3.6);d.position.set(-5,8,7);s.add(d);r.setScissorTest(true);
L.forEach((l,i)=>{const c=new T.PerspectiveCamera(28,cw/ch,.1,80),b=l.view||[0,1];c.position.set(Math.sin(b[0])*9.6,2+3.2*b[1],Math.cos(b[0])*9.6);c.lookAt(0,1.95,0);const q=new Models.Parts(l.team||0);Models.build(q,l.look);const m=new T.Mesh(q.done(),Models.mat);s.add(m);const x=i%n*cw,y=(rows-1-(i/n|0))*ch;r.setViewport(x,y,cw,ch);r.setScissor(x,y,cw,ch);r.render(s,c);s.remove(m)});return r.domElement.toDataURL('image/jpeg',.9)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=A,executable_path='/usr/bin/google-chrome'); pg=await b.new_page(); E=[]; pg.on('pageerror',lambda e:E.append(str(e)[:300]))
    await pg.goto('file:///home/claude/worldsmith/game/index.html'); await pg.wait_for_timeout(1500)
    D=dict(frame='marshal',head='crest',back='stacks',finish='steel',trim='yellow',light='blue',emblem='chevron')
    X=[dict(look={**D,**l},view=v,team=t) for l,v,t in [({},[.55,1],0),(dict(frame='bastion',head='visor',back='fins',finish='black',trim='red',light='red',emblem='bolt'),[.55,1],1),(dict(frame='lancer',head='twin',finish='white',emblem='star'),[.55,1],2),(dict(frame='warden',head='dome',back='array',finish='sand',trim='teal',light='green',emblem='orbit'),[.55,1],3),
      (dict(back='colours',finish='olive',head='visor',trim='orange',light='amber',emblem='peak'),[-2.4,1.3],0),(dict(frame='bastion',back='fins',finish='bronze',emblem='crown',trim='gold'),[-2.4,1.3],1),(dict(frame='lancer',back='colours',emblem='anchor'),[.4,3.2],2),(dict(frame='warden',back='array',emblem='split',finish='olive'),[.4,3.2],0)]]
    u=await pg.evaluate(JS,X); open('/tmp/ph/cm.jpg','wb').write(base64.b64decode(u.split(',')[1])); print(E); await b.close()
asyncio.run(main())
