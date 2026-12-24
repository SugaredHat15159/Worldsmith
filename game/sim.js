/* Worldsmith rules. No drawing here. State is plain JSON in S so it can be saved and tested without a screen. */
const Sim = (() => {
  // ---------- hex globe geometry
  const norm = v => { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const geos = {};
  function geo(f) {
    if (geos[f]) return geos[f]; const t = (1 + Math.sqrt(5)) / 2;
    const V = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]].map(norm);
    const T = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]];
    const P = [], ix = new Map(), tri = [];
    const id = v => { const k = v.map(x => Math.round(x * 1e4)).join(); if (!ix.has(k)) { ix.set(k, P.length); P.push(v); } return ix.get(k); };
    for (const [a, b, c] of T) { const g = []; for (let i = 0; i <= f; i++) { g[i] = []; for (let j = 0; j <= f - i; j++) g[i][j] = id(norm([0, 1, 2].map(k => (V[a][k] * (f - i - j) + V[b][k] * i + V[c][k] * j) / f))); }
      for (let i = 0; i < f; i++) for (let j = 0; j < f - i; j++) { tri.push([g[i][j], g[i + 1][j], g[i][j + 1]]); if (j < f - i - 1) tri.push([g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]]); } }
    const N = P.map(() => new Set()), C = P.map(() => []);
    for (const q of tri) { const m = norm([0, 1, 2].map(k => P[q[0]][k] + P[q[1]][k] + P[q[2]][k])); for (let i = 0; i < 3; i++) { N[q[i]].add(q[(i + 1) % 3]); N[q[i]].add(q[(i + 2) % 3]); C[q[i]].push(m); } }
    C.forEach((c, i) => { const n = P[i], u = norm(cross(Math.abs(n[1]) < .9 ? [0, 1, 0] : [1, 0, 0], n)), w = cross(n, u); c.sort((a, b) => Math.atan2(dot(a, w), dot(a, u)) - Math.atan2(dot(b, w), dot(b, u))); });
    return geos[f] = { P, N: N.map(s => [...s]), C };
  }
  // ---------- content
  const B = {
    hq:      { name: 'Headquarters', hp: 5000, range: 15, dmg: 30, cd: .8, pop: 14, en: 8, cost: {}, time: 1, tip: 'Your heart. Lose it and you lose the game.' },
    outpost: { name: 'Outpost', hp: 900, pop: 9, en: 6, cost: {}, time: 1, tip: 'The start of a colony. Freighters pick up goods here.' },
    mine:    { name: 'Mine', hp: 260, work: 4, use: 2, cost: { metal: 40 }, time: 5, tip: 'Digs metal or crystal. Must sit on a glowing deposit.' },
    house:   { name: 'Homes', hp: 260, pop: 10, cost: { metal: 30 }, time: 4, tip: '10 workers. Give people goods and it grows to 18.' },
    farm:    { name: 'Farm', hp: 180, work: 3, use: 1, cost: { metal: 35 }, time: 4, out: { food: 1.7 }, tip: 'Feeds about five Homes.' },
    power:   { name: 'Power plant', hp: 220, work: 1, en: 12, cost: { metal: 45 }, time: 5, tip: 'Makes 12 power for this planet.' },
    shop:    { name: 'Workshop', hp: 260, work: 5, use: 3, cost: { metal: 90 }, time: 7, inp: { metal: .5 }, out: { goods: .6 }, tip: 'Turns metal into goods. Goods make Homes grow.' },
    factory: { name: 'War factory', hp: 800, work: 6, use: 4, cost: { metal: 120 }, time: 9, tip: 'Builds your army on this planet.' },
    turret:  { name: 'Turret', hp: 520, work: 1, use: 2, cost: { metal: 80 }, time: 6, range: 15, dmg: 26, cd: .9, air: 1, tip: 'Shoots ground and air. Artillery outranges it.' },
    port:    { name: 'Spaceport', hp: 700, work: 5, use: 4, cost: { metal: 180 }, time: 11, tip: 'Launches colonies and armies to other planets.' },
    lab:     { name: 'Research lab', hp: 420, work: 5, use: 4, cost: { metal: 110 }, time: 8, tip: 'Unlocks new technology. More labs research faster.' },
    silo:    { name: 'Missile silo', need: 'missiles', hp: 700, work: 6, use: 6, cost: { metal: 280, crystal: 60 }, time: 16, tip: 'Fires a nuke at any place on any planet.' },
    engine:  { name: 'Planet engine', need: 'engines', hp: 1200, work: 4, use: 2, cost: { metal: 320, crystal: 90 }, time: 18, moon: 1, tip: 'Build 2 on a moon, then ram it into another planet.' }
  };
  const U = {
    bot:    { name: 'Scrapper', hp: 65, sp: 7, range: 8, dmg: 7, cd: .6, air: 1, cost: { metal: 30 }, time: 4, tip: 'Cheap and fast. Can shoot aircraft.', vs: { arty: 1.8, air: 1.6 } },
    tank:   { name: 'Mauler', hp: 210, sp: 4.6, range: 10, dmg: 26, cd: 1.3, cost: { metal: 70 }, time: 7, tip: 'Tough main tank. Crushes Scrappers. Cannot hit aircraft.', vs: { bot: 1.5 } },
    arty:   { name: 'Longshot', need: 'ballistics', hp: 85, sp: 3.6, range: 23, dmg: 48, cd: 3.6, splash: 3.6, cost: { metal: 110 }, time: 9, tip: 'Artillery. Outranges turrets and flattens buildings.', vs: { b: 2.2 } },
    air:    { name: 'Kestrel', need: 'rockets', hp: 110, sp: 11, range: 9, dmg: 13, cd: .55, air: 1, fly: 1, cost: { metal: 95, crystal: 5 }, time: 9, tip: 'Gunship. Flies over water and mountains. Fears Scrappers and turrets.', vs: { tank: 1.4 } },
    titan:  { name: 'Goliath', need: 'titan', hp: 3000, sp: 3, range: 15, dmg: 130, cd: 1.7, splash: 4, air: 1, cost: { metal: 480, crystal: 120 }, time: 30, tip: 'A walking fortress. Slow, huge, terrifying.', vs: {} }
  };
  // branch: which column. row: how deep. req: what must come first.
  const TECH = {
    drills:     { name: 'Deep drills', branch: 'eco', row: 0, req: [], cost: { metal: 90 }, time: 25, tip: 'Mines dig 25% more metal and crystal.' },
    greenhouse: { name: 'Greenhouses', branch: 'eco', row: 0, req: [], cost: { metal: 80 }, time: 22, tip: 'Farms grow 40% more food.' },
    fusion:     { name: 'Fusion power', branch: 'eco', row: 1, req: ['drills'], cost: { metal: 160 }, time: 35, tip: 'Power plants make 18 power instead of 12.' },
    nano:       { name: 'Nano builders', branch: 'eco', row: 1, req: ['greenhouse'], cost: { metal: 170 }, time: 38, tip: 'Everything is built and trained 35% faster.' },
    logistics:  { name: 'Fast freighters', branch: 'eco', row: 2, req: ['fusion'], cost: { metal: 220, crystal: 30 }, time: 45, tip: 'Freighters fly twice as fast and Workshops make 30% more.' },
    metropolis: { name: 'Metropolis', branch: 'eco', row: 2, req: ['nano'], cost: { metal: 260, crystal: 40 }, time: 55, tip: 'Towers house 26 workers instead of 18.' },
    ballistics: { name: 'Ballistics', branch: 'war', row: 0, req: [], cost: { metal: 100 }, time: 28, tip: 'Unlocks the Longshot, artillery that outranges Turrets.', unlock: 'arty' },
    armour:     { name: 'Composite armour', branch: 'war', row: 0, req: [], cost: { metal: 130 }, time: 32, tip: 'All units have 20% more health.' },
    rockets:    { name: 'Rocketry', branch: 'war', row: 1, req: ['ballistics'], cost: { metal: 170, crystal: 20 }, time: 40, tip: 'Unlocks the Kestrel, a gunship that crosses water and mountains.', unlock: 'air' },
    autoload:   { name: 'Autoloaders', branch: 'war', row: 1, req: ['armour'], cost: { metal: 200, crystal: 20 }, time: 42, tip: 'Units and Turrets fire 20% faster.' },
    optics:     { name: 'Long-range optics', branch: 'war', row: 2, req: ['rockets'], cost: { metal: 240, crystal: 40 }, time: 50, tip: 'Units and Turrets reach 12% further.' },
    titan:      { name: 'Titan program', branch: 'war', row: 2, req: ['autoload'], cost: { metal: 380, crystal: 90 }, time: 75, tip: 'Unlocks the Goliath, a walking fortress.', unlock: 'titan' },
    orbit:      { name: 'Reusable rockets', branch: 'space', row: 0, req: [], cost: { metal: 110 }, time: 28, tip: 'Colonies cost 40% less and all launches fly 35% faster.' },
    refine:     { name: 'Crystal refining', branch: 'space', row: 0, req: [], cost: { metal: 140 }, time: 32, tip: 'Crystal mines make 40% more.' },
    drop:       { name: 'Hardened pods', branch: 'space', row: 1, req: ['orbit'], cost: { metal: 200, crystal: 25 }, time: 40, tip: 'Units take half damage for 12 seconds after landing.' },
    missiles:   { name: 'Nuclear missiles', branch: 'space', row: 1, req: ['refine'], cost: { metal: 260, crystal: 50 }, time: 55, tip: 'Unlocks the Missile silo.', unlock: 'silo' },
    shield:     { name: 'Interceptors', branch: 'space', row: 2, req: ['drop'], cost: { metal: 240, crystal: 50 }, time: 50, tip: 'Turrets shoot down nukes aimed near them. Each needs 45 seconds between shots.' },
    engines:    { name: 'Planet engines', branch: 'space', row: 2, req: ['missiles'], cost: { metal: 420, crystal: 120 }, time: 80, tip: 'Unlocks Planet engines. Ram a moon into your enemy.', unlock: 'engine' }
  };
  const TK = Object.keys(TECH), BRANCH = { eco: 'Industry', war: 'Warfare', space: 'Space' };
  const AINAMES = ['Juno', 'Vex', 'Orla', 'Brack'], HOME = [0, 4, 2, 3];
  const LEVELS = { relaxed: { name: 'Relaxed', mul: .7 }, normal: { name: 'Normal', mul: 1 }, hard: { name: 'Hard', mul: 1.25 }, brutal: { name: 'Brutal', mul: 1.6 } };
  const STYLES = { balanced: { name: 'Balanced', tip: 'A bit of everything.', wave: 1, size: 1, eco: 1 }, rusher: { name: 'Rusher', tip: 'Attacks early and often with small armies.', wave: .72, size: .75, eco: .8 }, builder: { name: 'Builder', tip: 'Slow to attack, then arrives with a huge army and better technology.', wave: 1.35, size: 1.45, eco: 1.3 } };
  const BK = Object.keys(B), UK = Object.keys(U);
  const NUKE = { metal: 200, crystal: 50 }, COLONY = { metal: 120, food: 30 };
  const WORLDS = [
    { name: 'Haven', f: 10, R: 40, kind: 'terra', orb: 250, ang: .5 },
    { name: 'Pip', f: 5, R: 18, kind: 'moon', parent: 0, orb: 92, ang: 2.4, moon: 1 },
    { name: 'Rime', f: 8, R: 31, kind: 'ice', orb: 385, ang: 1.75 },
    { name: 'Scoria', f: 8, R: 31, kind: 'lava', orb: 175, ang: 4.6 },
    { name: 'Grudge', f: 10, R: 40, kind: 'rust', orb: 330, ang: 3.5 },
    { name: 'Knuckle', f: 5, R: 18, kind: 'moon', parent: 4, orb: 92, ang: 5.2, moon: 1 }
  ];
  let S, fx = [], fields = new Map(), blds = new Map(), units = new Map();
  const emit = o => { if (fx.length < 600) fx.push(o); };
  const rnd = () => { S.seed = (S.seed * 1664525 + 1013904223) >>> 0; return S.seed / 4294967296; };
  const say = (msg, tone = 'info', w, tile, to) => emit({ k: 'say', msg, tone, w, tile, to });
  const human = T => !!(S.T[T] && S.T[T].human), foes = (a, b) => S.T[a].side !== S.T[b].side;
  const G = w => geo(S.W[w].f);

  function vnoise(seed) { const h = (x, y, z) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1274126177) + Math.imul(seed, 974711) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296; }, m = (a, b, t) => a + (b - a) * t, s = t => t * t * (3 - 2 * t);
    const n3 = (x, y, z) => { const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), u = s(x - X), v = s(y - Y), w = s(z - Z); return m(m(m(h(X, Y, Z), h(X + 1, Y, Z), u), m(h(X, Y + 1, Z), h(X + 1, Y + 1, Z), u), v), m(m(h(X, Y, Z + 1), h(X + 1, Y, Z + 1), u), m(h(X, Y + 1, Z + 1), h(X + 1, Y + 1, Z + 1), u), v), w); };
    return (p, f) => n3(p[0] * f + 9, p[1] * f + 9, p[2] * f + 9) * .6 + n3(p[0] * f * 2.1 + 3, p[1] * f * 2.1 + 5, p[2] * f * 2.1 + 7) * .3 + n3(p[0] * f * 4.3, p[1] * f * 4.3, p[2] * f * 4.3) * .1; }

  // tile types: 0 water/lava/void, 1 low, 2 mid, 3 high, 4 mountain
  function makeWorld(d, i) {
    const g = geo(d.f), nz = vnoise(S.seed % 9973 + i * 31), h = g.P.map(p => nz(p, d.moon ? 2.2 : 1.9)), so = [...h].sort((a, b) => a - b), q = k => so[Math.floor(so.length * k)];
    const wet = { terra: .3, rust: .16, ice: .22, lava: .24, moon: 0 }[d.kind], type = h.map(x => x < q(wet) ? 0 : x < q(wet + (1 - wet) * .4) ? 1 : x < q(wet + (1 - wet) * .72) ? 2 : x < q(d.moon ? .95 : .93) ? 3 : 4);
    const w = { ...d, id: i, type, h: h.map(x => +x.toFixed(3)), ore: type.map(() => 0), occ: type.map(() => 0), burn: type.map(() => 0), pile: S.T.map(() => ({ metal: 0, crystal: 0, food: 0, goods: 0 })), dead: false, smash: null, main: [] };
    const seen = new Set(); for (let a = 0; a < type.length; a++) if (!seen.has(a) && type[a] && type[a] < 4) { const c = [a]; seen.add(a); for (const x of c) for (const n of g.N[x]) if (!seen.has(n) && type[n] && type[n] < 4) { seen.add(n); c.push(n); } if (c.length > w.main.length) w.main = c; }
    return w;
  }
  function ring(w, t, d) { const g = G(w), D = new Map([[t, 0]]), q = [t]; for (const x of q) { const k = D.get(x); if (k < d) for (const n of g.N[x]) if (!D.has(n)) { D.set(n, k + 1); q.push(n); } } return D; }
  // cfg: { seed, teams: [{ name, human, level, style, side }] }. Two to four teams; teams with the same side are allies.
  function create(cfg = {}) {
    const list = (cfg.teams || [{ human: true }, { level: 'relaxed' }]).slice(0, 4), team = (o, i) => { const level = LEVELS[o.level] ? o.level : 'normal'; return { name: String(o.name || (o.human ? 'You' : AINAMES[i])).slice(0, 18), human: !!o.human, side: o.side ?? i, home: HOME[i], level, style: STYLES[o.style] ? o.style : 'balanced', mul: o.human ? 1 : LEVELS[level].mul, dead: false, warn: -99, res: { metal: 320, food: 90, goods: 0, crystal: 0 }, rate: { metal: 0, food: 0, goods: 0, crystal: 0 }, tech: {}, study: null, kills: 0, lost: 0, made: 0, mined: 0, wave: 0, plan: 0, next: rnd() * 2, aim: 0 }; };
    S = { v: 2, seed: (cfg.seed ?? 1) >>> 0, seed0: (cfg.seed ?? 1) >>> 0, t: 0, nid: 1, n: 0, W: [], B: [], U: [], pods: [], ships: [], shots: [], nukes: [], over: null, stat: [], heavy: 0, T: [] };
    fx = []; fields.clear(); blds.clear(); units.clear(); for (let i = 0; i < 9; i++) rnd(); S.T = list.map(team); S.W = WORLDS.map(makeWorld);
    for (const w of S.W) {
      const home = S.T.some(t => t.home === w.id), main = w.main, put = (t, k) => { w.ore[t] = k; };
      if (home) { // the flattest, driest spot becomes the start, with deposits close by
        let best = main[0], bs = -1; for (let i = 0; i < 90; i++) { const t = main[Math.floor(rnd() * main.length)]; let s = 0; for (const [n, d] of ring(w.id, t, 4)) if (w.type[n] && w.type[n] < 4) s += d < 3 ? 2 : 1; if (s > bs) { bs = s; best = t; } }
        w.start = best; const R = [...ring(w.id, best, 4)].filter(([t, d]) => d >= 2 && main.includes(t)); for (const [t] of R) if (w.type[t] === 4) w.type[t] = 3; for (let i = 0; i < 5 && R.length; i++) put(R.splice(Math.floor(rnd() * R.length), 1)[0][0], 1);
      }
      const n = home ? 22 : w.moon ? 9 : 24, x = home ? .12 : w.moon ? .6 : .5; for (let i = 0; i < n; i++) { const t = main[Math.floor(rnd() * main.length)]; if (t !== w.start && !w.ore[t]) put(t, rnd() < x && !(home && i < 14) ? 2 : 1); }
    }
    S.T.forEach((t, i) => { addB(i, t.home, S.W[t.home].start, 'hq', true); if (t.human) for (let k = 0; k < 3; k++) addU(i, 'bot', t.home, S.W[t.home].start); }); stats(); return S;
  }
  function load(o) { S = o; fx = []; fields.clear(); blds = new Map(S.B.map(b => [b.id, b])); units = new Map(S.U.map(u => [u.id, u])); return S; }

  // ---------- helpers
  const tech = (T, k) => !!(S.T[T] && S.T[T].tech[k]), uc = {};
  const ustat = (T, k) => { const a = tech(T, 'autoload'), o = tech(T, 'optics'), id = k + (a ? 1 : 0) + (o ? 1 : 0), d = U[k] || B[k]; return uc[id] || (uc[id] = { ...d, range: d.range * (o ? 1.12 : 1), cd: d.cd / (a ? 1.2 : 1) }); };
  const maxHp = u => U[u.k].hp * (tech(u.o, 'armour') ? 1.2 : 1), colonyCost = T => tech(T, 'orbit') ? { metal: 72, food: 18 } : COLONY;
  const needs = (T, d) => d.need && !tech(T, d.need) ? `Research ${TECH[d.need].name} first` : '';
  const canStudy = (T, k) => { const t = S.T[T], d = TECH[k]; if (t.tech[k]) return 'Already researched'; if (t.study) return `Busy researching ${TECH[t.study.k].name}`; if (!S.B.some(b => b.o === T && b.k === 'lab' && b.prog >= 1)) return 'Build a Research lab first'; const m = d.req.find(q => !t.tech[q]); return m ? `Research ${TECH[m].name} first` : lack(T, d.cost); };
  function study(T, k) { const e = canStudy(T, k); if (e) return e; pay(T, TECH[k].cost); S.T[T].study = { k, left: TECH[k].time }; return ''; }
  function unstudy(T) { const t = S.T[T]; if (!t.study) return; const c = TECH[t.study.k].cost; for (const r in c) t.res[r] += c[r]; t.study = null; }
  const labSpeed = T => { const l = S.B.filter(b => b.o === T && b.k === 'lab' && b.prog >= 1 && !b.gone); return l.length ? Math.min(2.5, .5 + .5 * l.length) * Math.max(.3, S.stat[l[0].w][T].eff) * S.T[T].mul : 0; };
  function learn(dt) { S.T.forEach((t, T) => { if (t.dead || !t.study) return; if ((t.study.left -= dt * labSpeed(T)) > 0) return; const k = t.study.k; t.study = null; t.tech[k] = 1; if (k === 'armour') for (const u of S.U) if (u.o === T) u.hp *= 1.2; S.heavy = 0; emit({ k: 'tech', o: T, id: k }); if (t.human) say(`${TECH[k].name} researched`, 'good', undefined, undefined, T); }); }
  const can = (T, c) => Object.keys(c).every(k => S.T[T].res[k] >= c[k]), pay = (T, c) => { for (const k in c) S.T[T].res[k] -= c[k]; };
  const lack = (T, c) => { const k = Object.keys(c).find(k => S.T[T].res[k] < c[k]); return k ? `You need ${Math.ceil(c[k] - S.T[T].res[k])} more ${k}` : ''; };
  const count = (T, k, w) => S.B.reduce((n, b) => n + (b.o === T && b.k === k && (w === undefined || b.w === w) ? 1 : 0), 0);
  const cap = T => Math.min(90, 24 + 3 * count(T, 'house') + 6 * count(T, 'outpost'));
  const army = T => S.U.reduce((n, u) => n + (u.o === T ? 1 : 0), 0) + S.pods.reduce((n, p) => n + (p.o === T && p.u ? 1 : 0), 0) + S.B.reduce((n, b) => n + (b.o === T && b.q ? b.q.length : 0), 0);
  const dist = (w, a, b) => S.W[w].R * Math.acos(Math.max(-1, Math.min(1, dot(a, b))));
  const tileAt = (w, p, from) => { const g = G(w); if (from === undefined) { let b = 0, m = -2; for (let i = 0; i < g.P.length; i++) { const d = dot(g.P[i], p); if (d > m) { m = d; b = i; } } return b; } let c = from, m = dot(g.P[c], p); for (;;) { let n = c; for (const k of g.N[c]) { const d = dot(g.P[k], p); if (d > m) { m = d; n = k; } } if (n === c) return c; c = n; } };
  function pos(i, t = S.t) { const w = S.W[i]; if (w.smash) { const k = Math.min(1, w.smash.t / w.smash.dur), e = k * k * k, a = w.smash.from, b = pos(w.smash.to, t); return [0, 1, 2].map(n => a[n] + (b[n] - a[n]) * e + (n === 1 ? Math.sin(k * Math.PI) * 60 : 0)); } const a = w.ang + t * (w.parent !== undefined ? .006 : .0011 * 250 / w.orb), p = w.parent !== undefined ? pos(w.parent, t) : [0, 0, 0]; return [p[0] + Math.cos(a) * w.orb, p[1] + (w.parent !== undefined ? 14 : Math.sin(a * 1.7) * 26), p[2] + Math.sin(a) * w.orb]; }
  function territory(T, w) { const g = G(w), D = new Map(), q = []; for (const b of S.B) if (b.o === T && b.w === w) { D.set(b.tile, 0); q.push(b.tile); } for (const x of q) { const k = D.get(x); if (k < 4) for (const n of g.N[x]) if (!D.has(n)) { D.set(n, k + 1); q.push(n); } } return D; }
  function canPlace(T, w, tile, k, terr) {
    const W = S.W[w], d = B[k]; if (W.dead || W.smash) return 'That planet is lost'; if (!W.type[tile]) return W.kind === 'lava' ? 'Cannot build on lava' : 'Cannot build on water'; if (W.type[tile] === 4) return 'Too steep to build'; if (W.occ[tile]) return 'Something is already there';
    if (k === 'mine') { if (!W.ore[tile]) return 'Mines go on glowing deposits'; } else if (W.ore[tile]) return 'Save deposits for Mines'; if (d.moon && !W.moon) return 'Planet engines only work on moons';
    if (!(terr || territory(T, w)).has(tile)) return 'Too far away. Build next to your other buildings'; return '';
  }
  function place(T, w, tile, k) { const e = needs(T, B[k]) || canPlace(T, w, tile, k) || lack(T, B[k].cost); if (e) return e; S.T[T].made++; pay(T, B[k].cost); addB(T, w, tile, k); return ''; }
  function addB(T, w, tile, k, done) { const d = B[k], b = { id: S.nid++, k, o: T, w, tile, hp: done ? d.hp : d.hp * .25, prog: done ? 1 : 0, cd: 0, hit: -99 }; if (k === 'house') { b.lv = 1; b.up = 0; } if (k === 'factory') b.q = []; S.B.push(b); blds.set(b.id, b); S.W[w].occ[tile] = b.id; fields.clear(); emit({ k: 'place', id: b.id }); return b; }
  function sell(T, id) { const b = blds.get(id); if (!b || b.o !== T || b.k === 'hq') return; const c = B[b.k].cost; for (const r in c) S.T[T].res[r] += Math.floor(c[r] * .5); kill(b, true); }
  function kill(b, quiet) { if (b.gone) return; b.gone = true; S.W[b.w].occ[b.tile] = 0; blds.delete(b.id); fields.clear(); emit({ k: 'ruin', w: b.w, tile: b.tile, b: b.k, o: b.o, quiet }); if (!quiet && human(b.o)) say(`${B[b.k].name} destroyed on ${S.W[b.w].name}`, 'bad', b.w, b.tile, b.o); if (b.k === 'hq') fall(b.o, 'hq'); }
  function fall(T, why, by) { // a team without a headquarters is out
    const t = S.T[T]; if (t.dead) return; t.dead = true; t.study = null; for (const u of S.U) if (u.o === T && !u.gone) { u.gone = true; units.delete(u.id); emit({ k: 'die', w: u.w, p: u.p, u: u.k, o: T }); } for (const b of S.B) if (b.o === T && !b.gone) kill(b, true); S.pods = S.pods.filter(p => p.o !== T); S.ships = S.ships.filter(p => p.o !== T); S.nukes = S.nukes.filter(n => n.o !== T);
    const live = S.T.filter(t => !t.dead), people = S.T.filter(t => t.human), one = live.every(t => t.side === live[0].side); if (one || (people.length === 1 && T === S.T.indexOf(people[0]))) S.over = { side: one ? live.length ? live[0].side : -1 : (live.find(t => t.side !== people[0].side) || live[0]).side, why, by }; else say(`${t.name} is out of the war`, 'info');
  }
  function addU(T, k, w, tile) { const g = G(w), a = rnd() * 6.283, n = g.P[tile], u = norm(cross(Math.abs(n[1]) < .9 ? [0, 1, 0] : [1, 0, 0], n)), v = cross(n, u), j = 2.4 / S.W[w].R, p = norm([0, 1, 2].map(i => n[i] + (u[i] * Math.cos(a) + v[i] * Math.sin(a)) * j)), x = { id: S.nid++, k, o: T, w, p, d: u, tile: tileAt(w, p, tile), hp: maxHp({ k, o: T }), cd: rnd(), scan: rnd() * .4, tg: 0, ord: null, hit: -99, jx: rnd() - .5, jy: rnd() - .5 }; S.U.push(x); units.set(x.id, x); return x; }
  function train(T, w, k) { const nd = needs(T, U[k]); if (nd) return nd; const f = S.B.filter(b => b.o === T && b.w === w && b.k === 'factory' && b.prog >= 1).sort((a, b) => a.q.length - b.q.length)[0]; if (!f) return 'Build a War factory on this planet first'; if (f.q.length >= 6) return 'The factories are full. Wait or build another'; if (army(T) >= cap(T)) return 'Army is full. Build more Homes'; const e = lack(T, U[k].cost); if (e) return e; pay(T, U[k].cost); f.q.push({ k, left: U[k].time }); return ''; }

  // ---------- movement orders
  function field(w, tile) {
    const key = w * 5000 + tile; let f = fields.get(key); if (f) return f; const W = S.W[w], g = G(w), D = new Float32Array(g.P.length).fill(1e9), heap = [[0, tile]]; D[tile] = 0;
    while (heap.length) { let m = 0; const top = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; for (;;) { let c = 2 * m + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[c][0] >= heap[m][0]) break; [heap[c], heap[m]] = [heap[m], heap[c]]; m = c; } }
      const [d, x] = top; if (d > D[x]) continue; for (const n of g.N[x]) { if (!W.type[n] || W.type[n] === 4) continue; const e = d + (W.occ[n] ? 5 : 1); if (e < D[n]) { D[n] = e; heap.push([e, n]); let i = heap.length - 1; while (i) { const p = i - 1 >> 1; if (heap[p][0] <= heap[i][0]) break;[heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } } } }
    if (fields.size > 160) fields.clear(); fields.set(key, D); return D;
  }
  function order(list, w, tile, o = {}) { for (const u of list) if (u.w === w) { u.ord = { k: o.force ? 'move' : 'go', tile, tg: o.tg || 0 }; u.tg = 0; } }
  function launch(T, list, dest, tile) {
    if (!list.length) return 'Select some units first'; const w = list[0].w; if (dest === w) return 'They are already on that planet'; const P = S.B.filter(b => b.o === T && b.w === w && b.k === 'port' && b.prog >= 1); if (!P.length) return `Build a Spaceport on ${S.W[w].name} first`;
    if (S.W[dest].dead) return 'That planet is gone'; for (const u of list) if (u.w === w) { const p = P.reduce((a, b) => dist(w, G(w).P[a.tile], u.p) < dist(w, G(w).P[b.tile], u.p) ? a : b); u.ord = { k: 'launch', port: p.id, dest, to: tile, tile: p.tile, tg: 0 }; u.tg = 0; } return '';
  }
  const landing = (w, tile) => { const W = S.W[w], c = [...ring(w, tile, 3).keys()].filter(t => W.type[t] && W.type[t] < 4 && !W.occ[t] && W.main.includes(t)); return c.length ? c[Math.floor(rnd() * Math.min(c.length, 14))] : W.main[Math.floor(rnd() * W.main.length)]; };
  const flight = (a, b, T, ship) => { const p = pos(a), q = pos(b); return (5 + Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) / 55) * (ship ? tech(T, 'logistics') ? .5 : 1 : tech(T, 'orbit') ? .65 : 1); };
  function colony(T, from, dest, tile) {
    const p = S.B.find(b => b.o === T && b.k === 'port' && b.prog >= 1 && b.w === from) || S.B.find(b => b.o === T && b.k === 'port' && b.prog >= 1); if (!p) return 'Build a Spaceport first'; const W = S.W[dest]; if (W.dead || dest === p.w) return 'Pick another planet'; if (S.B.some(b => b.o === T && b.w === dest)) return `You already live on ${W.name}`; if (S.pods.some(q => q.o === T && q.col && q.to === dest)) return 'A colony is already on its way'; if (!W.type[tile] || W.type[tile] === 4 || W.occ[tile] || W.ore[tile] || !W.main.includes(tile)) return 'Pick flat, empty land'; if (S.B.some(b => foes(b.o, T) && b.w === dest && dist(dest, G(dest).P[b.tile], G(dest).P[tile]) < 22)) return 'Too close to the enemy';
    const e = lack(T, colonyCost(T)); if (e) return e; pay(T, colonyCost(T)); S.pods.push({ id: S.nid++, o: T, col: 1, from: p.w, ft: p.tile, to: dest, tt: tile, t: 0, dur: flight(p.w, dest, T) }); emit({ k: 'liftoff', w: p.w, tile: p.tile }); return '';
  }
  function nuke(T, dest, tile) { const s = S.B.find(b => b.o === T && b.k === 'silo' && b.prog >= 1 && !b.load); if (!s) return S.B.some(b => b.o === T && b.k === 'silo' && b.load) ? 'The silo is reloading' : 'Build a Missile silo first'; const e = lack(T, NUKE); if (e) return e; pay(T, NUKE); s.load = 25; S.nukes.push({ id: S.nid++, o: T, from: s.w, ft: s.tile, to: dest, tt: tile, t: 0, dur: s.w === dest ? 7 : flight(s.w, dest, T) + 2 }); emit({ k: 'liftoff', w: s.w, tile: s.tile, big: 1 }); S.T.forEach((t, i) => { if (!t.human) return; if (i === T) say('Nuke launched', 'good', dest, tile, i); else if (S.B.some(b => b.o === i && b.w === dest)) say(`${S.T[T].name} launched a nuke at ${S.W[dest].name}`, 'doom', dest, tile, i); }); return ''; }
  const engines = (T, w) => S.B.filter(b => b.o === T && b.w === w && b.k === 'engine' && b.prog >= 1).length;
  function smash(T, w, to) { const W = S.W[w]; if (!W.moon) return 'Only moons can be moved'; if (engines(T, w) < 2) return 'This moon needs 2 working Planet engines'; if (W.smash) return 'It is already falling'; if (w === to || S.W[to].dead) return 'Pick another planet'; if (S.W[to].parent === w) return 'Pick another planet'; W.smash = { from: pos(w), to, t: 0, dur: 24, by: T }; say(`${W.name} is falling towards ${S.W[to].name}. 24 seconds to impact`, 'doom', w); emit({ k: 'burnstart', w }); return ''; }

  // ---------- step
  function step(dt) {
    if (S.over) return; S.t += dt; S.n++; if ((S.heavy -= dt) <= 0) { S.heavy = .5; stats(); } econ(dt); build(dt); move(dt); shoot(dt); flights(dt); learn(dt); S.T.forEach((t, i) => { if (!t.dead && !S.over && (!t.human || S.auto)) ai(i, dt); });
    if (S.B.some(b => b.gone)) S.B = S.B.filter(b => !b.gone); if (S.U.some(u => u.gone)) S.U = S.U.filter(u => !u.gone);
  }
  function stats() {
    S.stat = S.W.map(() => S.T.map(() => ({ pop: 0, work: 0, en: 0, use: 0, eff: 1, n: 0 })));
    for (const b of S.B) { const d = B[b.k], s = S.stat[b.w][b.o]; s.n++; if (b.prog < 1) continue; s.pop += b.k === 'house' && b.lv === 2 ? tech(b.o, 'metropolis') ? 26 : 18 : d.pop || 0; s.en += b.k === 'power' && tech(b.o, 'fusion') ? 18 : d.en || 0; s.work += d.work || 0; s.use += d.use || 0; }
    for (const w of S.stat) for (let T = 0; T < S.T.length; T++) { const s = w[T]; s.eff = Math.min(1, s.work ? s.pop / s.work : 1) * Math.min(1, s.use ? s.en / s.use : 1) * (S.T[T].res.food <= 0 ? .5 : 1); }
  }
  function econ(dt) {
    for (const t of S.T) for (const k in t.rate) t.rate[k] = 0; const mul = T => S.T[T].mul;
    for (const b of S.B) {
      if (b.gone) continue; const d = B[b.k], t = S.T[b.o], W = S.W[b.w], bd = dt * (tech(b.o, 'nano') ? 1.35 : 1); if (b.prog < 1) { b.prog = Math.min(1, b.prog + bd / d.time); b.hp = Math.min(d.hp, b.hp + d.hp * .75 * bd / d.time); if (b.prog >= 1) { emit({ k: 'done', id: b.id }); S.heavy = 0; if (b.k === 'engine') S.T.forEach((q, i) => { if (q.human && i !== b.o) say(`${t.name} finished a Planet engine on ${W.name}. Two can drop the moon on you`, 'doom', b.w, b.tile, i); }); } continue; }
      if (S.t - b.hit > 12 && b.hp < d.hp) b.hp = Math.min(d.hp, b.hp + d.hp * .012 * dt); if (b.load) b.load = Math.max(0, b.load - dt);
      const eff = S.stat[b.w][b.o].eff * mul(b.o), away = !S.B.some(h => h.o === b.o && h.w === b.w && h.k === 'hq'), give = (k, n) => { t.rate[k] += n; if (k === 'metal') t.mined += n * dt; if (away) W.pile[b.o][k] = Math.min(150, W.pile[b.o][k] + n * dt); else t.res[k] += n * dt; };
      if (b.k === 'hq') give('metal', 1.1 * mul(b.o)); if (b.k === 'mine') { const o = W.ore[b.tile], dr = tech(b.o, 'drills') ? 1.25 : 1; o === 2 ? give('crystal', .55 * eff * (tech(b.o, 'refine') ? 1.4 : 1) * dr) : give('metal', 1.7 * eff * dr); } if (d.out && (!d.inp || t.res.metal > 1)) { for (const k in d.out) give(k, d.out[k] * eff * (b.k === 'farm' && tech(b.o, 'greenhouse') ? 1.4 : b.k === 'shop' && tech(b.o, 'logistics') ? 1.3 : 1)); if (d.inp) for (const k in d.inp) { t.res[k] -= d.inp[k] * eff * dt; t.rate[k] -= d.inp[k] * eff; } }
      if (b.k === 'house') { const eat = .3 * (b.lv === 2 ? 1.5 : 1); t.res.food = Math.max(0, t.res.food - eat * dt); t.rate.food -= eat; if (t.res.goods > .5) { const g = b.lv === 2 ? .05 : .09; t.res.goods = Math.max(0, t.res.goods - g * dt); t.rate.goods -= g; if (b.lv === 1 && (b.up += dt / 28) >= 1) { b.lv = 2; emit({ k: 'grow', id: b.id }); } } else if (b.lv === 2 && (b.up -= dt / 90) <= 0) { b.lv = 1; b.up = 0; emit({ k: 'grow', id: b.id }); } }
    }
    for (const W of S.W) if (!W.dead) for (let T = 0; T < S.T.length; T++) { const p = W.pile[T], n = p.metal + p.crystal + p.food + p.goods; if (n >= 14 && !S.ships.some(s => s.o === T && s.from === W.id)) { const h = S.B.find(b => b.o === T && b.k === 'hq'), f = S.B.find(b => b.o === T && b.w === W.id && (b.k === 'outpost' || b.k === 'port')) || S.B.find(b => b.o === T && b.w === W.id); if (h && f && h.w !== W.id) { S.ships.push({ id: S.nid++, o: T, from: W.id, ft: f.tile, to: h.w, tt: h.tile, load: { ...p }, t: 0, dur: flight(W.id, h.w, T, true) }); for (const k in p) p[k] = 0; } } }
  }
  function build(dt) { for (const b of S.B) if (b.k === 'factory' && !b.gone && b.prog >= 1 && b.q.length) { const q = b.q[0]; q.left -= dt * (tech(b.o, 'nano') ? 1.35 : 1) * Math.max(.25, S.stat[b.w][b.o].eff); if (q.left <= 0) { b.q.shift(); S.T[b.o].made++; const u = addU(b.o, q.k, b.w, b.tile); const out = G(b.w).N[b.tile].filter(t => S.W[b.w].type[t] && S.W[b.w].type[t] < 4 && !S.W[b.w].occ[t]); u.ord = { k: 'go', tile: b.rally !== undefined ? b.rally : out.length ? out[Math.floor(rnd() * out.length)] : b.tile, tg: 0 }; emit({ k: 'unit', id: u.id }); } } }

  const bpos = b => G(b.w).P[b.tile];
  function findT(o, w, p, range, air, bl) { let best = null, m = range; for (const u of S.U) if (u.w === w && !u.gone && foes(u.o, o) && (air || !U[u.k].fly)) { const d = dist(w, p, u.p); if (d < m) { m = d; best = u; } } if (!best && bl) { m = range; for (const b of S.B) if (b.w === w && !b.gone && foes(b.o, o)) { const d = dist(w, p, bpos(b)) - 1.5 - (b.k === 'turret' ? 4 : 0); if (d < m) { m = d; best = b; } } } return best; }
  const alive = id => units.get(id) || blds.get(id);
  function move(dt) {
    for (const u of S.U) {
      if (u.gone) continue; const d = ustat(u.o, u.k), W = S.W[u.w], g = G(u.w); let o = u.ord;
      if (o && o.tg) { const t = alive(o.tg); if (!t || t.gone || t.w !== u.w) u.ord = o = null; else o.tile = t.tile; }
      if ((u.scan -= dt) <= 0) { u.scan = .3 + rnd() * .2; let t = alive(u.tg); if (t && (t.gone || t.w !== u.w)) t = null; const forced = o && o.tg ? alive(o.tg) : null; if (forced && dist(u.w, u.p, forced.p || bpos(forced)) < d.range + 1.5) t = forced; else if (!t || t.hp === undefined || !t.p || dist(u.w, u.p, t.p) > d.range) t = findT(u.o, u.w, u.p, o && o.k === 'move' ? d.range : d.range * 1.7, d.air, true); u.tg = t ? t.id : 0; }
      const t = alive(u.tg), tp = t && !t.gone && (t.p || bpos(t)), td = tp ? dist(u.w, u.p, tp) - (t.p ? 0 : 1.6) : 1e9, inR = td <= d.range; let goal = null;
      if (o && (o.k === 'move' || o.k === 'launch')) goal = o.tile; else if (inR) goal = null; else if (t && !(o && o.tg)) goal = t.tile; else if (o) goal = o.tile;
      if (inR && !(o && (o.k === 'move' || o.k === 'launch'))) face(u, tp);
      if (goal !== null) {
        const last = u.tile === goal; let q; const arr = dist(u.w, u.p, g.P[goal]);
        if (o && o.k === 'launch' && arr < 5.2) { const P = blds.get(o.port); if (P && !S.W[o.dest].dead) { u.gone = true; units.delete(u.id); S.pods.push({ id: S.nid++, o: u.o, u: { k: u.k, hp: u.hp }, from: u.w, ft: o.tile, to: o.dest, tt: landing(o.dest, o.to), at: o.to, t: 0, dur: flight(u.w, o.dest, u.o) }); emit({ k: 'liftoff', w: u.w, tile: o.tile }); } else u.ord = null; continue; }
        if (o && !o.tg && o.k !== 'launch' && goal === o.tile && arr < 2.2 + Math.min(9, (o.n || 0) * .02)) { u.ord = null; }
        if (d.fly || last) q = g.P[goal]; else { const D = field(u.w, goal); let b = u.tile, m = D[u.tile]; for (const n of g.N[u.tile]) if (D[n] < m) { m = D[n]; b = n; } if (b === u.tile) { q = null; if (m >= 1e9 && o) u.ord = null; } else q = g.P[b]; }
        if (q) { const sp = d.sp * (o && o.k === 'move' ? 1.1 : 1) * dt / W.R; if (!last && !d.fly) { const a = norm(cross(u.p, q)), j = u.jx * 2.2 / W.R; q = norm([0, 1, 2].map(i => q[i] + a[i] * j)); } go(u, q, sp, W, g); }
      }
      for (const v of S.U) if (v !== u && v.w === u.w && !v.gone && !!U[v.k].fly === !!d.fly) { const c = dot(u.p, v.p); if (c < .985) continue; const k = W.R * Math.acos(Math.min(1, c)), m = (u.k === 'titan' ? 3.4 : 1.15) + (v.k === 'titan' ? 3.4 : 1.15); if (k < m) { const a = k < .01 ? [rnd() - .5, rnd() - .5, rnd() - .5] : [0, 1, 2].map(i => u.p[i] - v.p[i]), l = Math.hypot(...a) || 1, s = (m - k) * (u.k === 'titan' ? .08 : .5) / W.R * Math.min(1, dt * 8), p = norm([0, 1, 2].map(i => u.p[i] + a[i] / l * s)), n = tileAt(u.w, p, u.tile); if (d.fly || (W.type[n] && W.type[n] < 4)) { u.p = p; u.tile = n; } } }
    }
  }
  function face(u, q) { const k = dot(u.p, q), v = [0, 1, 2].map(i => q[i] - u.p[i] * k); if (Math.hypot(...v) > 1e-6) u.d = norm(v); }
  function go(u, q, s, W, g) { face(u, q); const a = Math.acos(Math.max(-1, Math.min(1, dot(u.p, q)))), k = Math.min(s, a), p = norm([0, 1, 2].map(i => u.p[i] * Math.cos(k) + u.d[i] * Math.sin(k))), n = tileAt(u.w, p, u.tile); if (!U[u.k].fly && (!W.type[n] || W.type[n] === 4)) { const c = g.P[u.tile]; u.p = norm([0, 1, 2].map(i => u.p[i] + (c[i] - u.p[i]) * .1)); return; } u.p = p; u.tile = n; }
  function shoot(dt) {
    for (const u of S.U) { if (u.gone || (u.cd -= dt) > 0) continue; const d = ustat(u.o, u.k), t = alive(u.tg); if (!t || t.gone || t.w !== u.w || (t.p && U[t.k].fly && !d.air)) continue; const q = t.p || bpos(t), k = dist(u.w, u.p, q) - (t.p ? 0 : 1.6); if (k > d.range) continue; u.cd = d.cd * (.9 + rnd() * .2); const m = t.p ? d.vs[t.k] || 1 : d.vs.b || 1, fl = u.k === 'arty' ? 1.1 : k / 45 + .03; S.shots.push({ t: fl, id: t.id, w: u.w, p: [...q], dmg: d.dmg * m, sp: d.splash || 0, o: u.o, by: u.k }); emit({ k: 'fire', id: u.id, u: u.k, o: u.o, w: u.w, a: [...u.p], b: [...q], t: fl, fly: d.fly, up: t.p && U[t.k].fly }); }
    for (const b of S.B) if ((b.k === 'turret' || b.k === 'hq') && !b.gone && b.prog >= 1 && (b.cd -= dt * Math.max(.4, S.stat[b.w][b.o].eff)) <= 0) { const d = ustat(b.o, b.k), t = findT(b.o, b.w, bpos(b), d.range, true, false); if (!t) { b.cd = .25; continue; } b.cd = d.cd; b.aim = [...t.p]; S.shots.push({ t: .12, id: t.id, w: b.w, p: [...t.p], dmg: d.dmg, sp: 0, o: b.o, by: 'turret' }); emit({ k: 'fire', u: 'turret', id: b.id, o: b.o, w: b.w, a: bpos(b), b: [...t.p], t: .12, up: U[t.k].fly }); }
    for (const s of S.shots) if ((s.t -= dt) <= 0) { const t = alive(s.id); if (s.sp) { for (const u of S.U) if (foes(u.o, s.o) && u.w === s.w && !u.gone && !(U[u.k].fly && s.by === 'arty') && dist(s.w, u.p, s.p) < s.sp) hurt(u, s.dmg * (t === u ? 1 : .6), s.o); for (const b of S.B) if (foes(b.o, s.o) && b.w === s.w && !b.gone && dist(s.w, bpos(b), s.p) < s.sp) hurt(b, s.dmg * (t === b ? 1 : .5), s.o); emit({ k: 'boom', w: s.w, p: s.p, r: s.sp }); } else if (t && !t.gone) { hurt(t, s.dmg, s.o); emit({ k: 'hit', w: s.w, p: t.p || s.p, by: s.by }); } }
    S.shots = S.shots.filter(s => s.t > 0);
  }
  function hurt(x, n, by) { if (x.gone) return; if (x.sh > S.t) n *= .5; const old = x.hit; x.hp -= n; x.hit = S.t; if (!x.p && human(x.o) && S.t - old > 20 && S.t - S.T[x.o].warn > 12) { S.T[x.o].warn = S.t; say(`${S.W[x.w].name} is under attack`, 'bad', x.w, x.tile, x.o); } if (x.hp > 0) return; if (x.p) { x.gone = true; units.delete(x.id); S.T[by] && S.T[by].kills++; S.T[x.o].lost++; emit({ k: 'die', w: x.w, p: x.p, u: x.k, o: x.o }); } else kill(x); }
  function flights(dt) {
    for (const s of S.ships) if ((s.t += dt) >= s.dur) { s.gone = true; if (!S.W[s.to].dead) { for (const k in s.load) S.T[s.o].res[k] += s.load[k]; emit({ k: 'deliver', load: s.load, w: s.to, tile: s.tt, to: s.o }); } } S.ships = S.ships.filter(s => !s.gone);
    for (const p of S.pods) if ((p.t += dt) >= p.dur) { p.gone = true; const W = S.W[p.to]; if (W.dead) continue; emit({ k: 'land', w: p.to, tile: p.tt }); if (p.col) { if (!W.occ[p.tt]) { addB(p.o, p.to, p.tt, 'outpost', true); if (human(p.o)) say(`Colony founded on ${W.name}`, 'good', p.to, p.tt, p.o); } } else { const u = addU(p.o, p.u.k, p.to, p.tt); u.hp = p.u.hp; if (tech(p.o, 'drop')) u.sh = S.t + 12; u.ord = { k: 'go', tile: p.at, tg: 0 }; } } S.pods = S.pods.filter(p => !p.gone);
    for (const n of S.nukes) if ((n.t += dt) >= n.dur) { n.gone = true; const W = S.W[n.to]; if (W.dead) continue; const c = G(n.to).P[n.tt], stop = S.B.find(b => b.k === 'turret' && b.w === n.to && foes(b.o, n.o) && !b.gone && b.prog >= 1 && (b.ic || 0) < S.t && tech(b.o, 'shield') && dist(n.to, bpos(b), c) < 20); if (stop) { stop.ic = S.t + 45; emit({ k: 'intercept', w: n.to, tile: n.tt, from: stop.tile }); say('Nuke shot down', 'good', n.to, n.tt, stop.o); say(`${S.T[stop.o].name} shot down your nuke`, 'bad', n.to, n.tt, n.o); continue; } for (const [t, d] of ring(n.to, n.tt, 3)) W.burn[t] = Math.max(W.burn[t], d < 2 ? 2 : 1); for (const u of S.U) if (u.w === n.to && !u.gone && dist(n.to, u.p, c) < 15) hurt(u, 900, n.o); for (const b of S.B) if (b.w === n.to && !b.gone) { const d = dist(n.to, bpos(b), c); if (d < 15) hurt(b, 1700 * (1 - d / 22), n.o); } emit({ k: 'nuke', w: n.to, tile: n.tt }); } S.nukes = S.nukes.filter(n => !n.gone);
    for (const W of S.W) if (W.smash && !W.dead) { if (S.W[W.smash.to].dead) { W.smash.t = W.smash.dur; } if ((W.smash.t += dt) >= W.smash.dur) { const to = W.smash.to, by = W.smash.by; emit({ k: 'smash', a: W.id, b: to }); doom(to, by); doom(W.id, by); } }
  }
  function doom(i, by) { const W = S.W[i]; if (W.dead) return; W.dead = true; const fell = []; for (const u of S.U) if (u.w === i && !u.gone) { u.gone = true; units.delete(u.id); } for (const b of S.B) if (b.w === i && !b.gone) { b.gone = true; blds.delete(b.id); if (b.k === 'hq') fell.push(b.o); } for (const c of S.W) if (c.parent === i && !c.dead && !c.smash) { const p = pos(c.id); delete c.parent;  c.orb = Math.hypot(p[0], p[2]); c.ang = Math.atan2(p[2], p[0]) - S.t * .0011 * 250 / c.orb; } for (const T of fell) fall(T, 'smash', by); }

  // ---------- computer players. They follow the same rules as you; the level only changes how fast they work.
  const PLAN = { balanced: ['drills', 'ballistics', 'greenhouse', 'armour', 'fusion', 'orbit', 'rockets', 'nano', 'autoload', 'refine', 'titan', 'drop', 'optics', 'missiles', 'shield', 'logistics', 'metropolis', 'engines'], rusher: ['armour', 'ballistics', 'autoload', 'orbit', 'drills', 'rockets', 'drop', 'optics', 'greenhouse', 'titan', 'fusion', 'refine', 'nano', 'shield', 'missiles', 'logistics', 'metropolis', 'engines'], builder: ['drills', 'greenhouse', 'fusion', 'nano', 'refine', 'ballistics', 'logistics', 'armour', 'metropolis', 'autoload', 'titan', 'missiles', 'orbit', 'rockets', 'optics', 'drop', 'shield', 'engines'] };
  function ai(T, dt) {
    const me = S.T[T]; if ((me.next -= dt) > 0) return; me.next = 1.6 + rnd() * .8; const hq = S.B.find(b => b.o === T && b.k === 'hq' && !b.gone); if (!hq) return;
    const w = hq.w, st = S.stat[w][T], r = me.res, y = STYLES[me.style], n = k => count(T, k, w), pend = S.B.filter(b => b.o === T && b.prog < 1).length, easy = me.mul < .9, slow = easy ? 1.33 : me.mul > 1.1 ? .75 : 1;
    const spot = (k, wi, near) => { const terr = territory(T, wi), W = S.W[wi], c = [...terr.keys()].filter(t => !canPlace(T, wi, t, k, terr)); if (!c.length) return -1; const g = G(wi), a = g.P[near]; if (k === 'mine') { const x = c.filter(t => W.ore[t] === 2); return (x.length && count(T, 'mine', wi) % 2 === 0 ? x : c)[0]; } return c.map(t => [dot(g.P[t], a) * (k === 'turret' ? -.3 : 1) + rnd() * .02, t]).sort((a, b) => b[0] - a[0])[0][1]; };
    const put = (k, wi = w) => { if (needs(T, B[k]) || !can(T, B[k].cost)) return false; const base = wi === w ? hq : S.B.find(b => b.o === T && b.w === wi && !b.gone); if (!base) return false; const t = spot(k, wi, base.tile); return t >= 0 && !place(T, wi, t, k); };
    let want = null; if (pend < 3) {
      if (st.en - st.use < 3) want = 'power'; else if (st.pop - st.work < 4) want = 'house'; else if (me.rate.food < .1 && r.food < 160) want = 'farm'; else if (n('mine') < 3) want = 'mine'; else if (!n('factory')) want = 'factory'; else if (n('mine') < (5 + S.t / 200) * y.eco && spot('mine', w, hq.tile) >= 0) want = 'mine'; else if (n('turret') < Math.min(9, S.t / 110 * me.mul)) want = 'turret'; else if (!n('lab') && S.t > 150 * slow) want = 'lab'; else if (!n('port') && S.t > 170) want = 'port'; else if (n('factory') < Math.min(4, 1 + S.t / 260)) want = 'factory'; else if (!n('shop') && S.t > 380) want = 'shop'; else if (n('lab') < 2 && S.t > 560 && me.style !== 'rusher') want = 'lab'; else if (me.mul >= 1 && !n('silo') && S.t > 1000 && tech(T, 'missiles')) want = 'silo'; else if (n('house') < 12) want = 'house';
      if (want && put(want)) want = null;
    }
    if (!me.study && n('lab') && r.metal > 60) { const k = PLAN[me.style].find(k => !me.tech[k] && TECH[k].req.every(q => me.tech[q])); if (k) study(T, k); }
    // colonies send crystal home
    if (n('port') && S.t > 230 && r.metal > 170) { const mineN = S.W.filter(W => W.id !== w && !W.dead && S.stat[W.id][T].n).length, c = mineN < 1 + Math.floor(S.t / 420) && S.W.filter(W => !W.dead && W.id !== w && !S.B.some(b => b.w === W.id && (b.k === 'hq' || b.o === T || foes(b.o, T))) && !S.pods.some(p => p.col && p.to === W.id && p.o === T)).sort((a, b) => (b.parent === w) - (a.parent === w) || flight(w, a.id, T) - flight(w, b.id, T))[0]; if (c) { const o = c.main.filter(t => !c.ore[t] && !c.occ[t] && [...ring(c.id, t, 3).keys()].filter(x => c.ore[x]).length > 1); if (o.length) colony(T, w, c.id, o[Math.floor(rnd() * o.length)]); } }
    for (const W of S.W) if (W.id !== w && !W.dead && S.stat[W.id][T].n && r.metal > 60 && pend < 4) { const s = S.stat[W.id][T], late = W.moon && tech(T, 'engines') && S.t > (me.mul > 1.1 ? 1600 : 2300); if (s.en - s.use < 2) put('power', W.id); else if (late && s.pop - s.work >= 4 && count(T, 'engine', W.id) < 2) put('engine', W.id); else if (s.pop - s.work < 4) put('house', W.id); else if (count(T, 'mine', W.id) < 4) put('mine', W.id); else if (count(T, 'turret', W.id) < 2) put('turret', W.id); }
    { const m = S.W.find(W => W.moon && !W.dead && !W.smash && engines(T, W.id) >= 2); if (!m) me.drop = 0; else if (!me.drop) me.drop = S.t + 75; else if (S.t > me.drop) { const v = S.T.map((t, i) => i).filter(i => foes(i, T) && !S.T[i].dead && !S.W[S.T[i].home].dead && !S.B.some(b => b.k === 'hq' && b.w === S.T[i].home && !foes(b.o, T)))[0]; if (v !== undefined) smash(T, m.id, S.T[v].home); } }
    // army
    const keep = want ? B[want].cost.metal || 0 : 0, mine = S.U.filter(u => u.o === T && u.w === w), roll = rnd(), ok = k => !needs(T, U[k]) && r.crystal >= (U[k].cost.crystal || 0); let k = roll < .36 ? 'bot' : roll < .72 ? 'tank' : roll < .88 ? 'arty' : 'air'; if (ok('titan') && rnd() < .5) k = 'titan'; if (!ok(k)) k = roll < .5 ? 'bot' : 'tank'; if (n('factory') && r.metal - keep > U[k].cost.metal && mine.length < 45) train(T, w, k);
    const live = S.T.map((_, i) => i).filter(i => foes(i, T) && !S.T[i].dead), here = S.U.filter(u => foes(u.o, T) && u.w === w); if (!live.length) return; if (here.length && me.plan < S.t) { order(mine, w, here[0].tile); me.plan = S.t + 5; }
    if (!live.includes(me.aim)) me.aim = live[Math.floor(rnd() * live.length)]; const foe = S.B.filter(b => b.o === me.aim && !b.gone);
    if (!me.wave) me.wave = (easy ? 520 : me.mul > 1.4 ? 250 : me.mul > 1.1 ? 290 : 390) * y.wave + (T > 1 ? T * 55 : 0);
    if (S.t > me.wave && n('port') && !here.length) { const size = Math.max(4, Math.min(34, Math.round((4 + S.t / 75) * (easy ? .7 : 1) * y.size * (S.t > 2400 ? 1.6 : 1)))); if (mine.length >= size + 3) { const tg = foe.filter(b => b.k !== 'turret'), tgt = rnd() < .3 ? tg[Math.floor(rnd() * tg.length)] : foe.find(b => b.k === 'hq') || tg[0]; if (tgt) { const W = S.W[tgt.w], g = G(tgt.w); if (tgt.w === w) order(mine.slice(0, size), w, tgt.tile); else { const far = W.main.filter(t => { const d = dist(tgt.w, g.P[t], bpos(tgt)); return d > 22 && d < 36; }), at = far.length ? far[Math.floor(rnd() * far.length)] : tgt.tile; launch(T, mine.slice(0, size), tgt.w, at); if (human(me.aim)) say(`${me.name} is launching an army at ${W.name}. Get ready`, 'bad', tgt.w, at, me.aim); } me.wave = S.t + (easy ? 190 : me.mul > 1.1 ? 105 : 140) * y.wave * (live.length > 1 ? 1.25 : 1); me.aim = live[Math.floor(rnd() * live.length)]; } } }
    if (me.mul >= 1 && S.t > 1150 && rnd() < .04 && foe.length && r.metal > 320 && S.B.some(b => b.o === T && b.k === 'silo' && b.prog >= 1 && !b.load)) { const c = foe.filter(b => b.k !== 'hq'), q = c[Math.floor(rnd() * c.length)]; if (q) nuke(T, q.w, q.tile); }
    for (const u of S.U) if (u.o === T && u.w !== w && !u.ord && !u.tg) { const t = S.B.filter(b => foes(b.o, T) && b.w === u.w && !b.gone).sort((a, b) => dist(u.w, u.p, bpos(a)) - dist(u.w, u.p, bpos(b)))[0]; if (t) u.ord = { k: 'go', tile: t.tile, tg: t.id }; }
  }
  // ---------- every player action goes through here, so single player, multiplayer and replays behave the same
  const int = v => Number.isInteger(v) ? v : -1, okW = w => int(w) >= 0 && w < S.W.length, okT = (w, t) => okW(w) && int(t) >= 0 && t < S.W[w].type.length;
  const mineU = (T, l) => (Array.isArray(l) ? l : []).slice(0, 200).map(i => units.get(i)).filter(u => u && u.o === T && !u.gone);
  function exec(T, c) {
    if (!c || !S.T[T] || S.over) return ''; if (c.a === 'leave') { const t = S.T[T]; t.human = false; t.level = 'normal'; t.mul = 1; say(`${t.name} left. A computer player takes over`, 'info'); return ''; } if (S.T[T].dead) return 'You are out of the war';
    switch (c.a) {
      case 'place': return okT(c.w, c.tile) && B[c.k] && c.k !== 'hq' && c.k !== 'outpost' ? place(T, c.w, c.tile, c.k) : 'Not allowed'; case 'train': return okW(c.w) && U[c.k] ? train(T, c.w, c.k) : 'Not allowed'; case 'sell': sell(T, c.id); return '';
      case 'order': if (okT(c.w, c.tile)) order(mineU(T, c.ids), c.w, c.tile, { tg: int(c.tg) > 0 && alive(c.tg) && foes(alive(c.tg).o, T) ? c.tg : 0 }); return ''; case 'stop': for (const u of mineU(T, c.ids)) { u.ord = null; u.tg = 0; } return ''; case 'launch': return okT(c.w, c.tile) ? launch(T, mineU(T, c.ids), c.w, c.tile) : 'Not allowed';
      case 'colony': return okT(c.w, c.tile) ? colony(T, int(c.from), c.w, c.tile) : 'Not allowed'; case 'nuke': return okT(c.w, c.tile) ? nuke(T, c.w, c.tile) : 'Not allowed'; case 'smash': return okW(c.w) && okW(c.to) ? smash(T, c.w, c.to) : 'Not allowed'; case 'rally': { const b = blds.get(c.id); if (b && b.o === T && okT(b.w, c.tile)) b.rally = c.tile; return ''; }
      case 'study': return TECH[c.k] ? study(T, c.k) : 'Not allowed'; case 'unstudy': unstudy(T); return ''; case 'reward': if (S.T.filter(t => t.human).length === 1) S.T[T].res.metal += Math.max(0, Math.min(200, int(c.n))); return '';
    } return 'Not allowed';
  }
  // a fingerprint of the match, used to check that every player's game is identical
  function hash() { let h = 2166136261; const mix = v => { h = Math.imul(h ^ (Math.round(v * 1000) | 0), 16777619); }; mix(S.seed % 1e6); mix(S.n); for (const u of S.U) { mix(u.id); mix(u.hp); mix(u.p[0]); mix(u.p[1]); mix(u.p[2]); } for (const b of S.B) { mix(b.id); mix(b.hp); } for (const t of S.T) { mix(t.res.metal); mix(t.res.crystal); } return h >>> 0; }
  const drain = () => { const f = fx; fx = []; return f; };
  return { geo, B, U, BK, UK, TECH, TK, BRANCH, LEVELS, STYLES, AINAMES, NUKE, exec, hash, foes, colonyCost, tech, needs, canStudy, study, unstudy, labSpeed, maxHp, ustat,  create, load, step, drain, get S() { return S; }, norm, dot, cross, pos, tileAt, territory, canPlace, place, sell, train, order, launch, colony, nuke, smash, engines, count, cap, army, lack, can, dist, ring, stats, addU, addB, doom, bld: id => blds.get(id), unit: id => units.get(id), bpos, field };
})();
if (typeof module !== 'undefined') module.exports = Sim;
