const Sim=require(process.argv[2]+'/game/sim.js');const S=Sim.create({seed:+process.argv[3]||368,mode:'war',events:false,land:true,start:'same',system:'random',teams:[{level:'normal'},{level:'normal'}]});
for(let m=1;m<=11;m++){while(S.t<m*60){Sim.step(.05);Sim.drain()}
const T=0,t=S.T[T],c={},p=[],q={};for(const b of S.B)if(b.o===T){if(b.prog>=1){c[b.k]=(c[b.k]||0)+1;if(b.q&&b.q.length)q[b.k+':'+b.q[0].k]=(q[b.k+':'+b.q[0].k]||0)+1}else p.push(b.k+Math.round(b.prog*100)+(b.pw?'+':''))}
const u={};for(const x of S.U)if(x.o===T)u[x.k]=(u[x.k]||0)+1;const fb=S.U.filter(x=>x.o===T&&Sim.POW[x.k]&&x.k!=='cmdr');
console.log(m,'sup',(t.sup??1).toFixed(2),'E',(t.res.energy/1000|0)+'k +'+(t.inE|0)+' -'+(t.wantE|0),'M',t.res.metal|0,'+'+(t.inM|0),'-'+(t.wantM|0),'| B',JSON.stringify(c).replace(/"/g,''),'| P',p.join(' '),'| Q',JSON.stringify(q).replace(/"/g,''),'| U',JSON.stringify(u).replace(/"/g,''),'idle fabs',fb.filter(x=>!x.wk&&!(x.jobs||[]).length).length+'/'+fb.length,'lost',t.lost)}
