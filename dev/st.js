const S=require('/home/claude/worldsmith/game/sim.js');const [,,sk='normal',n='1',max='1800',seed='3',kind='terra']=process.argv;
const s=S.create({seed:+seed,land:true,fog:true,stand:{skill:sk,goal:0,kind},teams:Array.from({length:+n},()=>({human:true}))});s.auto=1;let w=-1,t0=Date.now(),mx=0;
while(s.t<+max&&!s.over){const a=performance.now();S.step(.05);S.drain();mx=Math.max(mx,performance.now()-a);if(s.st.n!==w){w=s.st.n;console.log('wave',w,'t',s.t|0,'left',S.waveLeft(),'own',s.U.filter(u=>!s.T[u.o].horde).length,s.B.length,'inM',s.T[0].inM|0,'max ms',mx|0);mx=0}}
console.log(s.over,s.t|0,s.U.length,s.X.length,'secs',(Date.now()-t0)/1000);
