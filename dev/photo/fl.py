import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1200,700,"{res:1.25,shadow:3,model:2,ground:2,fx:1.6,deco:1.4,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,8);for(let i=0;i<12;i++)PH.u('tank',i*2-12,-4,0,i%2);PH.b('factory',8,8);PH.b('turret',-8,6);View.focus(h,PH.s.t,40)})()"); await g.fr(6,60)
    await g.ev("window.PX=(id)=>{const c=document.createElement('canvas');c.width=160;c.height=90;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(document.querySelector('canvas'),0,0,160,90);const d=x.getImageData(0,0,160,90).data;let s=0;for(let i=0;i<d.length;i+=4)s+=d[i]+d[i+1]+d[i+2];return Math.round(s/14400)}")
    # exactly what one frame does: draw, then the resolution check
    print('normal frame', await g.ev("(()=>{FR(1,16);return PX('#gl')})()"))
    print('frame with a resolution change', await g.ev("(()=>{FR(1,16);const a=View.scale;for(let i=0;i<4;i++)View.adapt(.6);return [a,View.scale,PX('#gl')]})()"))
    print('next frame', await g.ev("(()=>{FR(1,16);return [View.scale,PX('#gl')]})()"))
    # still camera, running match: brightness frame by frame; and a slow zoom and turn
    print('running', await g.ev("(()=>{WS.pause(false);const o=[];for(let i=0;i<40;i++){FR(1,16);o.push(PX('#gl'))}return o.join(' ')})()"))
    print('zooming', await g.ev("(()=>{const o=[];for(let i=0;i<40;i++){View.C.want=40+i*2;FR(1,16);if(i%10==5)for(let j=0;j<4;j++)View.adapt(.6);o.push(PX('#gl'))}return o.join(' ')})()"))
    print(await g.ev("[View.scale,document.querySelector('#gl').width]"))
    # over the pole
    print('pole', await g.ev("(()=>{const o=[];View.C.want=60;for(let i=0;i<60;i++){const a=.5-i/60;View.C.n.set(Math.sin(a),Math.cos(a),0);FR(1,16);o.push(PX('#gl'))}return o.join(' ')})()"))
    print(g.E)
asyncio.run(main())
