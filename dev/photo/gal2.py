import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
from PIL import Image
def sv(n): Image.open(f'/tmp/ph/raw/{n}.png').convert('RGB').save(f'/tmp/gal/{n}.jpg',quality=88)
async def main():
  async with async_playwright() as p:
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1.2,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=True,fog=False)
    await g.ev("window.HM=Sim.S.T[0].home;window.away=()=>{for(const u of Sim.S.U)if(u.k==='cmdr')u.st=1e9};window.fresh=(sea,skip)=>{PH.clear();for(const T of Sim.S.T)Object.assign(T.res,{metal:1000,energy:2000});WS.__u([]);away();PH.site(HM,sea,skip)}")
    async def run(n):
      for i in range(n): await g.ev("(()=>{for(const T of Sim.S.T)Object.assign(T.res,{metal:1000,energy:2000});Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,100)
    async def s(n,ui=False): await g.shot(n,ui=ui,frames=0); sv(n)
    async def scene(js,n,name,ui=False):
      try: await g.ev(js); await g.ev("View.resync()"); await g.fr(4); await run(n); await s(name,ui)
      except Exception as e: print(name,'FAIL',str(e)[:300])
    army="for(let i=0;i<36;i++){PH.u(i%9==8?'heavy':i%3==0?'tank':'bot',-10+i%12*1.8,-9-(i/12|0)*2.2,1.57,0);PH.u(i%9==8?'heavy':i%3==0?'tank':'bot',-10+i%12*1.8,9+(i/12|0)*2.2,-1.57,1)}"
    await scene("fresh(0,9);"+army+"PH.cam(-1.2,.36,32,2)",16,'action-1-ground-battle')
    await scene("fresh(0,9);PH.u('x00',0,-10,1.57,0);PH.u('x12',2,12,-1.57,1);for(let i=0;i<20;i++){PH.u('tank',-12+i%10*2.6,-15-(i/10|0)*2,1.57,0);PH.u('tank',-12+i%10*2.6,17+(i/10|0)*2,-1.57,1)}PH.cam(-.35,.26,48,7)",14,'action-2-goliath-against-ironclad')
    await scene("fresh(0,9);PH.b('factory',-7,5,1);PH.b('power',4,6,1);PH.b('power',8,3,1);PH.b('mine',0,1,1);PH.b('aa',10,9,1);PH.b('turret',-1,9,1);PH.u('x01',0,-5,1.57,0);for(let i=0;i<4;i++)PH.u('strafer',-8+i*5,-9,1.57,0);PH.cam(-1.1,.34,38,4)",14,'action-3-thunderhead-raid')
    await scene("fresh(1,3);PH.u('x03',-4,-12,1.57,0);for(let i=0;i<5;i++){PH.u('misship',-16+i*7,-20,1.57,0);PH.u('misship',-16+i*7,13,-1.57,1)}PH.cam(-.5,.3,46,3)",14,'action-4-naval-battle')
    await scene("fresh(0,9);window.TT=PH.b('goliath',0,3,0,false);TT.prog=.45;const ids=[];for(const [k,x,y] of [['mender2',-8,-3],['mender2',0,-6],['mender2',8,-3],['mender',-4,-6],['mender',5,-6]])ids.push(PH.u(k,x,y,1.57).id);window.HR=Sim.exec(0,{a:'help',ids,id:TT.id});PH.b('botadv',-19,4);PH.b('power',18,2);for(const i of ids){const u=Sim.unit(i);u.wk=TT.id}PH.cam(-1.4,.22,36,7)",12,'action-5-building-a-goliath')
    await scene("fresh(0,9);for(let i=0;i<30;i++)PH.u(i%3?'tank':'heavy',-9+i%6*3.4,-7+(i/6|0)*3.4,0,1);PH.b('factory',-14,2,1);PH.b('power',13,2,1);const m=PH.b('meteor',60,60,0);m.chg=1;window.MR=Sim.exec(0,{a:'super',k:'meteor',w:HM,tile:PH.s.t});PH.cam(-1.2,.4,62,4)",68,'action-6-meteor-strike')
    print('meteor',await g.ev("MR"))
    await run(12); await s('action-6b-meteor-strike')
    await scene("fresh(0,9);for(let i=0;i<7;i++){PH.fl(i%3?'corsair':'warden',-14+i*4,-8,1.57,0);PH.fl(i%3?'corsair':'warden',-14+i*4,8,-1.57,1)}PH.fl('omega',-6,-14,1.57,0);PH.fl('omega',5,14,-1.57,1);PH.cam(-.7,.12,40,24)",14,'action-7-orbital-battle')
    await scene("fresh(0,9);PH.b('silo',0,0);for(let i=0;i<6;i++)PH.b('power',-14+i*5.6,8);PH.b('factory',-12,-3);const q=PH.s;View.event({k:'nuke',w:HM,tile:Sim.tileAt(HM,PH.p(34,30))});PH.cam(.9,.16,58,8)",9,'action-8-nuke')
    # portal
    try:
      await g.ev("""(()=>{fresh(0,6);const S=Sim.S,h=HM,o=S.W.find(w=>w.id!==h&&!w.dead&&w.kind!=='gas'&&w.main.length>40);window.OW=o.id;const t=o.main.find(t=>!o.occ[t]&&!o.ore[t]);window.GG=Sim.addB(0,o.id,t,'gate',true);for(let i=0;i<6;i++)PH.b('power',-26+i*6,24);window.FF=PH.fl('helios',0,2,-1.2);View.resync();PH.cam(-1.57,.15,42,11);Sim.exec(0,{a:'link',x:FF.id,y:GG.id})})()"""); await run(66)
      await g.ev("""(()=>{const S=Sim.S,W=S.W[OW],P=Sim.geo(W.f).P,l=[],near=W.main.filter(t=>!W.occ[t]&&Sim.dist(OW,P[t],P[GG.tile])<11);for(let i=0;i<46;i++)l.push(Sim.addU(0,i%6==5?'heavy':i%3==2?'tank':'bot',OW,near[i%near.length]).id);window.ER=Sim.exec(0,{a:'enter',ids:l,x:GG.id})})()"""); await run(26); await s('action-9-daystar-beaming-troops'); print('portal',await g.ev("ER+' '+FF.pk+' '+Sim.S.U.filter(u=>u.w===HM).length"))
    except Exception as e: print('portal FAIL',str(e)[:300])
    print(g.E); await g.b.close()
    # a real match between computer players
    g=await Game(1600,900,"{res:1,shadow:2,model:2,ground:2,fx:1,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=21,play=True,fog=False)
    await g.ev("(()=>{Sim.S.auto=1;Sim.S.T.forEach(t=>t.human=false);const t0=Date.now();while(Sim.S.t<700&&Date.now()-t0<170000)Sim.step(.05);Sim.drain();View.resync();Sim.S.T[0].human=true;const h=Sim.S.T[0].home;PH.at(h,Sim.S.T[0].base);PH.cam(-1.2,.62,58)})()"); await g.fr(6)
    async def run(n):
      for i in range(n): await g.ev("(()=>{Sim.step(.05);Sim.step(.05);for(const e of Sim.drain())View.event(e)})()"); await g.fr(1,100)
    await run(8); await s('action-10-real-match-base',True)
    await g.ev("(()=>{window.CAM=null;const S=Sim.S,E=S.U.filter(u=>u.o===1&&u.w===S.T[0].home),A=S.U.filter(u=>u.o===0&&u.w===S.T[0].home);let b=[1e9];for(const e of E)for(const a of A){const d=Sim.dist(a.w,a.p,e.p);if(d<b[0])b=[d,a.tile]}window.BT=b;View.focus(S.T[0].home,b[1]??S.T[0].base,150);View.C.sys=false;View.C.want=View.C.dist=165;WS.__u([])})()"); await g.fr(4); await run(4); await s('action-11-real-match-planet',True)
    await g.ev("View.C.want=View.C.dist=48"); await run(8); await s('action-12-real-match-front',True)
    await g.ev("document.querySelector('[data-a=sys]').click()"); await g.fr(10,100); await s('action-13-system-view',True)
    print(g.E)
asyncio.run(main())
