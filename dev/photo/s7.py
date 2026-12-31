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
    g=await Game(W,H,"{res:1,shadow:0,model:1,ground:1,fx:.6,deco:.5,sky:1,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True); k=g.pg.keyboard; m=g.pg.mouse; pg=g.pg
    L=lambda i:g.ev(f"document.querySelector('[data-a=rebind][data-v={i}]').textContent"); M=lambda:g.ev("document.querySelector('#keymsg').textContent")
    await pg.click('#menu [data-v=settings]'); await pg.click('.subnav [data-v=keys]'); ck('controls page',await g.ev("document.querySelectorAll('[data-a=rebind]').length")>55); await pg.screenshot(path='/tmp/ph/raw/s7a.png')
    await pg.click('[data-a=rebind][data-v=stop]'); ck('waits',await L('stop')=='Press a key'); await k.press('x'); ck('changed',await L('stop')=='X',await M())
    await pg.click('[data-a=rebind][data-v=attack]'); await k.press('m'); ck('takes a key from another',await L('attack')=='M' and await L('move')=='None','“Move”' in await M() and await M())
    await pg.click('[data-a=rebind][data-v=move]'); await k.press('Escape'); ck('escape leaves it',await L('move')=='None' and await g.ev("!!document.querySelector('#keymsg')"))
    await pg.click('[data-a=rebind][data-v=move]'); await k.press('Control+Shift+d'); ck('with modifiers',await L('move')=='Ctrl Shift D',await L('move'))
    await pg.click('[data-a=rebind][data-v=pip]'); await k.press('5'); ck('digits refused',await L('pip')=='Q',await M())
    await pg.click('[data-a=rebind][data-v=left]'); await k.press('w'); await pg.screenshot(path='/tmp/ph/raw/s7b.png')
    ck('kept',await g.ev("JSON.parse(localStorage.getItem('ws-keys')).stop")=='X'); await k.press('Escape')
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("(document.querySelector('[data-a=start2][data-v=same]')||{click(){}}).click()"); await pg.evaluate("(()=>{const q=document.querySelector('#seed');q.value='18';q.dispatchEvent(new Event('input',{bubbles:true}));q.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(3)
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<200;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(3)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;PH.site(h,0,8);window.A=PH.u('tank',-6,-2).id;window.B=PH.u('tank',-3,-2).id;window.D=PH.u('bomber',0,4).id;window.F0=PH.u('heavy',3,4).id;window.K=PH.u('mender',6,4).id;PH.b('factory',9,6);for(let i=0;i<6;i++)PH.u('bot',5+i*1.6,-4);for(let i=0;i<30;i++)Sim.step(.05);Sim.drain();View.focus(h,PH.s.t,44)})()"); await g.fr(6,120)
    await g.ev("WS.__u([A,B,D,F0,K])"); await g.fr(2,120); ck('label shows the new key',await g.ev("document.querySelector('[data-a=stop]').innerHTML.includes('<kbd>X</kbd>')"),await g.ev("document.querySelector('[data-a=stop]').innerHTML.slice(-40)"))
    ck('type filter',await g.ev("[...document.querySelectorAll('.cats button')].map(b=>b.innerText).join()"),await g.ev("[...document.querySelectorAll('.cats button')].map(b=>b.innerText).join()")); await pg.click('.cats [data-v=veh]'); await g.fr(1); ck('only vehicles',await g.ev("document.querySelector('#ctx h2').textContent")=='3 units')
    await pg.click('.cats [data-v=adv]',button='right'); await g.fr(1); ck('without Tier 2',await g.ev("document.querySelector('#ctx h2').textContent")=='2 units')
    await g.ev("(()=>{const h=PH.s.w;Net.send({a:'order',ids:[A,B],w:h,tile:Sim.S.T[0].base,tg:0});})()"); ck('they go',await g.ev("!!Sim.unit(A).ord")); await k.press('s'); await g.fr(1); ck('the old key is silent',await g.ev("!!Sim.unit(A).ord")); await k.press('x'); await g.fr(1); ck('the new key stops',await g.ev("!Sim.unit(A).ord"))
    await k.press('m'); await g.fr(1); ck('M now attacks',await g.ev("WS.mode&&WS.mode.do")=='attack',await g.ev("WS.mode&&WS.mode.do")); await k.press('Escape'); await k.press('Control+Shift+D'); await g.fr(1); ck('Ctrl Shift D moves',await g.ev("WS.mode&&WS.mode.do")=='move'); await k.press('Escape')
    n0=await g.ev("View.C.n.toArray()"); await k.down('w'); await g.fr(6,120); await k.up('w'); await g.fr(2,120); d=await g.ev(f"View.C.n.dot(new THREE.Vector3(...{n0}))"); ck('W turns the planet',d<.9999,d); await g.fr(20,120); n1=await g.ev("View.C.n.toArray()"); await g.fr(4,120); ck('and stops when let go',await g.ev(f"View.C.n.dot(new THREE.Vector3(...{n1}))")>.999999)
    # groups
    await g.ev("View.focus(PH.s.w,PH.s.t,44)"); await g.fr(4,120); await g.ev("WS.__u([A,B])"); await k.press('Control+1'); await g.ev("WS.__u([D])"); await k.press('Control+2'); await k.press('Escape'); await g.fr(2); ck('group bar',await g.ev("document.querySelectorAll('#divs .gq').length")==2); await pg.screenshot(path='/tmp/ph/raw/s7c.png'); await pg.click('#divs [data-v="1"]'); await g.fr(1); ck('click selects a group',await g.ev("document.querySelector('#ctx h2').textContent")=='2 units'); await pg.click('#divs [data-v="2"]',button='right'); await g.fr(1); ck('right-click forgets',await g.ev("document.querySelectorAll('#divs .gq').length")==1)
    # alerts
    await g.ev("(()=>{const h=PH.s.w,t=Sim.S.T[1].base;window.T2=t;WS.toast('Your base is under attack','bad',h,t)})()"); await g.fr(2,100); await m.move(5,5); await pg.hover('#feed [data-a=look]'); await g.fr(3,100); ck('a message shows the place',await g.ev("View.second.on&&Sim.dist(PH.s.w,View.second.n.toArray(),Sim.geo(Sim.S.W[PH.s.w].f).P[T2])<2")); await pg.screenshot(path='/tmp/ph/raw/s7d.png'); await m.move(W/2,H/2); await g.fr(3,100); ck('and leaves again',await g.ev("!View.second.on"))
    await k.press('Shift+y'); await g.fr(2,100); await g.ev("WS.toast('Another place is under attack','bad',PH.s.w,Sim.S.W[PH.s.w].main[40])"); await g.fr(3,100); ck('window follows alerts',await g.ev("Sim.dist(PH.s.w,View.second.n.toArray(),Sim.geo(Sim.S.W[PH.s.w].f).P[Sim.S.W[PH.s.w].main[40]])<2")); await k.press('Shift+y'); await k.press('q'); await g.fr(2)
    # found
    await g.ev("(()=>{const u=PH.u('cmdr',-9,-4,0,1);window.EC=u.id;for(let i=0;i<30;i++)Sim.step(.05);Sim.drain()})()"); await g.fr(16,100); f=await g.ev("document.querySelector('#feed').innerText"); ck('finds a Commander','Found: the Commander' in f,f.replace('\n',' | '))
    await g.ev("(()=>{const u=Sim.unit(B);u.hp=0.1;for(let i=0;i<120&&!u.gone;i++)Sim.step(.05)})()"); await g.fr(3,100); await k.press('Control+Space'); await g.fr(2,100); ck('latest fighting',await g.ev("!!WS.fight"))
    # statistics
    await g.ev("(()=>{for(let j=0;j<30;j++){for(let i=0;i<100;i++)Sim.step(.05);FR(3,100)}})()"); await k.press('F4'); await g.fr(3,300); ck('statistics',await g.ev("!document.querySelector('#stats').hidden&&document.querySelectorAll('#stats svg path').length>4&&WS.tally.length>20"),await g.ev("WS.tally.length")); await pg.click('#stats [data-v=metal]'); await g.fr(2,300); await pg.screenshot(path='/tmp/ph/raw/s7e.png'); await k.press('F4'); await g.fr(1); ck('closes',await g.ev("document.querySelector('#stats').hidden"))
    # eyes
    await g.ev("(()=>{const u=Sim.S.U.find(u=>u.o===0&&!u.gone&&u.k!=='cmdr');window.E1=u.id;WS.__u([u.id])})()"); await k.press('F6'); await g.fr(14,120); ck('unit eyes',await g.ev("View.eyesOn===E1&&View.cam.position.distanceTo(View.wp(View.C.w,Sim.unit(E1).p,1))<12"),await g.ev("View.cam.position.distanceTo(View.wp(View.C.w,Sim.unit(E1).p,1))")); await pg.screenshot(path='/tmp/ph/raw/s7f.png'); await k.press('Escape'); await g.fr(10,120); ck('and back',await g.ev("!View.eyesOn"))
    s0=await g.ev("document.querySelector('[data-a=speed]').textContent"); await g.ev("WS.__u([])"); await k.press('='); await g.fr(2); ck('faster',await g.ev("document.querySelector('[data-a=speed]').textContent")!=s0); await k.press('-'); await g.fr(1)
    await k.press('PageDown'); await g.fr(4,120); await k.press('Shift+n'); ck('north up',await g.ev("View.C.up.y>.5*Math.sqrt(1-View.C.n.y**2)"))
    # settings in the match, then surrender
    if await g.ev("document.querySelector('#menu').hidden"): await g.ev("WS.act('menu')")
    await pg.click('#menu [data-v=settings]'); await pg.select_option('[data-m=hue]','side'); await pg.select_option('[data-m=icons]','1'); ck('colours by side',await g.ev("View.LITE[0]===Models.PAINT[0][1]&&View.LITE[1]===Models.PAINT[1][1]&&View.opt.icons===1")); await pg.evaluate("document.querySelector('[data-m=icons]').scrollIntoView()"); await pg.screenshot(path='/tmp/ph/raw/s7g.png')
    await pg.click('[data-a=resign]'); ck('asks first',await g.ev("document.querySelector('[data-a=resign]').textContent")=='Really surrender?'); await pg.click('[data-a=resign]'); await g.fr(2); ck('surrendered',await g.ev("Sim.S.over&&Sim.S.over.why")=='resign'); await g.ev("FR(5,100)"); await pg.wait_for_timeout(4200); await g.fr(2); ck('end page has the graph',await g.ev("!!document.querySelector('#endg svg')&&document.querySelector('#menu').innerText.includes('You surrendered')")); await pg.click('#endg [data-v=units]'); await pg.screenshot(path='/tmp/ph/raw/s7h.png')
    ov=''
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    for n in 'abcdefgh': Image.open(f'/tmp/ph/raw/s7{n}.png').convert('RGB').save(f'/tmp/ph/s7{n}.jpg',quality=85)
asyncio.run(main())
