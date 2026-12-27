import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
part=sys.argv[1]
async def main():
  async with async_playwright() as p:
    if part=='menu':
      g=await Game().open(p,play=False); await g.fr(10); await g.shot('screens__Main-menu',True)
      await g.ev("document.querySelector('[data-v=setup]').click()"); await g.shot('screens__Match-setup',True); await g.b.close(); return
    if part=='planets':
      g=await Game().open(p); await g.ev("PH.clear();WS.__u([])"); 
      for w in range(6):
        k=await g.ev("Sim.S.W[%d].kind"%w)
        await g.ev("(()=>{window.CAM=null;PH.site(%d,0,2);View.focus(%d,PH.s.t,PH.s.R*2.3);View.C.dist=View.C.want=PH.s.R*2.3;View.C.jump=0})()"%(w,w)); await g.shot('planets__'+k.capitalize(),frames=8)
      await g.ev("(()=>{const w=10,s=PH.at(w,300);View.focus(w,300,s.R*2.3);View.C.dist=View.C.want=s.R*2.3;View.C.jump=0})()"); await g.shot('planets__Gas-giant',frames=8)
      await g.ev("(()=>{PH.site(6,0,2);View.focus(6,PH.s.t,PH.s.R*2.6);View.C.dist=View.C.want=PH.s.R*2.6;View.C.jump=0})()"); await g.shot('planets__Moon',frames=8)
      await g.ev("View.system()"); await g.fr(25); await g.shot('planets__Star-system',frames=2)
      print(g.E); await g.b.close(); return
    if part=='battles':
      g=await Game().open(p); await g.ev("PH.clear();WS.__u([])")
      SC=[('Tank-battle',4,0,"tank heavy tank arty flak2 tank ram buggy".split(),30),('Bot-battle',5,0,"bot brute snipe bot tesla tacbot gren bot".split(),30),('Titans-clash',1,0,"x00 tank x01 heavy tank bot".split(),40),('Naval-battle',0,1,"destro dread skiff frig misship destro".split(),44),('Air-raid',3,0,"fight strafer bomber fight levi missair air".split(),36)]
      for n,w,sea,ks,d in SC:
        J=str(ks)
        await g.ev("""(()=>{PH.clear();for(const t of Sim.S.T)t.next=1e9;PH.site(%d,%d,4);PH.open(9);const k=%s,big=k.some(x=>/^x|dread/.test(x)),gap=big?5.5:3;for(const o of [0,1])for(let r=0;r<2;r++)k.forEach((x,i)=>{if(/^x/.test(x)&&r)x='tank';if(o)x=x.replace(/^x0/,'x1');PH.u(x,(o?1:-1)*(6.5+r*gap),(i-(k.length-1)/2)*gap*.9,o?Math.PI:0,o)});for(const u of Sim.S.U)u.auto=0;PH.cam(-1.15,.38,%d,%s);WS.pause(false)})()"""%(w,sea,J,d,'5' if n=='Air-raid' else '1.5'))
        await g.fr(14,100); await g.shot('battles__'+n+'-1',frames=1)
        await g.ev("PH.cam(-2.2,.24,%d,%s)"%(d*(1.05 if n=='Titans-clash' else .72),'5' if n=='Air-raid' else '2')); await g.fr(9,100); await g.shot('battles__'+n+'-2',frames=1); await g.ev("WS.pause(true)")
      # orbit battle
      await g.ev("""(()=>{PH.clear();PH.site(5,0,3);const k=['corsair','warden','omega','corsair','hammer','rail','corsair'];for(const o of [0,1])k.forEach((x,i)=>PH.fl(x,(o?1:-1)*(5+(i%2)*2),(i-3)*3.4,o?Math.PI:0,o));PH.cam(-1.2,.3,30,View.ALT);WS.pause(false)})()"""); await g.fr(16,100); await g.shot('battles__Orbital-battle',frames=1); await g.ev("WS.pause(true)")
      # base with builders
      await g.ev("""(()=>{PH.clear();PH.site(0,0,4);PH.open(14);PH.b('power',-7,3);PH.b('power',-7,-3);PH.b('factory',0,6);PH.b('botfac',0,-6);PH.b('radar',7,4);PH.b('turret',8,-4);const s=PH.b('lance',0,0,0,false);s.prog=.5;const l=[[4,2],[4,-2],[-3.5,2.5],[-3.5,-2.5]].map(q=>PH.u('mender2',q[0],q[1],Math.atan2(-q[1],-q[0])));Sim.addF(0,'ofab',PH.s.w,PH.s.t);Sim.S.T[0].res.metal=1000;Sim.S.T[0].res.energy=2000;Sim.step(.05);Sim.exec(0,{a:'assist',ids:l.map(u=>u.id),id:s.id});PH.cam(1.2,.42,24,1.5);WS.pause(false)})()"""); await g.fr(22,100); await g.shot('battles__Building-a-superweapon',frames=1); await g.ev("WS.pause(true)")
      print(g.E); await g.b.close(); return
    if part=='doom':
      g=await Game().open(p); await g.ev("PH.clear();WS.__u([])")
      print(await g.ev('''(()=>{for(const t of Sim.S.T)t.next=1e9;const S=Sim.S,m=S.W.find(w=>w.moon&&w.parent===5)||S.W.find(w=>w.moon);window.M=m.id;window.TO=m.parent===5?5:4;window.CAM=null;PH.site(TO,0,3);for(const [x,y] of [[-6,-4],[6,-4],[-6,5],[6,5],[0,0]])PH.b(x>0?'factory':'power',x,y,1);View.focus(TO,PH.s.t,PH.s.R*2.2);m.smash={from:[...Sim.pos(m.id)],to:TO,t:37,dur:45,by:0};WS.pause(false);return [M,TO,S.W[TO].kind].join()})()'''))
      last=0
      for i,t in enumerate([3.5,6,7.3,8.2,9,10.5]):
        await g.fr(round((t-last)*10),100); last=t; await g.shot('doom__Falling-moon-%d'%(i+1),frames=1)
      print(await g.ev("[Sim.S.W[TO].dead,Sim.S.over&&Sim.S.over.why].join()"),g.E); await g.b.close(); return
    if part=='screens':
      g=await Game().open(p,fog=True); await g.ev("(()=>{Sim.S.auto=1;for(let i=0;i<20*60*8;i++){Sim.step(.05);Sim.drain();if(Sim.S.over)break}Sim.S.auto=0;View.resync();View.C.jump=0})()")
      print(await g.ev("[Sim.S.t,Sim.S.over&&1,Sim.S.U.filter(u=>u.o===0).length,Sim.S.B.filter(b=>b.o===0).length].join()"))
      T="const S=Sim.S,h=S.T[0].home;"
      async def look(tile,d): await g.ev("(()=>{%sWS.go(h,%s);View.C.dist=View.C.want=%d;View.C.jump=0})()"%(T,tile,d))
      await look("S.T[0].base",60); await g.shot('screens__Your-base',True,8)
      await look("S.T[0].base",34); await g.ev("(()=>{const b=Sim.S.B.find(b=>b.o===0&&b.k==='factory'&&b.prog>=1)||Sim.S.B.find(b=>b.o===0);WS.go(b.w,b.tile);View.C.dist=View.C.want=30;WS.__b(b.id)})()"); await g.shot('screens__Factory-selected',True,8)
      await g.ev("(()=>{const l=Sim.S.U.filter(u=>u.o===0&&Sim.U[u.k].dmg&&u.k!=='cmdr'&&u.w===Sim.S.T[0].home),c=l[0];const n=l.filter(u=>Sim.dist(u.w,u.p,c.p)<25);WS.go(c.w,c.tile);View.C.dist=View.C.want=48;WS.__u(n.map(u=>u.id))})()"); await g.shot('screens__Army-selected',True,8)
      await g.ev("WS.__u([])"); await look("S.T[0].base",110); await g.shot('screens__Whole-planet',True,8)
      await g.ev("View.system()"); await g.fr(20); await g.shot('screens__System-view',True,3)
      await look("S.T[0].base",60); await g.ev("Sim.S.over")
      await g.pg.keyboard.press('l'); await g.shot('screens__Match-history',True,12)
      print(g.E); await g.b.close(); return
    if part=='strikes':
      g=await Game().open(p); await g.ev("PH.clear();WS.__u([])")
      TGT="for(const [x,y] of [[-4,-3],[4,-3],[-4,4],[5,4]])PH.b(x>0?'factory':'power',x,y,1);for(let i=0;i<8;i++)PH.u(i%2?'tank':'heavy',-9+i*2.6,-8,0,1);"
      async def strike(n,w,js,times,cam):
        await g.ev("(()=>{PH.clear();for(const t of Sim.S.T)t.next=1e9;PH.site(%d,0,4);PH.open(12);Sim.S.see&&Sim.S.see.forEach(q=>q.forEach(a=>a&&a.fill&&a.fill(2)));%s;const h=PH.s;%s;PH.cam(%s);WS.pause(false)})()"%(w,TGT,js,cam)); last=0
        for i,t in enumerate(times):
          await g.fr(round((t-last)*10),100); last=t; await g.shot('strikes__%s-%d'%(n,i+1),frames=1); print(await g.ev("[Sim.S.over&&Sim.S.over.why,Sim.S.shots.length,Sim.S.B.length,Sim.S.U.length,window.R].join()"))
        await g.ev("WS.pause(true)")
      fire=lambda k,ex:"const b=Sim.addB(0,Sim.S.W.findIndex((q,i)=>i!==h.w&&q.kind==='rust'),%d,'%s',true);b.chg=1;b.am=1;window.R=%s"%(200,k,ex)
      await strike('Sunlance',4,fire('lance',"Sim.exec(0,{a:'lance',w:h.w,tile:h.t})"),[5.2,6.1,6.6],"1.1,.42,34,4"); print(await g.ev("R"))
      await strike('Meteors',5,fire('meteor',"Sim.exec(0,{a:'super',id:b.id,k:'meteor',w:h.w,tile:h.t})"),[6.4,7,7.6],"1.1,.4,36,5"); print(await g.ev("R"))
      await strike('Stasis',0,fire('stasis',"Sim.exec(0,{a:'super',id:b.id,k:'stasis',w:h.w,tile:h.t})"),[6.2,7.2],"1.1,.45,34,3"); print(await g.ev("R"))
      await strike('Gravity-well',2,fire('well',"Sim.exec(0,{a:'super',id:b.id,k:'well',w:h.w,tile:h.t})"),[7,10],"1.1,.5,30,2"); print(await g.ev("R"))
      await strike('Nuke',4,"Sim.S.nukes.push({id:Sim.S.nid++,o:0,from:h.w,ft:150,to:h.w,tt:h.t,t:0,dur:4})",[3.2,4.3,5,6.2],"1.1,.34,44,8")
      print(g.E); await g.b.close(); return

asyncio.run(main())
