import sys;sys.path.insert(0,'/tmp/ph')
import os,shutil
from lib import *
D='/tmp/ph/film'; shutil.rmtree(D,1); os.makedirs(D); n=0
async def main():
  global n
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:300])); await g.ev("PH.clear();WS.__u([]);WS.pause(true)"); await g.fr(2)
    async def roll(k,js=''):
      global n
      for i in range(k):
        if js: await g.ev(js)
        await g.ev("FR(1,42)"); await g.pg.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=88,timeout=180000,style='#hud,#ov,#fps,#menu,#pick,#upd{display:none!important}'); n+=1
    base="PH.clear();PH.site(%d,0,5);PH.open(5);[['tank',-6,2],['heavy',5,5],['tank',3,-6],['bot',0,8],['bot',2,9]].forEach(q=>PH.u(q[0],q[1],q[2],1,1));PH.b('factory',9,-3,1);PH.b('turret',-9,-5,1);PH.b('power',-3,-10,1);PH.cam(.7,.42,%d,2)"
    # rules run only for the last two parts, so the pictures show what the player sees
    await g.ev("(()=>{%s})()"%(base%(4,42))); await g.fr(4); await g.ev("View.event({k:'lance',w:PH.s.w,tile:PH.s.t,t:6,o:0,from:0,ft:5})"); await g.fr(24,42); await roll(118); await g.ev("(()=>{const s=PH.s;View.event({k:'burn',w:s.w,p:[...s.n],r:17});Sim.S.U.filter(u=>u.o===1).forEach(u=>{u.gone=true;Sim.S.U=Sim.S.U.filter(q=>q!==u);View.event({k:'die',w:u.w,p:u.p,u:u.k,o:u.o})})})()"); await roll(105)
    await g.ev("(()=>{%s})()"%(base%(0,56))); await g.fr(4); await roll(6); await g.ev("View.event({k:'nuke',w:PH.s.w,tile:PH.s.t})"); await roll(110)
    await g.ev("(()=>{%s})()"%(base%(5,44))); await g.fr(4); await roll(4); await g.ev("View.event({k:'well',w:PH.s.w,p:[...PH.s.n],r:24,o:0})"); await roll(72,"Sim.S.U.filter(u=>u.o===1).forEach(u=>{const n=PH.s.n;u.p=Sim.norm(u.p.map((v,i)=>v+(n[i]-u.p[i])*.012))})")
    await g.ev("(()=>{%s})()"%(base%(3,44))); await g.fr(4); await g.ev("View.event({k:'lance',w:PH.s.w,tile:PH.s.t,t:2.4,o:0,from:0,ft:5,c:'#9fe8ff'})"); await roll(56); await g.ev("Sim.S.U.concat(Sim.S.B).forEach(u=>u.st=1e9);View.event({k:'freeze',w:PH.s.w,p:[...PH.s.n],r:19})"); await roll(48)
    print(n,g.E); await g.b.close()
asyncio.run(main())
