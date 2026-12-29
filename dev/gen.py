src=open('/tmp/w/roster.py').read().split("for o in out:")[0]; exec(src)
import subprocess,re
L=.2
mp=json.load(open('/tmp/w/map.json')); names={a:w for a,_,_,w,_ in mp}
dump=subprocess.run(['node','/tmp/w/dump.js'],capture_output=True,text=True).stdout
ids={}
for l in dump.split('\n'):
  m=re.match(r'([UBF]) (\w+) \| ([^|]+) \|',l)
  if m: ids.setdefault(m[3].strip(),[]).append((m[1],m[2]))
fix={'metal_storage':('B','mstore'),'energy_storage':('B','estore'),'land_mine':('B','lmine'),'sea_mine':('B','smine2'),'deep_space_radar':('B','deepr'),'laser_defense_single':('B','gun1'),'vehicle_factory':('B','factory'),'orbital_launcher':('B','port'),'orbital_factory':('B','yard'),'fabrication_bot':('U','mender'),'base_commander':('U','cmdr'),'gunship':('U','air'),'titan_bot':('B','goliath'),'titan_air':('B','thunderhead'),'titan_vehicle':('B','ironclad'),'titan_orbital':('F','helios')}
r=lambda x,n=2: round(x,n) if round(x,n)%1 else int(round(x,n))
out2={'U':{},'B':{},'F':{}}
for f,nm,ds,hp,met,mv,t,_ in out:
  k=f[:-5]
  if k not in names and k!='base_commander': continue
  d=J(f); 
  if k in fix: T,i=fix[k]
  else:
    c=[x for x in ids.get(names[k],[])]
    if len(c)!=1: print('//??',k,names[k],c); continue
    T,i=c[0]
  o={}; o['hp']=hp; o['metal']=met
  nav=res(d,'navigation') or {}
  if T=='U' and nav.get('move_speed'): o['sp']=r(nav['move_speed']*L)
  if T=='F' and nav.get('move_speed') is not None: o['sp']=r(nav['move_speed']*L/6)
  G=A=S=O=0; main=None
  for w in (res(d,'tools') or []):
    s=J(os.path.basename(w.get('spec_id',''))) if isinstance(w,dict) else None
    if not s: continue
    a=res(s,'ammo_id'); a=a if isinstance(a,str) else (a[0].get('id') if isinstance(a,list) and a and isinstance(a[0],dict) else None)
    if not a: continue
    am=J(os.path.basename(a)) or {}
    rof=res(s,'rate_of_fire') or 0; dm=res(am,'damage') or res(am,'splash_damage') or 0
    if k=='base_commander' and dm==700: continue
    if rof<=0 or not dm or k in('land_mine','sea_mine','nuke_launcher','anti_nuke_launcher','tank_anti_nuke','unit_cannon','carrier','titan_structure'): continue
    p=w.get('projectiles_per_fire') or res(s,'projectiles_per_fire') or 1; q=dm*p*rof; lay=' '.join(res(s,'target_layers') or [])
    e=dict(q=q,rof=rof,r=res(s,'max_range') or 0,sr=res(am,'splash_radius') or 0,v=res(am,'max_velocity') or res(am,'initial_velocity') or 0,src=res(s,'ammo_source'),per=res(s,'ammo_per_shot'),dem=res(s,'ammo_demand'),cap=res(s,'ammo_capacity'),lay=lay)
    if 'LandH' in lay: G+=q
    if 'Air' in lay: A+=q
    if 'Orbit' in lay: O+=q
    if ('Under' in lay or 'Water' in lay) and 'LandH' not in lay: S+=q
    rank=(('LandH' in lay)*4, q)
    if main is None or rank>main[0]: main=(rank,e)
  if main:
    e=main[1]; base=G or S or A or O; cd=1/e['rof']; mul=1
    while cd<.5: cd*=2
    o['range']=r(e['r']*L); o['cd']=r(cd); o['dmg']=r(base*cd,1); o['splash']=r(e['sr']*L,1) if e['sr']*L>=.8 else 0
    if G and A and abs(A/G-1)>.02: o['af']=r(A/G)
    if G: o['air']=1 if A else 0
    if G and S: o['wf']=r((G+S)/G)
    if O and base!=O: o['orb']=r(O)
    if e['v']: o['v']=r(e['v']*L)
    if e['src']=='energy' and e['per'] and e['per']>1: o['ep']=int(round(e['per']*max(1,e['rof']*cd))); o['ed']=int(e['dem']); o['ec']=int(max(e['cap'] or 0,o['ep']))
  rec=((d.get('recon') or res(d,'recon') or {}).get('observer') or {}).get('items') or []
  for x in rec:
    if x.get('layer','').startswith('surface') and x.get('channel')=='sight' and T!='F': o['see']=r(x['radius']*L)
    if x.get('layer','').startswith('surface') and x.get('channel')=='radar' and k!='radar_jammer' and k!='tank_jammer': o['rad']=r(x['radius']*L)
  c=res(d,'consumption') or {}
  if c.get('energy'): o['use']=int(c['energy'])
  p=res(d,'production') or {}
  if p: o['pe']=int(p.get('energy',0)); o['pm']=int(p.get('metal',0))
  sep=res(d,'area_build_separation')
  if sep and T=='B' and sep>=5: o['gap']=r(sep*L)
  out2[T][i]=o
for T in 'UBF':
  print('    '+T+': {')
  for i,o in sorted(out2[T].items()): print('      '+i+': { '+', '.join(f'{a}: {str(b)[1:] if isinstance(b,float) and 0<b<1 else b}' for a,b in o.items())+' },')
  print('    },')
