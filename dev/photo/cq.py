import asyncio,sys
sys.path.insert(0,'/tmp/ph')
import lib; lib.G='/home/claude/worldsmith/game/'
from lib import *
W=int(sys.argv[1]) if len(sys.argv)>1 else 1440; H=int(sys.argv[2]) if len(sys.argv)>2 else 860
async def main():
  async with async_playwright() as p:
    g=await Game(W,H,"{res:.75,shadow:1,model:1,ground:1,fx:.6,deco:.5,sky:0,bloom:0,anim:1}").open(p,seed=18,play=False,fog=True)
    pg=g.pg; ck=lambda s: g.ev(f"(()=>{{const e=document.querySelector(`{s}`);if(!e)return 'none '+`{s}`;e.dispatchEvent(new MouseEvent('click',{{bubbles:true}}));return ''}})()")
    async def sc(n): await pg.screenshot(path=f'/tmp/ph/raw/{n}.png',timeout=180000)
    over="(()=>{const b=document.querySelector('#menu .body');return [b.scrollWidth-b.clientWidth,b.scrollHeight-b.clientHeight,document.documentElement.scrollWidth-innerWidth]})()"
    print(await ck('[data-v=setup]')); await sc('cq0'); print('setup',await g.ev(over))
    print(await ck('[data-a=go][data-v=war]')); await sc('cq1'); print('new',await g.ev(over)); 
    print(await ck('[data-a=wstart][data-v=general]'), await ck('[data-a=wbegin]')); 
    await g.ev("(()=>{const c=JSON.parse(localStorage['ws-conquest']);c.seed=7;localStorage['ws-conquest']=JSON.stringify(c)})()"); print(await ck('[data-a=go][data-v=setup]'),await ck('[data-a=go][data-v=war]'))
    await sc('cq2'); print('map',await g.ev(over), await g.ev("document.querySelector('.winfo').innerText"))
    print(await ck('[data-a=wgo]')); await g.fr(4); print(await g.ev("[WS.Game.playing,Sim.S.T.map(t=>t.name+':'+t.side+':'+t.level+':'+JSON.stringify(t.mod||0)).join(' | '),JSON.stringify(WS.Game.wrap().camp),(Sim.S.T[0].lock||[]).length]"))
    await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain()})()"); await g.fr(12,200); await sc('cq3')
    # leave, come back, continue
    await g.ev("WS.Game.quit()"); print(await ck('[data-a=go][data-v=war]')); print(await g.ev("document.querySelector('.acts').innerText")); print(await ck('[data-a=wgo]')); await g.fr(3); print('back', await g.ev("[WS.Game.playing,Sim.S.t>5,JSON.stringify(WS.Game.wrap().camp)]"))
    # win: rivals fall
    await g.ev("Sim.S.T.forEach((t,i)=>{if(t.side)Sim.S.U.filter(u=>u.o===i&&u.k==='cmdr').forEach(u=>{Sim.exec(i,{a:'resign'})})})"); print(await g.ev("JSON.stringify(Sim.S.over)")); await g.fr(4); await pg.wait_for_timeout(4200); await g.fr(2); await sc('cq4'); print(await g.ev("document.querySelector('#menu .sheet').innerText.slice(0,200)"))
    print(await ck('.acts [data-a=go]')); await sc('cq5'); print('offer',await g.ev(over)); print(await ck('[data-a=wpick]')); print(await g.ev("localStorage['ws-conquest']")); await sc('cq6')
    # all places full
    await g.ev("(()=>{const c=JSON.parse(localStorage['ws-conquest']);c.cards=['rate','eco','walls','cdr','vehH'];c.won=[0,1,2,4];c.pend={i:4,l:['bot1','slot','titan']};localStorage['ws-conquest']=JSON.stringify(c)})()"); await ck('[data-a=go][data-v=setup]'); await ck('[data-a=go][data-v=war]'); print(await ck('[data-a=wpick][data-v=titan]')); await sc('cq7'); print(await ck('[data-a=wdrop]')); print(await g.ev("localStorage['ws-conquest']"))
    # proving ground
    await ck('[data-a=go][data-v=setup]'); print(await ck('[data-a=range]')); await g.fr(3); await g.ev("(()=>{Net.send({a:'land',tile:Sim.S.T[0].base});for(let i=0;i<120;i++)Sim.step(.05);Sim.drain()})()"); await g.fr(16,200)
    print(await ck('[data-a=sown][data-v="1"]'),await ck('[data-a=snum][data-v="5"]'),await ck('[data-a=skind][data-v=vehicles]')); await g.fr(3,200); print(await ck('#sand [data-a=sput][data-v=tank]')); await g.fr(2,200)
    print(await g.ev(f"[WS.mode&&WS.mode.k,(WS.click({W}*.55,{H}*.4),Sim.S.U.filter(u=>u.o===1&&u.k==='tank').length)]")); print(await ck('[data-a=skind][data-v=big]')); await g.fr(3,200); print(await ck('#sand [data-a=sput][data-v=goliath]')); print(await g.ev(f"(WS.click({W}*.62,{H}*.35),Sim.S.U.filter(u=>u.k[0]==='x').map(u=>u.k+u.o).join())")); await g.fr(8,200); await sc('cq8')
    print(await g.ev("[...document.querySelectorAll('#sand,#ctx,#cmd,#map,#top,#goal,#feed,#loc,#idle')].map(e=>{const r=e.getBoundingClientRect();return e.id+':'+[r.left,r.top,r.right,r.bottom].map(Math.round)}).join(' ')"))
    for k in ['bots','air','ships','orbit','eco','guns','big']: await ck(f'[data-a=skind][data-v={k}]'); await g.fr(2,200); print(k,await g.ev("[...document.querySelectorAll('#sand .sgrid button')].map(b=>b.title+(b.firstChild.src?'':'!')).join(', ')"))
    for d in ['calm','free','fog']: await ck(f'[data-a=sdo][data-v={d}]')
    await g.fr(6,200); print(await g.ev("[Sim.S.calm,Sim.S.free,Sim.S.fog]")); await sc('cq9'); print(g.E)
asyncio.run(main())
