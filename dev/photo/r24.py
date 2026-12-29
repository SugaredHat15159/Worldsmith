import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
OV="""(()=>{const ids=['inf','res','nav','views','why','plan','goal','map','ctx','idle','cmd','tip','mode','loc'],R=[];for(const i of ids){const e=document.getElementById(i);if(!e||e.hidden)continue;const r=e.getBoundingClientRect();if(r.width<4||r.height<4||getComputedStyle(e).opacity<.1)continue;R.push([i,r])}const bad=[];for(let a=0;a<R.length;a++)for(let b=a+1;b<R.length;b++){const [i,p]=R[a],[j,q]=R[b],x=Math.min(p.right,q.right)-Math.max(p.left,q.left),y=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);if(x>1&&y>1)bad.push(i+'/'+j+' '+Math.round(x)+'x'+Math.round(y))}for(const [i,p] of R)if(p.left<-1||p.right>innerWidth+1||p.bottom>innerHeight+1)bad.push(i+' off');return innerWidth+'x'+innerHeight+' '+R.map(r=>r[0]).join()+' BAD '+bad.join('; ')})()"""
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,9);S.T[0].res.metal=900;[['factory',-16,0],['vehadv',-8,0],['botfac',0,0],['botadv',7,0],['airfac',-16,9],['airadv',-8,9],['power',15,0],['power',15,4],['turret',12,-6],['radar',19,-4],['port',2,9],['mine',9,10]].forEach(q=>PH.b(...q));PH.u('x00',22,10,-1.57);for(let i=0;i<20;i++)PH.u(i%5?'tank':'heavy',-14+i%10*2.4,-9-(i/10|0)*2.6,1.57);for(let i=0;i<24;i++)PH.u('bot',-14+i%12*1.8,-15-(i/12|0)*1.5,1.57);const t=PH.b('goliath',26,-6,0,false);t.prog=.6;t.pw=1;t.lead=1;t.wr=40;for(const [k,x,y] of [['mender2',19,-8],['mender2',21,-13],['mender',28,-13],['mender',32,-9]]){const u=PH.u(k,x,y,1);u.wk=t.id}PH.fl('ofab',0,22);PH.b('yard',-6,24);View.resync();PH.cam(-1.57,.5,56,2)})()")
    await g.fr(8); await g.shot('v0')
    await g.ev("(()=>{window.CAM=null;const c=View.C;c.want=c.dist=52;c.n.set(...PH.p(6,0));WS.act('view',1)})()"); await g.fr(4,250); await g.shot('v1',ui=True)
    await g.ev("(()=>{View.C.want=View.C.dist=170;WS.act('view',0)})()"); await g.fr(4,250); await g.shot('v2',ui=True)
    await g.ev("WS.act('view',2)"); await g.fr(4,250); await g.shot('v3',ui=True)
    await g.ev("WS.act('sys');WS.act('view',0)"); await g.fr(14,200); await g.shot('v4',ui=True); await g.ev("WS.act('sys')"); await g.fr(10,200)
    await g.ev("Sim.S.T[0].sup=.5;Sim.S.T[0].wantE=210;Sim.S.T[0].inE=80;Sim.S.T[0].res.energy=0;Sim.S.U.find(u=>u.k==='tank').auto=1;WS.__u([Sim.S.U.find(u=>u.k==='mender2').id])"); await g.fr(3,250)
    for (w,h) in [(1920,1080),(1600,900),(1366,768),(1280,720),(1024,700)]:
      await g.pg.set_viewport_size({'width':w,'height':h}); await g.ev("WS.__u([Sim.S.U.find(u=>u.k==='mender2').id])"); await g.fr(3,250)
      await g.ev("document.querySelector('#cards [data-v=goliath]').dispatchEvent(new PointerEvent('pointerover',{bubbles:true}))"); await g.fr(2,250); print(await g.ev(OV)); 
      if w in(1920,1280): await g.shot('w%d'%w,ui=True)
      await g.ev("document.querySelector('#cards [data-v=power]').click()"); await g.fr(2,250); await g.pg.mouse.move(w//2,h//2); await g.fr(2,250); print(await g.ev(OV)); await g.ev("WS.act('cancel')")
    print(g.E)
    from PIL import Image
    s=Image.new('RGB',(2000,2252))
    for i,n in enumerate(['v0','v1','v2','v3','v4','w1280','w1920']): s.paste(Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').resize((1000,562)),(i%2*1000,i//2*563))
    s.save('/tmp/ph/v.jpg',quality=88)
asyncio.run(main())
