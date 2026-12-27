# outline sheet: every model in solid black, from the usual camera height
import sys;sys.path.insert(0,'/tmp/ph')
from lib import *
import base64
out=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'black'
JS=r"""(mode)=>{const T=THREE,W=1920,cw=160,ch=mode==='black'?120:150,U=Sim.U,B=Sim.B,F=Sim.F;const L=[];
for(const k in U){if(U[k].titan)continue;try{const g=Models.unit(k,0);g&&L.push(['u',k,U[k].name,g])}catch(e){L.push(['u',k,'!'+k,null])}}
for(const t of Sim.S.T[0].titans)L.push(['u','titan',t.name,Models.titan(t,0)]);
for(const k in F){try{L.push(['f',k,F[k].name,Models.ship(k,0)])}catch(e){L.push(['f',k,'!'+k,null])}}
for(const k in B){try{const m=Models.bld(k,0);L.push(['b',k,B[k].name,m.g,m])}catch(e){L.push(['b',k,'!'+k+e.message.slice(0,20),null])}}
const cols=12,rows=Math.ceil(L.length/cols),R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(cw*cols,ch*rows);R.setClearColor(mode==='black'?'#cfd3d6':'#4b5a3c');if(mode!=='black'){R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1}
const c2=document.createElement('canvas');c2.width=cw*cols;c2.height=ch*rows;const g=c2.getContext('2d');R.localClippingEnabled=true;const cam=new T.PerspectiveCamera(24,cw/ch,.1,200),black=new T.MeshBasicMaterial({color:'#000'});R.setScissorTest(true);const tri={};
L.forEach((l,i)=>{const x=i%cols,y=rows-1-(i/cols|0);R.setViewport(x*cw,y*ch,cw,ch);R.setScissor(x*cw,y*ch,cw,ch);const s=new T.Scene();R.clippingPlanes=l[0]==='b'?[new T.Plane(new T.Vector3(0,1,0),0)]:[];if(mode!=='black'){s.add(new T.HemisphereLight('#b9cbe0','#463a30',.9));const d=new T.DirectionalLight('#ffe9cc',3.4);d.position.set(4,6,3);s.add(d)}
if(l[3]){const G=new T.Group();const add=(q,p)=>{const m=new T.Mesh(q,mode==='black'?black:Models.mat);if(p)m.position.set(p[0],p[1],p[2]);G.add(m)};add(l[3]);if(l[4]&&l[4].m)add(l[4].m,l[4].a);const bb=new T.Box3().setFromObject(G),c=bb.getCenter(new T.Vector3()),r=bb.getSize(new T.Vector3()).length()/2;tri[l[1]]=l[3].attributes.position.count/3|0;s.add(G);cam.position.set(c.x+Math.sin(.75)*r*4.3,c.y+r*2.9,c.z+Math.cos(.75)*r*4.3);cam.lookAt(c)}R.render(s,cam)});
g.drawImage(R.domElement,0,0);g.font='11px sans-serif';g.fillStyle=mode==='black'?'#a02010':'#fff';L.forEach((l,i)=>g.fillText(l[2]+' '+(tri[l[1]]||''),i%cols*cw+3,(i/cols|0)*ch+11));return c2.toDataURL('image/jpeg',.88)+'|'+Object.keys(Models).join()+'|'+Object.keys(Models.bld('factory',0)).join()}"""
async def main():
  async with async_playwright() as p:
    g=await Game().open(p); d=await g.pg.evaluate(JS,mode); a=d.split('|'); open(out,'wb').write(base64.b64decode(a[0].split(',')[1])); print(a[1:],g.E); await g.b.close()
asyncio.run(main())
