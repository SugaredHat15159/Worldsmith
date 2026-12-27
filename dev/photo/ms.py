# time to draw one finished frame (software renderer: only the ratio between versions means anything)
import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
lib.G=sys.argv[1]
async def main():
  async with async_playwright() as p:
    for q,gs in (('high',None),('medium',"{res:.85,shadow:1,model:1,ground:1,fx:.7,deco:.7,sky:1,bloom:0,anim:1}")):
      g=await Game(1280,720,g=gs).open(p); r=[]
      for d in (30,60,110):
        await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.go(h,S.T[0].base);View.C.dist=View.C.want=%d;View.C.jump=0})()"%d); await g.fr(4)
        r.append(await g.ev("(()=>{const c=document.querySelector('canvas'),gl=c.getContext('webgl2'),b=new Uint8Array(4),f=()=>{gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,b)};f();const t=performance.now();for(let i=0;i<6;i++){FR(1,16);f()}return Math.round((performance.now()-t)/6)})()"))
      print(q,r,flush=True); await g.b.close()
asyncio.run(main())
