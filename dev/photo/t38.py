import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
bad=[]
def ck(n,ok,x=''):
  print('ok ' if ok else 'BAD',n,x,flush=True)
  if not ok: bad.append(n)
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:0,model:1,ground:1,fx:.6,deco:.5,sky:0,bloom:0,anim:1}").open(p,seed=18,play=True,fog=True); pg=g.pg
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);const w=S.W.find(w=>!w.moon&&w.kind!=='gas'&&w.id!==h&&!S.T.some(t=>t.home===w.id));window.X=w.id;Sim.doom(X,1)})()")
    await g.ev("WS.pause(false)"); await g.fr(20,60)
    tip=await g.ev("(document.querySelector('#worlds .dead')||{dataset:{}}).dataset.n"); ck('planet list says it breaks apart','breaking apart' in (tip or ''),tip)
    await g.ev("(()=>{WS.pause(true);for(let i=0;i<930;i++)Sim.step(.05);const w=Sim.S.W[X],l=w.ore.map((o,t)=>o?t:-1).filter(t=>t>=0),N=Sim.geo(w.f).N;window.CC=l[4];window.OF=Sim.addF(0,'ofab',X,N[N[CC][0]][2]);OF.up=0;const P=Sim.geo(w.f).P;OF.p=[...P[OF.tile]];OF.post=[...OF.p];window.X2=w.id})()")
    await g.fr(10,100); btn=await g.ev(f"!!document.querySelector('#worlds .pl[data-v=\"'+X+'\"]')"); ck('and is back in the list afterwards',btn)
    await pg.click(f"#worlds .pl[data-v=\"{await g.ev('X')}\"]"); await g.ev("View.focus(X,CC,60)"); await g.fr(14,200); await g.ev("WS.__f([OF.id])"); await g.fr(4,100)
    b=await pg.query_selector('#cmd [data-v=osift]'); ck('the harvester is in the build menu',b is not None)
    ck('nothing for the ground is offered',await g.ev("!document.querySelector('#cmd [data-v=mine],#cmd [data-v=power]')"))
    if b:
      await b.click(); await g.fr(4,100); ck('pieces light up',await g.ev("!!WS.mode&&WS.mode.n>0"))
      q=await g.ev("(()=>{const w=Sim.S.W[X],r=w.R+22,p=Sim.geo(w.f).P[CC],o=Sim.pos(X),v=View.project(new THREE.Vector3(o[0]+p[0]*r,o[1]+p[1]*r,o[2]+p[2]*r));return [v.x+9,v.y+7]})()")
      await pg.mouse.move(*q); await g.fr(4,100); await pg.screenshot(path='/tmp/ph/raw/t38a.png',timeout=180000); await pg.mouse.down(); await pg.mouse.up(); await g.fr(4,100)
      ck('a click beside a piece builds on it',await g.ev("Sim.S.B.some(b=>b.k==='osift'&&b.w===X&&b.tile===CC)"))
      await g.ev("(()=>{for(let i=0;i<3000&&!Sim.S.F.some(f=>f.k==='sift');i++){Sim.S.T[0].res.metal=1500;Sim.S.T[0].res.energy=40000;Sim.step(.05)}})()"); await g.fr(6,100); ck('and it is finished',await g.ev("Sim.S.F.some(f=>f.k==='sift'&&f.tile===CC)")); await pg.screenshot(path='/tmp/ph/raw/t38b.png',timeout=180000)
    # throw an asteroid
    await g.ev("(()=>{const a=Sim.S.W.find(w=>w.ast);window.A=a.id;Sim.addB(0,a.id,a.main.find(t=>!a.ore[t]),'engine',true);View.focus(A,5,60)})()"); await g.fr(12,150)
    ck('strike list offers it',await g.ev("(document.querySelector('#strike [data-v=smash]')||{}).textContent"),''); await pg.click('#strike [data-v=smash]'); await g.fr(6,100)
    h=await g.ev("Sim.S.T[1].home"); ck('the debris field is not a target',await g.ev("!document.querySelector('#pick [data-v=\"'+X+'\"]')")); await pg.click(f'#pick .ws [data-v="{h}"]'); await g.fr(14,150); await pg.mouse.move(700,360); await g.fr(4,100); await pg.screenshot(path='/tmp/ph/raw/t38c.png',timeout=180000); await pg.mouse.down(); await pg.mouse.up(); await g.fr(6,100)
    ck('a click on the ground throws it there',await g.ev("!!(Sim.S.W[A].smash&&Sim.S.W[A].smash.tile>=0)"),await g.ev("JSON.stringify(Sim.S.W[A].smash)"))
    # reload with a field in the match
    await g.ev("(()=>{const J=JSON.parse(JSON.stringify(Sim.S));Sim.load(J);View.reset();View.focus(X,CC,70)})()"); await g.fr(12,150); await pg.screenshot(path='/tmp/ph/raw/t38d.png',timeout=180000); ck('a saved match shows the field',await g.ev("Sim.S.W[X].rub===1"))
    # breaks apart while you look at it, and while you are at the system view
    await g.ev("(()=>{const w=Sim.S.W.find(w=>!w.moon&&!w.rub&&w.kind!=='gas'&&!Sim.S.T.some(t=>t.home===w.id));window.Y=w.id;View.focus(Y,5,90);WS.pause(false);Sim.S.shots.push({t:.2,id:0,w:Y,p:[0,1,0],dmg:0,sp:0,o:1,by:'erase',src:[],from:A})})()"); await g.fr(200,100); ck('nothing breaks when it happens in view',not g.E,g.E[-2:])
    n0=await g.ev("Sim.S.t"); await g.fr(140,100); ck('time runs on',await g.ev("Sim.S.t")>n0)
    print('errors',g.E,'bad',bad)
asyncio.run(main())
