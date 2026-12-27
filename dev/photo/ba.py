import sys;sys.path.insert(0,'/tmp/ph')
import lib,base64,io
from lib import *
from PIL import Image,ImageDraw,ImageFont
P=[('u','scout'),('u','flame'),('u','ram'),('u','nuketank'),('u','brute'),('u','aabot'),('u','under'),('u','fabcar2'),('u','bomb2'),('u','fight2'),('u','dread'),('u','nsub'),('f','corsair'),('f','hammer'),('f','omega'),('f','warden'),('b','radar'),('b','geo'),('b','vehadv'),('b','aa'),('b','well'),('b','stasis'),('b','node'),('b','ragna')]
JS=r"""(L)=>{const T=THREE,w=320,h=270,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(w*8,h*3);R.setClearColor('#20262b');R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.5;Models.setDetail(2);R.setScissorTest(true);const cam=new T.PerspectiveCamera(24,w/h,.1,200);L.forEach(([k,n],i)=>{const x=i%8,y=2-(i/8|0);R.setViewport(x*w,y*h,w,h);R.setScissor(x*w,y*h,w,h);const s=new T.Scene();s.add(new T.HemisphereLight('#cfe0f4','#6a5c50',1.7));const d=new T.DirectionalLight('#ffeedd',4.5);d.position.set(3,6,5);s.add(d);const G=new T.Group(),m=k==='b'?Models.bld(n,0):{g:k==='u'?Models.unit(n,0):Models.ship(n,0)};G.add(new T.Mesh(m.g,Models.mat));if(m.m){const q=new T.Mesh(m.m,Models.mat);q.position.set(...m.a.slice(0,3));G.add(q)}R.clippingPlanes=k==='b'?[new T.Plane(new T.Vector3(0,1,0),0)]:[];const b=new T.Box3().setFromObject(G);if(k==='b')b.min.y=0;const c=b.getCenter(new T.Vector3()),r=b.getSize(new T.Vector3()).length()/2;s.add(G);cam.position.set(c.x+Math.sin(.75)*r*4.2,c.y+r*2.3,c.z+Math.cos(.75)*r*4.2);cam.lookAt(c);R.render(s,cam)});return [R.domElement.toDataURL('image/png'),L.map(([k,n])=>(k==='u'?Sim.U:k==='f'?Sim.F:Sim.B)[n].name)]}"""
async def main():
  async with async_playwright() as p:
    I=[]
    for G in ['/tmp/g120/game/','/home/claude/worldsmith/game/']:
      lib.G=G; g=await Game(g=None).open(p); d,N=await g.pg.evaluate(JS,P); I.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB')); print(g.E); await g.b.close()
  f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
  W,H=320,270; o=Image.new('RGB',(W*8,(H*2+44)*3+10),'#14181c'); D=ImageDraw.Draw(o)
  for r in range(3):
    y=r*(H*2+44)
    for c in range(8): D.text((c*W+12,y+12),N[r*8+c],fill='#fff',font=f(20))
    for k in (0,1):
      o.paste(I[k].crop((0,r*H,W*8,r*H+H)),(0,y+44+k*H)); D.text((10,y+50+k*H),['12.0','12.1'][k],fill=['#c98','#7cf'][k],font=f(18))
  o.save('/tmp/ph/Worldsmith 12.1 before and after.png'); o.resize((1920,o.height*3//4)).save('/tmp/ph/ba.jpg',quality=88)
asyncio.run(main())
