# counts every triangle sent to the graphics card, shadows included
import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
lib.G=sys.argv[1]
H="(()=>{window.TT=[0,0];const P=WebGL2RenderingContext.prototype;for(const [n,f] of [['drawArrays',a=>a[0]===4?a[2]/3:0],['drawElements',a=>a[0]===4?a[1]/3:0],['drawArraysInstanced',a=>a[0]===4?a[2]/3*a[3]:0],['drawElementsInstanced',a=>a[0]===4?a[1]/3*a[4]:0]]){const o=P[n];P[n]=function(...a){TT[0]+=f(a);TT[1]++;return o.apply(this,a)}}})()"
async def main():
  async with async_playwright() as p:
    g=await Game(1920,1080,g=None).open(p,fog=True); await g.ev(H); await g.ev("(()=>{Sim.S.auto=1;for(let i=0;i<9600&&!Sim.S.over;i++){Sim.step(.05);Sim.drain()}Sim.S.auto=0;View.resync();View.C.jump=0})()")
    for d in (30,52,75,110):
      await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);WS.go(h,S.T[0].base);View.C.dist=View.C.want=%d;View.C.jump=0})()"%d); await g.fr(5); r=[]
      for _ in range(2): await g.ev("TT[0]=TT[1]=0"); await g.fr(1); r.append(await g.ev("[Math.round(TT[0]/1000),TT[1]]"))
      print(d,'k triangles, draws: ',r,flush=True)
    await g.b.close()
asyncio.run(main())
