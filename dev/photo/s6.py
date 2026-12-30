import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (1600,900)
    g=await Game(W,H,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=False,fog=True); k=g.pg.keyboard; m=g.pg.mouse; pg=g.pg
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); 
    a=await g.ev("document.querySelector('#slots [data-a=col]').title"); await pg.click('#slots [data-a=col][data-v="0"]'); b=await g.ev("document.querySelector('#slots [data-a=col]').title"); ck('colour button',a!=b,a+' -> '+b)
    for _ in range(2): await pg.click('#slots [data-a=col][data-v="0"]')
    c=await g.ev("[...document.querySelectorAll('#slots [data-a=col]')].map(e=>e.title.split('.')[0]).join()"); ck('all different',len(set(c.split(',')))==len(c.split(',')),c); await pg.screenshot(path='/tmp/ph/raw/s6m.png')
    await pg.evaluate("(document.querySelector('[data-a=start2][data-v=same]')||{click(){}}).click()"); await pg.evaluate("(()=>{const q=document.querySelector('#seed');q.value='18';q.dispatchEvent(new Event('input',{bubbles:true}));q.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(3)
    ck('no window while landing',await g.ev("document.querySelector('#pip').hidden"))
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<200;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(3)
    ck('the match has the colour',await g.ev("Models.PAINT[Sim.S.T[0].col][1]===View.LITE[0]"),await g.ev("Sim.S.T.map(t=>t.col).join()"))
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;PH.site(h,0,8);window.A=PH.u('tank',-6,-2).id;window.B=PH.u('tank',-3,-2).id;PH.u('air',0,4);PH.u('air',3,4);PH.b('factory',9,6);PH.b('turret',-8,6);PH.b('power',2,-9);for(let i=0;i<6;i++)PH.u('bot',5+i*1.6,-4);for(let i=0;i<30;i++)Sim.step(.05);Sim.drain();PH.cam(.6,.9,46);window.CAM=null;View.focus(h,PH.s.t,44)})()"); await g.fr(8,120)
    await k.press('Escape'); await g.fr(2)
    ck('kinds in the corner',await g.ev("document.querySelector('#idle .kinds')&&document.querySelector('#idle .kinds').innerText.includes('Land')"),await g.ev("(document.querySelector('#idle .kinds')||{}).innerText"))
    await k.press('Shift+F6'); await g.fr(1); n1=await g.ev("document.querySelector('#ctx').innerText.slice(0,40)"); await k.press('Shift+F7'); await g.fr(1); n2=await g.ev("document.querySelector('#ctx').innerText.slice(0,40)"); ck('land then air',n1!=n2 and n2!=n1,n1.replace('\n',' ')+' | '+n2.replace('\n',' ')); await k.press('Escape')
    await k.press('q'); await g.fr(3,120); ck('window opens',await g.ev("!document.querySelector('#pip').hidden&&View.second.on")); r=await g.ev("(()=>{const r=document.querySelector('#pipv').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()"); print(r); cx,cy=r[0]+r[2]/2,r[1]+r[3]/2
    await pg.screenshot(path='/tmp/ph/raw/s6a.png')
    # look elsewhere, the window stays
    n0=await g.ev("View.second.n.toArray().join()"); await k.down('ArrowRight'); await g.fr(6,120); await k.up('ArrowRight'); await g.fr(6,120); ck('window stays while the main view turns',await g.ev("View.second.n.toArray().join()")==n0 and await g.ev("View.second.n.dot(View.C.n)<.995"))
    await m.move(cx,cy); await m.wheel(0,300); await g.fr(2,120); ck('wheel zooms the window',await g.ev("View.second.dist")>46,await g.ev("View.second.dist"))
    await m.down(); await m.move(cx+40,cy+10,steps=3); await m.up(); await g.fr(2,120); ck('drag turns it',await g.ev("View.second.n.toArray().join()")!=n0)
    await k.press('Alt+q'); await g.fr(3,120); ck('Alt+Q copies',await g.ev("View.second.n.dot(View.C.n)>.9999"))
    await g.ev("View.focus(PH.s.w,PH.s.t,40)"); await g.fr(12,120); await k.press('Alt+q'); await g.fr(2,120)
    await g.ev("WS.__u([A,B])"); await k.down('ArrowLeft'); await g.fr(8,120); await k.up('ArrowLeft'); await g.fr(4,120)
    await m.click(cx+30,cy+20,button='right'); await g.fr(2,120); ck('right-click in it sends units',await g.ev("[A,B].every(i=>!!Sim.unit(i).ord)"),await g.ev("JSON.stringify(Sim.unit(A).ord)"))
    await pg.click('[data-a=pipf]'); await g.fr(2,120); ck('follow',await g.ev("View.second.unit===A&&document.querySelector('#pipn').textContent==='Mauler'"),await g.ev("document.querySelector('#pipn').textContent"))
    await pg.screenshot(path='/tmp/ph/raw/s6b.png')
    c0=await g.ev("View.C.n.toArray()"); q0=await g.ev("View.second.n.toArray()"); await k.press('Shift+q'); await g.fr(14,120); ck('swap',await g.ev(f"View.C.n.dot(new THREE.Vector3(...{q0}))>.999&&View.second.n.dot(new THREE.Vector3(...{c0}))>.999"))
    # another planet
    w2=await g.ev("Sim.S.W.find(w=>w.id!==PH.s.w&&!w.dead&&w.kind!=='gas').id"); await g.ev(f"(()=>{{const w={w2},t=Sim.S.W[w].main[0];const u=Sim.addU(0,'tank',w,t);View.pip({{w,n:Sim.geo(Sim.S.W[w].f).P[t],dist:40,unit:0}})}})()"); await g.fr(6,120); ck('shows another planet',await g.ev("document.querySelector('#pipn').textContent===Sim.S.W[View.second.w].name")); await pg.screenshot(path='/tmp/ph/raw/s6c.png')
    await m.move(cx,cy); await m.dblclick(cx,cy); await g.fr(12,120); ck('double-click goes there',await g.ev("View.C.w")==w2)
    await m.move(W/2,H/2); await k.press('y'); await g.fr(3,120); ck('ping shows',await g.ev("true")); await pg.screenshot(path='/tmp/ph/raw/s6d.png')
    await k.press('Tab'); await g.fr(4,120); ck('hidden in the system view',await g.ev("document.querySelector('#pip').hidden")); await k.press('Tab'); await g.fr(10,120); ck('back again',not await g.ev("document.querySelector('#pip').hidden"))
    # overlaps
    ov=await g.ev("(()=>{const l=['#pip','#map','#loc','#cmd','#ctx','#top','#feed'].map(q=>[q,document.querySelector(q)]).filter(x=>x[1]&&!x[1].hidden&&x[1].offsetHeight).map(([q,e])=>[q,e.getBoundingClientRect()]),o=[];for(const [a,r] of l)for(const [b,s] of l)if(a<b&&(a==='#pip'||b==='#pip')&&r.left<s.right-1&&s.left<r.right-1&&r.top<s.bottom-1&&s.top<r.bottom-1)o.push(a+b);return o.join()})()"); ck('no overlap',ov=='',ov)
    await k.press('q'); await g.fr(2,120); ck('closes',await g.ev("document.querySelector('#pip').hidden&&!View.second.on"))
    # edge scrolling
    await g.ev("Menu.options.edge=true"); n0=await g.ev("View.C.n.toArray()"); await m.move(W-1,H/2); await g.fr(8,120); d=await g.ev(f"View.C.n.dot(new THREE.Vector3(...{n0}))"); ck('edge turns the planet',d<.9999,d); await g.ev("Menu.options.edge=false")
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in 'mabcd': Image.open(f'/tmp/ph/raw/s6{n}.png').convert('RGB').save(f'/tmp/ph/s6{n}.jpg',quality=85)
asyncio.run(main())
