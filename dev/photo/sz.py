import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    for (w,h) in [(1280,720),(1920,1080)]:
      g=await Game(w,h,"{res:1,shadow:0,model:1,ground:0,fx:.4,deco:.4,sky:1,bloom:0,anim:1}").open(p,seed=18,play=True,fog=True)
      await g.ev("(()=>{WS.pause(true);const S=Sim.S,h=S.T[0].home;PH.site(h,0,4);for(const [k,x,y] of [['factory',-9,0],['vehadv',-3,0],['port',4,0],['power',9,5],['silo',-9,8],['lance',4,8]])PH.b(k,x,y);const b=PH.b('lance',4,8);b.chg=.6;for(let i=0;i<30;i++)PH.u('tank',-10+i%10*2,-9-(i/10|0)*2.4);PH.u('fabcar2',0,5);const q=S.B.find(b=>b.k==='silo');q.am=1;S.T[0].sup=.6;S.T[0].wantE=210;S.T[0].inE=80;S.T[0].res.energy=0;PH.fl('omega',5,5);PH.fl('ofab',0,12);View.resync();PH.cam(-1.5,.9,50);WS.__u(S.U.filter(u=>u.k==='fabcar2').map(u=>u.id))})()"); await g.fr(2,250); await g.pg.evaluate("document.querySelector('#tabs [data-v=def]').click()"); await g.fr(1,250); await g.shot(f'z{w}a',ui=True)
      await g.ev("WS.__u([])"); await g.fr(2,250); await g.shot(f'z{w}b',ui=True); await g.pg.mouse.move(w/2,h*.55)
      print(g.E); await g.b.close()
    from PIL import Image
    im=Image.new('RGB',(1920,1080))
    for i,n in enumerate(['z1280a','z1280b','z1920a','z1920b']): im.paste(Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').resize((960,540)),((i%2)*960,i//2*540))
    im.save('/tmp/ph/zz.jpg',quality=88)
asyncio.run(main())
