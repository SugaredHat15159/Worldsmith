// new brain against old brain, both sides swapped
const dir=process.argv[2],N=+process.argv[3],off=+process.argv[4]||0,start=process.argv[5]||'same',Sim=require(dir+'/game/sim.js');let W=[0,0,0];
for(let i=off;i<off+N;i++){const o=i%2,S=Sim.create({seed:300+(i>>1)*41,mode:'war',events:false,land:true,start,system:'random',teams:[{level:'normal'},{level:'normal'}]});if(process.argv[6]!=='x')S.T[o].old=1;const c={};let t0=Date.now(),fb=0,mx=0;
 while(!S.over&&S.t<3900){const a=process.hrtime.bigint();Sim.step(.05);const d=Number(process.hrtime.bigint()-a)/1e6;if(d>mx)mx=d;Sim.drain();if(S.n%40===0)for(const g of S.T[1-o].gr||[])c[g.k+g.id]=1;if(!fb&&S.T.some(t=>t.lost))fb=S.t}
 const w=S.over?S.T.findIndex(t=>t.side===S.over.side):-1;W[w<0?2:w===o?1:0]++;const k={};for(const x in c){const q=x.replace(/\d+/,'');k[q]=(k[q]||0)+1}
 console.log(i,w<0?'draw':w===o?'OLD':'NEW',(S.t/60).toFixed(1),'fb',(fb/60).toFixed(1),JSON.stringify(k),'lost',S.T.map((t,j)=>(j===o?'old':'new')+t.lost+'/'+t.kills).join(' '),'ms',((Date.now()-t0)/S.n).toFixed(2),'max',mx.toFixed(0))}
console.log('new',W[0],'old',W[1],'draw',W[2]);
