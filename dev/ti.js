const Sim=require(process.argv[2]);let out=[];
for(const seed of [18,19,20,21]){for(const k of ['x00','x01','x02']){const S=Sim.create({seed,mode:'war',start:'same',events:false,system:'random',teams:[{human:true},{human:true}]});const h=S.T[0].home;
const P=Sim.geo(S.W[h].f).P,b=S.T[0].base;for(const t of S.T)t.next=1e9;const c=Sim.cmdr(0);
const st=S.W[h].main.filter(t=>S.W[h].type[t]<4&&Sim.dist(h,P[t],P[b])>12)[0];const u=Sim.addU(0,k,h,st);u.auto=0;Sim.step(.05);const T=S.W[h].main.filter(t=>S.W[h].type[t]<4&&!S.W[h].occ[t]&&Math.abs(Sim.dist(h,P[t],P[b])-40)<3)[3];Sim.exec(0,{a:'order',ids:[u.id],w:h,tile:T});let n=0,L=0,q=[...u.p],d0=Sim.dist(h,u.p,P[T]);for(;n<2400&&Sim.dist(h,u.p,P[T])>5;n++){Sim.step(.05);L+=Sim.dist(h,u.p,q);q=[...u.p]}out.push([seed,Sim.U[k].name,Sim.U[k].sp,(L/(n*.05)).toFixed(2),d0.toFixed(0),n<2400?'arrived':'FAILED '+Sim.dist(h,u.p,P[T]).toFixed(0)].join(' '))}}
console.log(out.join('\n'));
