import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
lib.G=sys.argv[1]
T="(()=>{const c=document.querySelector('canvas'),gl=c.getContext('webgl2'),b=new Uint8Array(4),f=()=>{gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,b)};f();const t=performance.now();for(let i=0;i<5;i++){FR(1,40);f()}return Math.round((performance.now()-t)/5)})()"
async def main():
  async with async_playwright() as p:
    g=await Game(1280,720,g=None).open(p); await g.ev("PH.clear();WS.__u([]);WS.pause(true);PH.site(4,0,5);PH.cam(.7,.42,44,2)"); await g.fr(5); print('quiet',await g.ev(T))
    for n,js in (('nuke',"View.event({k:'nuke',w:s.w,tile:s.t})"),('sunlance',"View.event({k:'burn',w:s.w,p:[...s.n],r:17})"),('meteors',"for(let i=0;i<9;i++)View.event({k:'impact',w:s.w,p:PH.p(Math.cos(i*2.4)*i*1.6,Math.sin(i*2.4)*i*1.6),r:5.5})")):
      await g.ev("(()=>{const s=PH.s;%s})()"%js); r=[]
      for k in range(4): r.append(await g.ev(T)); await g.fr(12,60)
      print(n,r,flush=True)
    await g.b.close()
asyncio.run(main())
