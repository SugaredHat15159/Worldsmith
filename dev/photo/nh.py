import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
W,H=int(sys.argv[1]),int(sys.argv[2]); X=sys.argv[3]
async def main():
  async with async_playwright() as p:
    g=await Game(W,H,"{res:1,shadow:2,model:2,ground:2,fx:.6,deco:.6,sky:1,bloom:0,anim:1}").open(p,seed=18,start=sys.argv[4] if len(sys.argv)>4 else 'same',play=False,fog=True)
    async def s(n): await g.shot('n'+X+n,ui=True)
    pg=g.pg
    await pg.evaluate("document.querySelector('[data-v=setup]').click()"); await pg.evaluate("(document.querySelector('[data-a=start2][data-v=%s]')||{click(){}}).click()"%(sys.argv[4] if len(sys.argv)>4 else 'same')); await pg.evaluate("(()=>{const q=document.querySelector('#seed');q.value='18';q.dispatchEvent(new Event('input',{bubbles:true}));q.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.evaluate("document.querySelector('[data-a=start]').click()"); await pg.wait_for_timeout(500); await g.fr(4)
    await s('a'); await g.ev("document.querySelector('#worlds [data-v=\"'+Sim.S.T[0].home+'\"]').click()"); await g.fr(12,60); await s('b')
    await g.ev("(()=>{Net.send({a:'land',w:Sim.S.T[0].home,tile:Sim.S.T[0].spots[1][1]});for(let i=0;i<120;i++)Sim.step(.05);WS.pause(true)})()"); await g.fr(20); await s('c')
    await g.ev("(()=>{const c=document.querySelectorAll('#cards .cell')[4];c.dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))})()"); await s('d')
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;for(const T of S.T){T.res.metal=900;}S.fog=0;PH.site(h,0,5);PH.b('factory',-9,0);PH.b('vehadv',-3,0);PH.b('port',4,0);PH.b('power',9,0);PH.b('power',9,5);const b=PH.b('botfac',2,8,0,false);b.prog=.45;PH.u('fabcar2',-4,-7);for(let i=0;i<6;i++)PH.u('tank',-10+i*2.2,-11);PH.fl('ofab',8,10);View.resync();PH.cam(-1.3,.8,46,0,0,-3);WS.__u([S.U.find(u=>u.k==='fabcar2').id])})()"); await g.fr(4)
    await g.ev("document.querySelector('#cards [data-v=turret2]').dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))"); await s('e')
    await g.ev("(()=>{const b=Sim.S.B.find(b=>b.k==='vehadv');for(const k of ['heavy','heavy','fabcar2','ram'])Sim.exec(0,{a:'train',w:b.w,k,id:b.id});WS.__b(b.id)})()"); await g.fr(3); await g.ev("document.querySelector('#cards [data-v=heavy]').dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))"); await s('f')
    await g.ev("WS.__u(Sim.S.U.filter(u=>u.k==='tank').map(u=>u.id));window.CAM=null;View.C.want=View.C.dist=170"); await s('g')
    print(g.E)
    from PIL import Image
    for n in 'abcdefg': Image.open(f'/tmp/ph/raw/n{X}{n}.png').convert('RGB').save(f'/tmp/ph/n{X}{n}.jpg',quality=84)
asyncio.run(main())
