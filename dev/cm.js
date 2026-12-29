const Sim=require('/home/claude/worldsmith/game/sim.js');let far=[],near=0,n=0,dead=[];
for(const seed of [3,8,15,22]){const S=Sim.create({seed,mode:'war',teams:[{level:'normal'},{level:'hard'}]});S.land&&0;let mx=[0,0];
while(!S.over&&S.t<1500){Sim.step(.05);Sim.drain();if(S.n%20==0)for(let T=0;T<2;T++){const c=Sim.cmdr(T);if(!c)continue;const P=Sim.geo(S.W[c.w].f).P,d=Sim.dist(c.w,c.p,P[S.T[T].base]);mx[T]=Math.max(mx[T],d);far.push(d);n++;if(S.U.some(u=>u.w===c.w&&!u.gone&&Sim.foes(u.o,T)&&Sim.U[u.k].dmg&&u.k!=='cmdr'&&Sim.dist(c.w,u.p,c.p)<12))near++;}}
console.log(seed,Math.round(S.t),!!S.over,mx.map(x=>x.toFixed(0)))}
far.sort((a,b)=>a-b);console.log('median',far[far.length>>1].toFixed(1),'p95',far[far.length*.95|0].toFixed(1),'enemy close %',(100*near/n).toFixed(1));
