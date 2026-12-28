import asyncio,sys,json
sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900).open(p,seed=18,play=True,fog=False)
    s=await g.ev("""(()=>{const o={},T=THREE,m=(M,s)=>{const b=new T.Box3();for(const [g,a] of [[M.g||M,0],[M.m,M.a]])if(g&&g.attributes){g.computeBoundingBox();const c=g.boundingBox.clone();if(a)c.translate(new T.Vector3(a[0],a[1],a[2]));b.union(c)}return [(b.max.x-b.min.x)*s,(b.max.z-b.min.z)*s,b.max.y*s].map(x=>+x.toFixed(1))};
      for(const k of ['bot','boom','tank','arty','scout','heavy','ram','brute','fabcar','cmdr','under','skiff','destro','dread','sub','fight','bomber'])o[k]=m(Models.unit(k,0),View.sizeOf(k));Sim.S.T[0].titans.forEach((t,i)=>o['titan '+t.name]=m(Models.titan(t,0),View.sizeOf('x0'+i)));
      for(const k of ['mine','power','turret','wall','turret2','factory','botfac','airfac','dock','vehadv','botadv','airadv','dockadv','foundry','port','yard','silo','dome','lance','radar'])o[k]=[...m(Models.bld(k,0),View.BIG[k]||1),2*Sim.foot2(k)];return o})()"""); 
    for k,v in s.items(): print(k,v)
    json.dump(s,open('/tmp/ph/sizes.json','w'))
    # line-up on land
    await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);PH.site(h,0,6);PH.b('factory',-11,2);PH.b('vehadv',-2,3);PH.b('foundry',9,3);PH.b('mine',-15,-5);PH.b('mine',14,-6);PH.b('turret',-6,-8);PH.b('turret',4,-8);for(let i=0;i<60;i++)PH.u('bot',-13+i%15*1.7,-6-(i/15|0)*1.4+(i%2)*.4,-1.57);for(let i=0;i<12;i++)PH.u('tank',-10+i*2,-13,-1.57);PH.u('x00',15,-14,-1.57);View.resync();PH.cam(-1.57,.55,52)})()"""); await g.shot('sc1')
    print(g.E); await g.b.close()
    for st in ['same']:
      g=Game(1600,900); 
      await g.open(p,seed=18,play=False); await g.pg.evaluate("document.querySelector('[data-v=setup]').click()"); await g.pg.evaluate("document.querySelector('[data-a=sysm][data-v=fathom]').click()"); await g.pg.evaluate("document.querySelector('[data-a=start2][data-v=same]').click()"); await g.pg.evaluate("document.querySelector('[data-a=start]').click()"); await g.pg.wait_for_timeout(500); await g.fr(3)
      await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain();WS.pause(true)})()"); await g.fr(3); await g.shot('se1',ui=True)
      await g.ev("""(()=>{const S=Sim.S,h=S.T[0].home,c=Sim.cmdr(0);WS.pause(true);PH.at(h,c.tile);window.G0=Sim.geo(S.W[h].f);const ore=S.W[h].ore.map((o,t)=>o&&o<3?t:-1).filter(t=>t>=0&&Sim.dist(h,G0.P[t],c.p)<22);ore.slice(0,3).forEach(t=>Sim.addB(0,h,t,'mine',true));PH.b('dockadv',-12,2);PH.b('dock',-3,9);PH.b('airfac',8,8);PH.b('power',2,-7);PH.b('power',6.5,-7);PH.b('torp',-9,-8);PH.b('aa',11,-3);const f=PH.b('port',14,3,0,false);f.prog=.5;for(let i=0;i<5;i++)PH.u('skiff',-10+i*3,-13);PH.u('destro',-4,-17);PH.u('dread',5,-17);PH.u('fabsea',12,6);PH.u('sub',0,-11);View.resync();PH.cam(-1.3,.7,50);WS.__u([c.id])})()"""); await g.shot('se2',ui=True); await g.ev("PH.cam(-1.3,.35,26)"); await g.shot('se3'); await g.ev("PH.cam(-1.3,1,170)"); await g.shot('se4'); print(g.E)
    from PIL import Image
    for n in ['sc1','se1','se2','se3','se4']: Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/ph/{n}.jpg',quality=84)
asyncio.run(main())
