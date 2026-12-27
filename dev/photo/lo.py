import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
async def main():
  async with async_playwright() as p:
    g=await Game().open(p)
    print(await g.ev("""(()=>{Models.setDetail(2);const n=g=>g?g.attributes.position.count/3:0;let H=0,L=0,out=[],worst=[];const add=(k,h,l)=>{H+=h;L+=l;worst.push([k,h|0,l|0]);if(l<20)out.push('THIN '+k+l)};
    for(const k in Sim.U)if(!Sim.U[k].titan)add(k,n(Models.unit(k,0)),n(Models.low('u',k,0)));for(const k in Sim.F)add(k,n(Models.ship(k,0)),n(Models.low('f',k,0)));for(const k in Sim.B){const a=Models.bld(k,0),b=Models.low('b',k,0);add(k,n(a.g)+n(a.m),n(b.g)+n(b.m))}
    for(const t of Sim.S.T[0].titans)add(t.name,n(Models.titan(t,0)),n(Models.low('t',t,0)));worst.sort((a,b)=>b[1]-a[1]);let bad=[];for(const k in Sim.U){if(Sim.U[k].titan)continue;const a=Models.unit(k,0).attributes.position.array;for(const x of a)if(!isFinite(x)){bad.push(k);break}}
    return JSON.stringify({H,L,ratio:L/H,out,bad,top:worst.slice(0,22),lowtop:worst.slice().sort((a,b)=>b[2]-a[2]).slice(0,10)})})()"""),g.E); await g.b.close()
asyncio.run(main())
