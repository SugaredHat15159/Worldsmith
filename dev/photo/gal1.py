import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
def sv(n): Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/gal/{n}.jpg',quality=88)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=False,fog=True); pg=g.pg
    async def s(n): await g.fr(2); await pg.wait_for_timeout(700); await g.shot(n,ui=True); sv(n)
    await g.ev("(()=>{const L=[];if(window.__f)L.push(window.__f);window.requestAnimationFrame=f=>{L.push(f);return 1};window.FR=(n=1,d=90)=>{for(let i=0;i<n;i++){__t+=d;for(const f of L.splice(0))f(__t)}}})()"); c=lambda q:pg.evaluate("q=>{const e=document.querySelector(q);if(!e)return 'none '+q;e.click()}",q)
    await g.fr(10,100); await s('menu-1-main')
    print(await pg.evaluate("[...document.querySelectorAll('#menu [data-v]')].map(e=>e.dataset.a+':'+e.dataset.v).join(' ')"))
    for v,n in [('setup','menu-2-skirmish'),('look','menu-3-commander'),('mp','menu-4-multiplayer'),('settings','menu-5-settings'),('how','menu-6-field-manual')]:
      print(v,await c(f'#menu [data-v={v}]')); await g.fr(6,100); await s(n)
    await c('#menu .gly') ; await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#menu button')].find(b=>b.textContent.trim()==='Markers');b&&b.click()})()"); await s('menu-6b-field-manual-markers')
    await c('#menu [data-v=setup]'); await c('[data-a=start]'); await pg.wait_for_timeout(500); await g.fr(6,100); await s('menu-7-choose-planet')
    await g.ev("document.querySelector('#worlds [data-v=\"'+Sim.S.T[0].home+'\"]').click()"); await g.fr(14,60); await s('menu-8-landing-zone')
    await g.ev("(()=>{Net.send({a:'land',w:Sim.S.T[0].home,tile:Sim.S.T[0].spots[0][1]});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(16)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;for(const T of S.T)T.res.metal=900;S.fog=0;PH.site(h,0,5);PH.b('factory',-11,0);PH.b('vehadv',-1,0);PH.b('port',8,0);PH.b('power',15,-2);PH.b('power',15,4);PH.b('radar',8,8);const b=PH.b('botfac',0,11,0,false);b.prog=.45;PH.u('fabcar2',-6,-7);for(let i=0;i<8;i++)PH.u('tank',-10+i*2.6,-10,1.57);View.resync();PH.cam(-1.3,.8,48,0,2,0);const v=S.B.find(b=>b.k==='vehadv');for(const k of ['heavy','heavy','fabcar2','ram'])Sim.exec(0,{a:'train',w:v.w,k,id:v.id});WS.__b(v.id)})()"); await g.fr(4); await g.ev("document.querySelector('#cards [data-v=heavy]').dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))"); await s('menu-9-factory-and-unit-card')
    await g.ev("WS.__u([Sim.S.U.find(u=>u.k==='fabcar2').id])"); await g.fr(4); await g.ev("document.querySelector('#cards [data-v=ironclad]').dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))"); await s('menu-10-fabricator-build-grid')
    await g.ev("WS.act('menu')"); await g.fr(4); await s('menu-11-pause')
    print(g.E)
asyncio.run(main())
