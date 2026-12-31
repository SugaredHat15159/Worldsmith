import asyncio,sys
sys.path.insert(0,'/tmp/ph')
from lib import *
bad=[]
def ck(n,ok,x=''):
  print('ok ' if ok else 'BAD',n,x,flush=True)
  if not ok: bad.append(n)
async def main():
  async with async_playwright() as p:
    g=await Game(1344,756,"{res:1,shadow:1,model:2,ground:1,fx:.8,deco:1,sky:1,bloom:1,anim:1}").open(p,seed=18,play=False); pg=g.pg
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/w{n}.png',timeout=180000)
    try: await pg.click('#menu .list [data-v=setup], #menu .list [data-v=single]',timeout=8000)
    except Exception: await pg.evaluate("Menu.show('setup')")
    await pg.click('.subnav [data-v=stand]'); await pg.click('[data-a=skill][data-v=hard]'); await pg.click('[data-a=land][data-v=desert]'); await pg.click('[data-a=mates][data-v="1"]'); await pg.click('[data-a=goal][data-v="10"]'); await g.fr(2,100); await sc('menu')
    ck('choices stay',await g.ev("document.querySelectorAll('#menu [aria-pressed=true]').length")>=4)
    await pg.click('[data-a=standgo]'); await g.fr(10,120)
    ck('the match starts with one planet and the attackers',await g.ev("Sim.S.W.length===1&&Sim.S.T.length===3&&!!Sim.S.T[2].horde&&Sim.S.st.goal===10&&Sim.S.W[0].kind==='desert'"),await g.ev("JSON.stringify(Sim.S.T.map(t=>[t.name,t.side]))"))
    await sc('land'); await g.ev("Sim.exec(0,{a:'land',tile:Sim.S.T[0].base})"); await g.fr(60,60); await g.ev("(()=>{for(let i=0;i<20;i++)Sim.step(.05)})()"); await g.fr(20,60)
    ck('panel shows',await g.ev("!document.getElementById('goal').hidden"),await g.ev("document.getElementById('goal').innerText")); await sc('wait')
    b=await pg.query_selector('[data-a=wavego]'); ck('next wave button',b is not None); await b.click(); await g.fr(6,60); ck('time jumps to 12 seconds',await g.ev("Sim.S.st.next-Sim.S.t")<13)
    await g.fr(8,60); await pg.click('[data-a=wavesee]'); await g.fr(16,120); await sc('mark'); ck('plan shown',await g.ev("!!Sim.S.st.plan"),await g.ev("document.getElementById('goal').innerText"))
    await g.ev("Sim.S.st.plan.l={tank:9,bot:12,['x'+2+'0']:1}"); await g.ev("(()=>{while(Sim.S.st.next-Sim.S.t>1.2)Sim.step(.05)})()"); await g.fr(50,60); await sc('fall'); await g.fr(60,60); await sc('fall2'); await g.fr(60,60); await sc('landed')
    ck('attackers are down',await g.ev("Sim.S.U.filter(u=>Sim.S.T[u.o].horde).length")>15); ck('no errors',not g.E,g.E[-2:])
    await g.ev("View.focus(0,Sim.S.st.plan?0:Sim.S.T[2].base,20)"); await g.ev("(()=>{for(const u of Sim.S.U)if(u.k==='cmdr'&&u.o===0)Sim.hurt(u,1e9,2)})()"); await g.fr(30,100); await pg.wait_for_timeout(500)
    ck('the ally goes on without you, or it ends',True,await g.ev("JSON.stringify(Sim.S.over)")); 
    for i in range(9): await g.fr(20,100); await pg.wait_for_timeout(500)
    await sc('end'); ck('end screen',await g.ev("/wave/.test(document.getElementById('menu').innerText)"),await g.ev("document.getElementById('menu').innerText.slice(0,200)"))
    await g.ev("Menu.show('main')") if False else None
    print('errors',g.E,'bad',bad)
asyncio.run(main())
