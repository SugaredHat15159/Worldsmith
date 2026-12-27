import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
import json
which=sys.argv[1]
async def main():
  async with async_playwright() as p:
    g=await Game().open(p); await g.ev("PH.clear();WS.__u([])")
    only=set(sys.argv[2:])
    async def shot(n,js,frames=5):
      if only and n.split('__')[1] not in only: return
      await g.ev("(()=>{%s})()"%js); await g.shot(n,frames=frames)
    nm=await g.ev("({U:Object.fromEntries(Object.keys(Sim.U).map(k=>[k,Sim.U[k].name])),B:Object.fromEntries(Object.keys(Sim.B).map(k=>[k,Sim.B[k].name])),F:Object.fromEntries(Object.keys(Sim.F).map(k=>[k,Sim.F[k].name]))})")
    fn=lambda s:s.replace(' ','-')
    if which=='units':
      groups=[('bots',5,'bot boom snipe gren aabot tesla brute swarm crawl tacbot surgeon medic mender mender2 under cmdr'),('vehicles',4,'tank arty flak heavy scout buggy flame hover ram flak2 jam ward nuketank fabcar fabcar2'),('titans',1,'x00 x01 x02'),('aircraft',5,'fight bomber air levi ascout solar lift fight2 strafer missair bomb2 angel fabair fabair2'),('ships',0,'skiff destro sub dread frig tender nsub misship hovship carrier fabsea')]
      for f,w,ks in groups:
        for i,k in enumerate(ks.split()):
          js="PH.clear();PH.site(%d,%d,3,%d);const U=Sim.U['%s'],b=U.big||.95,fly=U.fly,sq=U.sq||1;if(!fly)PH.open(4.5);"%(w,f=='ships',i%3,k)
          if k=='cmdr': js+="const u=Sim.S.U.find(u=>u.k==='cmdr'&&u.o===0);u.w=PH.s.w;u.p=PH.p(0,0);u.tile=PH.s.t;u.ord=null;PH.dir(u,.7);PH.cam(1.15,.18,10,1.8);"
          elif f=='titans': js+="PH.u('%s',0,0,.6);PH.u('tank',6,3,.6);PH.u('tank',7.5,-1,.6);PH.open(6);PH.cam(1.15,fly?.12:.2,fly?30:23,fly?8.8:4);"%k
          else: js+="PH.u('%s',0,0,.6);const g=fly?2.6:1.9;if(sq>1)PH.u(U.id,-g*.93,g*.2,.6);if(sq>2)PH.u(U.id,g*.93,-g*.5,.6);PH.cam(1.2,fly?.12:%s,(fly?4.4+b*2.2:2.7+b*3)+(sq-1)*.5+({fabcar2:2.6,ward:2.6,surgeon:1.8,nsub:4,flak2:1.8,dread:2,jam:1,under:.6}[U.id]||0),fly?(U.id==='levi'?7.6:5):({fabcar2:1.6,ward:1.5,surgeon:1.3,flak2:1.3,jam:1.3}[U.id]||.8));"%(k,'.42' if f=='ships' else '.27')
          await shot(f+'__'+fn(nm['U'][k]),js,6)
    if which=='orbit':
      for i,k in enumerate('corsair warden hammer rail omega helios anchor carry lander ofab eye probe eye2 solsat smine'.split()):
        big={'omega':15,'helios':22,'anchor':16,'carry':15,'hammer':11,'rail':10,'eye2':12,'solsat':12}.get(k,6.5)
        await shot('orbit__'+fn(nm['F'][k]),"PH.clear();PH.site(%d,0,3);PH.fl('%s',0,0,.6);PH.cam(1.25,.35,%d,View.ALT);"%([5,0,3,4][i%4],k,big),6)
    if which=='buildings':
      A=[('defences','turret turret2 wall mortar howie aa aa2 tac lobber spire mendt jammer torp torp2 aegis cannon anti'),('superweapons','silo lance meteor stasis well engine node ragna dome ucannon'),('buildings','mine power geo botfac factory airfac dock foundry radar radar2 port yard gate siphon outpost botadv vehadv airadv dockadv')]
      for f,ks in A:
        for i,k in enumerate(ks.split()):
          w={'defences':[4,5,3],'superweapons':[1,3,2],'buildings':[5,4,0]}[f][i%3]
          await shot(f+'__'+fn(nm['B'][k]),"PH.clear();PH.site(%d,0,3,%d);PH.open(5);PH.b('%s',0,0);const k='%s',r=Sim.foot(k)||2;PH.cam(1.2,.32,7+r*4.4+({ragna:6,ucannon:5,spire:3,node:2}[k]||0),r*.95+({ragna:1.6,ucannon:1.4,spire:.8,node:.8}[k]||0));"%(w,i%2,k,k),6)
    print(g.E); await g.b.close()
asyncio.run(main())
