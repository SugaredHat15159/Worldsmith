import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(800,500,"{res:.5,shadow:0,model:2,ground:0,fx:.4,deco:0,sky:0,bloom:0,anim:0}").open(p,seed=18,play=True)
    print(await g.ev("""(()=>{const o=[],f=x=>Math.round(x*10)/10,B=(g,s)=>{g.computeBoundingBox();const b=g.boundingBox;return [f((b.max.y-Math.max(0,b.min.y))*s),f((b.max.x-b.min.x)*s),f((b.max.z-b.min.z)*s)]};
    for(const k of ['bot','tank','heavy','cmdr','misship','dread','destroyer','battleship','strafer'])if(Sim.U[k])o.push(Sim.U[k].name+' '+B(Models.unit(k,0),View.sizeOf(k)));
    for(const k of ['turret','mine','power','botfac','factory','airfac','dock','botadv','vehadv','airadv','dockadv','yard','port','ragna','silo'])o.push(Sim.B[k].name+' '+B(Models.bld(k,0).g,View.BIG[k])+' foot '+Sim.foot(k));o.push(Object.keys(Sim.U).filter(k=>/Dread/.test(Sim.U[k].name)).map(k=>k+B(Models.unit(k,0),View.sizeOf(k))).join());return o.join('\\n')})()"""))
asyncio.run(main())
