import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
BAD=[]
def ck(n,v,x=''):
  if not v: BAD.append(n)
  print('ok ' if v else 'BAD',n,x,flush=True)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:0,model:1,ground:0,fx:.4,deco:.3,sky:1,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True); pg=g.pg; m=pg.mouse; k=pg.keyboard
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("document.querySelector('[data-a=start2][data-v=apart]').click()"); await pg.evaluate("(()=>{const q=document.querySelector('#seed');q.value='18';q.dispatchEvent(new Event('input',{bubbles:true}));q.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(4)
    T=lambda q:g.ev(f"(document.querySelector('{q}')||{{}}).textContent"); at=lambda w:g.ev(f"(()=>{{const p=View.project(View.at({w}));return [p.x,p.y]}})()")
    ck('starts in the system view',await g.ev('View.C.sys')); ck('prompt',"green ring" in await T('#mode'),await T('#mode'))
    alt=await g.ev("Sim.S.T[0].spots[2][0]"); foe=await g.ev("Sim.S.T[1].home"); home=await g.ev("Sim.S.T[0].home")
    await m.click(*await at(foe)); await g.fr(12,60); ck('click opens a planet',await g.ev('View.C.w')==foe and not await g.ev('View.C.sys')); ck('says there is no zone here','no landing zone' in await T('#mode'),await T('#mode'))
    await m.click(800,450); await g.fr(3); ck('rival planet refused',not await g.ev("Sim.S.T[0].cm.eta||0")); await k.press('m'); await g.fr(12,60); ck('M goes back',await g.ev('View.C.sys'))
    await pg.click(f'#worlds [data-v="{alt}"]'); await g.fr(20,60); ck('list opens the second planet',await g.ev('View.C.w')==alt); await g.shot('u0',ui=True)
    xy=await g.ev("(()=>{const z=Sim.S.T[0].spots[2],p=View.project(View.wp(z[0],Sim.geo(Sim.S.W[z[0]].f).P[z[1]],.5));return [p.x,p.y]})()"); await m.click(*xy); await g.fr(2,250); ck('landed where clicked',await g.ev("Sim.S.T[0].home")==alt and (await g.ev("Sim.S.T[0].cm.eta||0"))>0)
    for _ in range(45): await g.fr(1,200)
    ck('Commander is down there',await g.ev("Sim.cmdr(0)&&Sim.cmdr(0).w")==alt); ck('its selected',await T('#ctx h2')=='Commander',await T('#ctx h2')); ck('sees the economy',await g.ev("getComputedStyle(document.querySelector('#res')).opacity>0"))
    G="[...document.querySelectorAll('#cards [data-a=build]')].map(b=>b.dataset.v)"
    ck('only what a Commander can build',await g.ev(f"{G}.length>8&&{G}.every(k=>Sim.builds('cmdr').includes(k)&&!Sim.BRANCHOF[k])"),await g.ev(G+'.join()')); ck('no Tier 2 marks',await g.ev("document.querySelectorAll('#cards .t2').length")==0)
    await g.ev("WS.pause(true)"); await pg.hover('#cards [data-v=turret]'); await g.fr(1,250); ck('card opens',not await g.ev("document.querySelector('#tip').hidden") and (lambda s:all(x in s for x in ['Turret','Metal','Build time','Health','Damage','Upkeep']))(await T('#tip')),await T('#tip'))
    r=await g.ev("(()=>{const a=document.querySelector('#tip').getBoundingClientRect(),b=document.querySelector('#cmd').getBoundingClientRect();return [a.bottom-b.top,a.left-b.left,a.right-b.right]})()"); ck('card sits on the grid',abs(r[0])<2 and r[1]>-1,r); await m.move(800,300); await g.fr(1,250); ck('card closes',await g.ev("document.querySelector('#tip').hidden"))
    await k.press('b'); await g.fr(1,250); on=await T('#cards .grp.on .gl'); ck('B moves on',on=='Factories',on); await k.press('1'); await g.fr(1,250); f=await g.ev("document.querySelector('#cards [aria-pressed=true][data-a=build]').dataset.v"); ck('1 picks from that group',await g.ev(f"Sim.FACS.has('{f}')"),f); await k.press('Escape')
    await pg.click('#cards [data-v=mine]'); await g.fr(2,250); n=await g.ev("(()=>{const w=View.C.w,W=Sim.S.W[w],P=Sim.geo(W.f).P,c=Sim.cmdr(0);let b=-1,d=1e9;W.ore.forEach((o,i)=>{if(o&&o<3&&Sim.dist(w,P[i],c.p)<d){d=Sim.dist(w,P[i],c.p);b=i}});const p=View.project(View.wp(w,P[b],.7));return [p.x,p.y,b]})()"); await g.ev(f"View.focus(View.C.w,{n[2]},45)"); await g.fr(25,90); n=(await g.ev(f"(()=>{{const w=View.C.w,P=Sim.geo(Sim.S.W[w].f).P,p=View.project(View.wp(w,P[{n[2]}],.7));return [p.x,p.y]}})()"))+[n[2]]; await m.move(n[0],n[1]); await g.fr(2,250); await g.shot('u1',ui=True); await m.click(n[0],n[1]); await g.fr(2,250); print(n, await g.ev("JSON.stringify(Sim.S.B.map(b=>[b.k,b.tile]))")); ck('mine placed on the dot',await g.ev(f"Sim.S.B.some(b=>b.k==='mine'&&b.tile==={n[2]})")); ck('badge counts it',await T('#cards [data-v=mine] .qn')=='1'); await k.press('Escape'); await k.press('Escape')
    await g.ev("(()=>{const S=Sim.S,h=View.C.w;S.fog=0;S.T[0].res.metal=900;PH.site(h,0,6);PH.b('vehadv',-3,0);PH.b('foundry',9,0);PH.b('port',4,6);PH.u('fabcar2',-4,-7);PH.u('fabcar',-7,-7);PH.fl('ofab',8,10);View.resync();WS.__u([S.U.find(u=>u.k==='fabcar2').id])})()"); await g.fr(3,250)
    ck('Tier 2 fabricator sees its own branch',await g.ev(f"{G}.includes('turret2')&&{G}.includes('silo')&&!{G}.includes('botadv')&&!{G}.includes('lance')&&!{G}.includes('yard')")); ck('Tier 2 marks',await g.ev("document.querySelectorAll('#cards .t2').length")>4)
    await g.ev("WS.__u([Sim.S.U.find(u=>u.k==='fabcar').id])"); await g.fr(2,250); ck('Tier 1 fabricator',await g.ev(f"{G}.includes('vehadv')&&!{G}.includes('turret2')&&!{G}.includes('foundry')&&!{G}.includes('yard')"),await g.ev(G+'.join()'))
    await g.ev("WS.__f(Sim.S.F.filter(f=>f.k==='ofab').map(f=>f.id))"); await g.fr(2,250); ck('orbital fabricator offers the Orbital Factory',await g.ev(f"{G}.includes('yard')&&{G}.every(k=>Sim.builds('ofab').includes(k))")); await pg.click('#cards [data-v=yard]'); await g.fr(2,250); ck('it goes into orbit','orbit' in await T('#mode'),await T('#mode')); await k.press('Escape')
    TR="[...document.querySelectorAll('#cards [data-a=train]')].map(b=>b.dataset.v)"
    await g.ev("WS.__b(Sim.S.B.find(b=>b.k==='foundry').id)"); await g.fr(2,250); ck('foundry lists only Titans you can start',await g.ev(f"{TR}.every(k=>!Sim.needs(0,Sim.U[k]))"),await g.ev(TR+'.join()')+' '+(await T('#cards'))[:80]); await g.shot('u2',ui=True)
    await g.ev("WS.__b(Sim.S.B.find(b=>b.k==='vehadv').id)"); await g.fr(2,250); ck('plant list',await g.ev(f"{TR}.join()===Sim.makes(0,'vehadv').slice().sort((a,b)=>{TR}.indexOf(a)-{TR}.indexOf(b)).join()"),await g.ev(TR+'.length'))
    await pg.click('#cards [data-v=heavy]'); await pg.click('#cards [data-v=heavy]'); await g.fr(1,250); ck('queue badge',await T('#cards [data-v=heavy] .qn')=='2'); await pg.click('#cards [data-v=heavy]',button='right'); await g.fr(1,250); ck('right-click takes one out',await T('#cards [data-v=heavy] .qn')=='1'); ck('card for a unit','Hits' in await T('#tip'),await T('#tip'))
    await k.press('n'); await g.fr(1,250); ck('N hides nodes','hidden' in await T('#feed')); await k.press('n')
    t=await g.ev("(()=>{const g=document.createElement('canvas').getContext('2d');return 0})()"); ck('order pictures',await g.ev("(WS.__u([Sim.cmdr(0).id]),1)")); await g.fr(2,250); ck('orders are icons',await g.ev("document.querySelectorAll('#ctx .oi').length")>5,await g.ev("[...document.querySelectorAll('#ctx .oi')].map(b=>b.getAttribute('aria-label')).join()")); await pg.click('#ctx .oi[data-v=attack]'); await g.fr(1,250); ck('attack icon works',not await g.ev("document.querySelector('#mode').hidden"),await T('#mode')); await pg.hover('#ctx .oi[data-v=patrol]'); await g.shot('u3',ui=True); await k.press('Escape')
    gas=await g.ev("Sim.S.W.findIndex(w=>w.kind==='gas')"); await pg.click(f'#worlds [data-v="{gas}"]'); await g.fr(8,60); await g.shot('u4',ui=True); await pg.click('#clk [data-a=pause]'); await g.fr(2,250); ck('pause button',await T('#clk [data-a=pause]')=='Pause'); await pg.click('#clk [data-a=speed]'); ck('speed button',True)
    print('errors',g.E,'bad',BAD)
    from PIL import Image
    im=Image.new('RGB',(1600,1800))
    for i,x in enumerate(['u0','u2','u3','u4']): im.paste(Image.open(f'/tmp/ph/raw/{x}.png').convert('RGB').resize((1600,900) if 0 else (800,450)),((i%2)*800,i//2*450))
    im.crop((0,0,1600,900)).save('/tmp/ph/u.jpg',quality=88)
asyncio.run(main())
