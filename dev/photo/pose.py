# pose sheet: each row is one model, each column one set of the numbers the shader reads
import sys;sys.path.insert(0,'/tmp/ph')
import lib,base64
from lib import *
JS=r"""(L)=>{const T=THREE,w=240,h=210,cols=8,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(w*cols,h*L.length);R.setClearColor('#39424a');R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.4;Models.setDetail(2);R.setScissorTest(true);const cam=new T.PerspectiveCamera(24,w/h,.1,300);
L.forEach(([k,n,az,P],r)=>P.forEach((p,c)=>{const x=c*w,y=(L.length-1-r)*h;R.setViewport(x,y,w,h);R.setScissor(x,y,w,h);const s=new T.Scene();s.add(new T.HemisphereLight('#cfe0f4','#6a5c50',1.5));const d=new T.DirectionalLight('#ffeedd',4);d.position.set(3,6,4);s.add(d);
const M=k==='b'?Models.bld(n,0):{g:k==='t'?Models.titan(Sim.S.T[0].titans[n],0):k==='u'?Models.unit(n,0):Models.ship(n,0)};const one=(g,o,q)=>{const G=new T.BufferGeometry();for(const a in g.attributes)G.setAttribute(a,g.attributes[a]);G.setAttribute('iA',new T.InstancedBufferAttribute(new Float32Array(q.slice(0,4)),4));G.setAttribute('iB',new T.InstancedBufferAttribute(new Float32Array(q.slice(4)),4));const m=new T.InstancedMesh(G,Models.mat,1);m.frustumCulled=false;m.setMatrixAt(0,new T.Matrix4().makeTranslation(...o));s.add(m)};one(M.g,[0,0,0],p);if(M.m){const q=[...p];q[1]=0;one(M.m,M.a.slice(0,3),q)}
M.g.computeBoundingBox();const b=M.g.boundingBox.clone();if(k==='b'){b.min.y=0;R.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),0)]}else R.clippingPlanes=[];const C=b.getCenter(new T.Vector3()),q=b.getSize(new T.Vector3()).length()/2;cam.position.set(C.x+Math.sin(az)*q*4.4,C.y+q*1.6,C.z+Math.cos(az)*q*4.4);cam.lookAt(C);R.render(s,cam)}));return R.domElement.toDataURL('image/jpeg',.9)}"""
W=[[0,i*.785,0,1,0,0,i*.785,0] for i in range(8)]
A=[[0]*8,[.7,0,0,0,0,0,0,0],[2.4,0,1,0,0,0,0,0],[0,0,0,0,0,.35,0,0],[0,0,0,0,0,.6,0,0],[0,0,0,0,0,.8,0,0],[0,0,0,0,0,1,0,0],[-1.2,0,.6,0,0,.5,.6,0]]
H=[[0,0,0,0,x,0,0,0] for x in (0,.2,.4,.6,.8,1)]+[[0,.6,0,0,.5,.3,0,0],[0,1,0,0,1,.8,0,0]]
sets={'walk':[['u','bot',1.2,W],['u','cmdr',1.2,W],['u','under',1.2,W],['t',0,1.2,W],['t',1,1.0,W],['u','crawl',.9,W]],'aim':[['u','tank',.8,A],['u','heavy',.8,A],['u','brute',.8,A],['u','mender',.8,A],['u','dread',.9,A],['t',0,.6,A]],'heat':[['b',k,.6,H] for k in 'power stasis lance silo botfac factory ragna dome'.split()]}
async def main():
  async with async_playwright() as p:
    g=await Game(g=None).open(p); g.pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:600]))
    for n in sys.argv[1:]: open(f'/tmp/ph/p_{n}.jpg','wb').write(base64.b64decode((await g.pg.evaluate(JS,sets[n])).split(',')[1]))
    print(g.E); await g.b.close()
asyncio.run(main())
