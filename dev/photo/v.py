import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game().open(p); await g.ev("PH.clear();WS.__u([])")
    async def s(n,js,fr=6): await g.ev("(()=>{%s})()"%js); await g.shot(n,frames=fr)
    await s('v_cmdr',"PH.clear();PH.site(5,0,3);PH.open(6);const u=Sim.S.U.find(u=>u.k==='cmdr'&&u.o===0);u.w=PH.s.w;u.p=PH.p(0,0);u.tile=PH.s.t;u.ord=null;PH.dir(u,.7);PH.cam(1.15,.18,9.5,1.9);")
    await s('v_thunder',"PH.clear();PH.site(1,0,3);PH.open(6);PH.u('x02',0,0,.6);PH.u('tank',6,3,.6);PH.cam(1.15,.3,20,9)")
    await s('v_goliath',"PH.clear();PH.site(1,0,3);PH.open(6);PH.u('x00',0,0,.6);PH.u('tank',6,3,.6);PH.u('tank',7.5,-1,.6);PH.cam(1.15,.2,22,4)")
    await s('v_widow',"PH.clear();PH.site(4,0,3);PH.open(6);PH.u('x01',0,0,.6);PH.cam(1.15,.2,20,4)")
    await s('v_tanks',"PH.clear();PH.site(4,0,3,1);PH.open(7);PH.u('tank',0,0,.6);PH.u('heavy',-3.2,1.2,.6);PH.u('arty',2.6,-1.4,.6);PH.cam(1.2,.27,8,.8)")
    await s('v_bots',"PH.clear();PH.site(5,0,3);PH.open(7);PH.u('bot',0,0,.6);PH.u('bot',-1.3,.2,.6);PH.u('brute',1.8,-.6,.6);PH.u('gren',-2.4,.7,.6);PH.cam(1.2,.22,6,.9)")
    await s('v_fact',"PH.clear();PH.site(0,0,3);PH.open(8);PH.b('factory',0,0);PH.b('turret',5,2);PH.b('port',-5,-2);PH.cam(1.2,.34,17,1.6)")
    await s('v_ship',"PH.clear();PH.site(5,0,3);PH.fl('omega',0,0,.6);PH.cam(1.25,.35,13,View.ALT)")
    await g.ev("(()=>{PH.clear();for(const t of Sim.S.T)t.next=1e9;PH.site(4,0,4);PH.open(9);const k='tank heavy tank arty flak2 tank ram buggy'.split(' ');for(const o of [0,1])for(let r=0;r<2;r++)k.forEach((x,i)=>PH.u(x,(o?1:-1)*(6.5+r*3),(i-3.5)*2.7,o?Math.PI:0,o));for(const u of Sim.S.U)u.auto=0;PH.cam(-1.15,.38,28,1.5);WS.pause(false)})()")
    await g.fr(16,100); await g.shot('v_battle',frames=1); await g.fr(8,100); await g.ev("PH.cam(-2.2,.22,20,2)"); await g.shot('v_battle2',frames=1)
    await g.ev("WS.pause(true);window.CAM=null;View.focus(5,PH.site(5,0,2).t,PH.s.R*2.3);View.C.dist=View.C.want=PH.s.R*2.3;View.C.jump=0"); await g.shot('v_planet',frames=8)
    print(g.E); await g.b.close()
asyncio.run(main())
