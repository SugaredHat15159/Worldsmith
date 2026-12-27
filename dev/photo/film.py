import sys;sys.path.insert(0,'/tmp/ph')
import os,base64,shutil
from lib import *
D='/tmp/ph/film'; shutil.rmtree(D,1); os.makedirs(D); n=0
async def main():
  global n
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:300])); await g.ev("PH.clear();WS.__u([])"); await g.fr(2)
    async def roll(k,step=''):
      global n
      for i in range(k):
        if step: await g.ev(step)
        await g.ev("FR(1,42)"); await g.pg.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=90,timeout=180000,style='#hud,#ov,#fps,#menu,#pick,#upd{display:none!important}'); n+=1
    mv="L.forEach(u=>{if(u.gone)return;const v=(Sim.U[u.k].sp||4)*.042;u.p=Sim.norm(u.p.map((x,i)=>x+u.d[i]*v/PH.s.R))})"
    # 1 marching
    await g.ev("(()=>{PH.clear();for(const t of Sim.S.T)t.next=1e9;PH.site(4,0,5);PH.open(16);window.L=[['bot',-3,-3.2],['bot',-4.4,-2],['brute',-3,0],['tank',-1,3],['heavy',-3.4,5.6],['tacbot',-5.2,1.6],['buggy',1.5,-5.6],['crawl',-6,-5]].map(q=>PH.u(q[0],q[1],q[2],0));PH.cam(.75,.3,15,.6,3,0)})()"); await g.fr(4); await roll(52,mv)
    # 2 battle, driven by the rules
    await g.ev("(()=>{PH.clear();for(const t of Sim.S.T)t.next=1e9;PH.site(4,0,5);PH.open(14);window.L=[];const k='tank heavy flak2 tank buggy tank brute'.split(' ');for(const o of [0,1])for(let r=0;r<2;r++)k.forEach((x,i)=>PH.u(x,(o?1:-1)*(5.5+r*3),(i-3)*2.7,o?Math.PI:0,o));PH.cam(1.9,.4,21,.6);WS.pause(false)})()"); await g.fr(3,42); await roll(84); await g.ev("WS.pause(true)")
    # 3 titan walks, then goes down
    await g.ev("(()=>{PH.clear();PH.site(1,0,4);PH.open(14);window.L=[PH.u('x00',-6,0,0)];PH.cam(.8,.2,26,4.5,-1,0)})()"); await g.fr(3); await roll(46,mv.replace('.042','.055'))
    await g.ev("L.forEach(u=>{u.gone=true;Sim.S.U=Sim.S.U.filter(q=>q!==u);View.event({k:'die',w:u.w,p:u.p,u:u.k,o:u.o})})"); await roll(74)
    # 4 superweapons charging
    await g.ev("(()=>{PH.clear();PH.site(4,0,5);PH.open(13);window.B=[PH.b('stasis',-3,-7),PH.b('lance',-3,0),PH.b('silo',-3,7),PH.b('power',4,-3.5),PH.b('ragna',4,4)];PH.cam(.35,.4,25,1.6);window.q=0})()"); await g.fr(12); await roll(62,"q+=1/52;{const k=Math.min(1,q);B[0].chg=B[1].chg=k;if(k<1)B[2].ug=k;else B[2].am=1;B[4].fuse=Sim.S.t+60*(1-k)+.01}")
    print(n,g.E); await g.b.close()
asyncio.run(main())
