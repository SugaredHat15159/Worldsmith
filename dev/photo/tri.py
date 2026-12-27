import sys;sys.path.insert(0,'/tmp/ph')
import lib
from lib import *
lib.G=sys.argv[1]
async def main():
  async with async_playwright() as p:
    g=await Game(1920,1080,g=None).open(p,fog=True); await g.ev("(()=>{Sim.S.auto=1;for(let i=0;i<9600&&!Sim.S.over;i++){Sim.step(.05);Sim.drain()}Sim.S.auto=0;View.resync();View.C.jump=0})()")
    for d in (30,52,75,110):
      await g.ev("(()=>{const S=Sim.S,h=S.T[0].home;WS.pause(true);WS.go(h,S.T[0].base);View.C.dist=View.C.want=%d;View.C.jump=0})()"%d); await g.fr(5)
      a=await g.ev("View.info.triangles"); await g.fr(1); b=await g.ev("View.info.triangles"); print("frames",a,b)
      print(d,await g.ev("""(()=>{const o={},add=(k,m)=>{const g=m.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(m.isInstancedMesh?m.count:1);if(n<1)return;const q=o[k]||(o[k]=[0,0]);q[0]+=n|0;if(m.castShadow)q[1]+=n|0};
      const inU=new Set();View.scene.traverseVisible(m=>{if(!m.isMesh)return;const vis=m.visible;const root=View.W3.find(w=>{let p=m;while(p){if(p===w.root)return true;p=p.parent}return false});let k=root?(root.m===m?'ground':root.water===m?'sea':root.cloud===m?'cloud':m.isInstancedMesh?'scenery':'planet other '+root.w.kind):m.isInstancedMesh?(m.hi||m.act?(m.act&&!m.hi?'buildings':'units'):'other inst'):'misc';if(root&&root.w.id!==View.C.w)k='other worlds';add(k,m)});return JSON.stringify([View.info,o,Sim.S.U.length,Sim.S.B.length])})()"""),flush=True)
    await g.b.close()
asyncio.run(main())
