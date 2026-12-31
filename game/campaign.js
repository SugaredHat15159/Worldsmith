/* Conquest: a chain of battles across a galaxy. Every star is a real match. What you win there, you keep for the next one.
   The galaxy is worked out again from its number, so a save only holds what you did. */
const Conquest = (() => {
  const KEY = 'ws-conquest', Rules = typeof Sim !== 'undefined' ? Sim : require('./sim.js');
  // own random numbers, so that the same galaxy number always gives the same galaxy
  const dice = seed => { let a = (seed ^ 0x51ab37c9) >>> 0; const r = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; for (let i = 0; i < 4; i++) r(); return r; };
  const SIZES = { small: { name: 'Small', tip: '12 stars, two rivals', n: 12, r: 2 }, medium: { name: 'Medium', tip: '18 stars, three rivals', n: 18, r: 3 }, large: { name: 'Large', tip: '28 stars, three rivals', n: 28, r: 3 } };
  // from: how good the first enemies are, to: how good the last ones are (relaxed, normal, hard, brutal). eco: income of a stronghold
  const SKILL = { easy: { name: 'Easy', tip: 'Relaxed near you, normal at the strongholds', from: 0, to: 1.2, eco: 1 }, normal: { name: 'Normal', tip: 'Relaxed at first, hard at the end', from: 0, to: 2.4, eco: 1.15 }, hard: { name: 'Hard', tip: 'Normal at first, brutal at the end', from: 1, to: 3.3, eco: 1.3 }, brutal: { name: 'Brutal', tip: 'Hard from the first battle', from: 2, to: 3.9, eco: 1.5 } }, LV = ['relaxed', 'normal', 'hard', 'brutal'];
  const RIVALS = [
    { name: 'Ember League', lead: 'Marshal Oduya', tip: 'Heavy columns of vehicles. Their armour takes 20% less damage', col: '#e0603a', paint: 6, style: 'armour', mod: { hp: { veh: 1.25 } } },
    { name: 'Pale Swarm', lead: 'Director Vance', tip: 'Bots from many factories, all the time. Their bots are 20% faster', col: '#c9b458', paint: 3, style: 'swarm', mod: { spd: { bot: 1.2 } } },
    { name: 'Iron Tide', lead: 'Admiral Kesh', tip: 'Digs in and builds big. Their defences do 25% more damage', col: '#a06be0', paint: 2, style: 'fortress', mod: { dmg: { gun: 1.25, art: 1.25 } } }];
  // what is locked until you find it
  const LOCKED = { veh1: ['factory'], veh2: ['vehadv'], bot1: ['botfac'], bot2: ['botadv'], air1: ['airfac'], air2: ['airadv'], sea1: ['dock'], sea2: ['dockadv', 'torp2'], orb: ['port', 'yard', 'deepr'], art: ['mortar', 'lobber', 'howie'], def: ['turret2', 'aa2', 'tac', 'spire', 'mendt', 'jammer', 'radar2', 'anti'], sup: ['silo', 'lance', 'meteor', 'rock', 'stasis', 'well', 'node', 'engine', 'ragna', 'ucannon', 'daystar', 'dome', 'aegis'], titan: ['goliath', 'thunderhead', 'ironclad', 'tidebreaker'] };
  const START = {
    vehicles: { name: 'Vehicles', tip: 'Vehicle plants of both tiers', open: ['veh1', 'veh2'] }, bots: { name: 'Bots', tip: 'Bot bays of both tiers', open: ['bot1', 'bot2'] }, air: { name: 'Aircraft', tip: 'Airfields of both tiers, and better defences', open: ['air1', 'air2', 'def'] },
    mixed: { name: 'Combined arms', tip: 'Bots, vehicles and aircraft, but only Tier 1', open: ['bot1', 'veh1', 'air1'] }, general: { name: 'General', tip: 'Tier 1 vehicles, and a computer ally in every battle', open: ['veh1'], ally: 1 },
    gunner: { name: 'Gunner', tip: 'Tier 1 bots, and artillery for half the price', open: ['bot1', 'art'], mod: { cost: { art: .5 } } }, duelist: { name: 'Duelist', tip: 'Tier 1 vehicles, and a Commander twice as tough, 50% faster, with 25% more damage', open: ['veh1'], mod: { hp: { cmdr: 2 }, spd: { cmdr: 1.5 }, dmg: { cmdr: 1.25 } } } };
  // technology. open: unlocks. need: at least one of these must be open for it to be worth offering. w: how often it turns up
  const ARMS = [['bot', 'Bot', 'bots', 'bot1', 1.5], ['veh', 'Vehicle', 'vehicles', 'veh1', 1.5], ['air', 'Air', 'aircraft', 'air1', 1.25], ['sea', 'Naval', 'ships', 'sea1', 1.5], ['orb', 'Orbital', 'orbital ships', 'orb', 1.5]];
  const CARDS = {
    veh1: { name: 'Vehicle plants', tip: 'Build Tier 1 vehicles', open: ['veh1'], w: 90 }, bot1: { name: 'Bot bays', tip: 'Build Tier 1 bots', open: ['bot1'], w: 90 }, air1: { name: 'Airfields', tip: 'Build Tier 1 aircraft', open: ['air1'], w: 90 }, sea1: { name: 'Docks', tip: 'Build Tier 1 ships, where there is water', open: ['sea1'], w: 45 },
    veh2: { name: 'Advanced vehicles', tip: 'Build Tier 2 vehicles', open: ['veh2'], need: ['veh1'], w: 110 }, bot2: { name: 'Advanced bots', tip: 'Build Tier 2 bots', open: ['bot2'], need: ['bot1'], w: 110 }, air2: { name: 'Advanced aircraft', tip: 'Build Tier 2 aircraft', open: ['air2'], need: ['air1'], w: 80 }, sea2: { name: 'Advanced ships', tip: 'Build Tier 2 ships and the Kraken battery', open: ['sea2'], need: ['sea1'], w: 50 },
    orb: { name: 'Orbital works', tip: 'Orbital launchers, Orbital factories and the Deep space array', open: ['orb'], w: 70 }, art: { name: 'Artillery', tip: 'Mortar pits, Pod lobbers and Howitzers', open: ['art'], w: 60 }, def: { name: 'Advanced defences', tip: 'Tier 2 turrets, Missile batteries, Storm spires, Nanite towers, Deep radar and Interceptor silos', open: ['def'], w: 70 },
    sup: { name: 'Superweapons', tip: 'Missile silos and everything larger, and the great shields', open: ['sup'], late: 1, w: 60 }, titan: { name: 'Titans', tip: 'Advanced Fabricators can build all titans', open: ['titan'], need: ['veh2', 'bot2', 'air2', 'sea2'], late: 1, w: 60 },
    cdr: { name: 'Combat Commander', tip: 'Your Commander is twice as tough, twice as fast and does 25% more damage', mod: { hp: { cmdr: 2 }, spd: { cmdr: 2 }, dmg: { cmdr: 1.25 } }, w: 40 }, rate: { name: 'Faster fabrication', tip: 'Everything builds 50% faster', mod: { rate: 1.5 }, w: 60 }, eco: { name: 'Rich harvest', tip: '25% more metal and energy, and twice the storage', mod: { eco: 1.25, store: 2 }, w: 60 }, store: { name: 'Deep stores', tip: 'Your stores hold four times as much', mod: { store: 4 }, w: 25 },
    walls: { name: 'Hardened structures', tip: 'All buildings are 50% tougher, and defences do 25% more damage', mod: { hp: { gun: 1.5, art: 1.5, eco: 1.5, bld: 1.5, super: 1.5 }, dmg: { gun: 1.25, art: 1.25 } }, w: 50 }, cgun: { name: 'Cheap defences', tip: 'Defences cost half the metal', mod: { cost: { gun: .5 } }, w: 35 }, ceco: { name: 'Cheap economy', tip: 'Mines, power and stores cost half the metal', mod: { cost: { eco: .5 } }, w: 45 }, cart: { name: 'Cheap artillery', tip: 'Artillery buildings cost a quarter of the metal', mod: { cost: { art: .25 } }, need: ['art'], w: 35 }, csup: { name: 'Cheap superweapons', tip: 'Superweapons cost a quarter of the metal', mod: { cost: { super: .25 } }, need: ['sup'], w: 35 }, ctit: { name: 'Cheap titans', tip: 'Titans cost half the metal', mod: { cost: { titan: .5 } }, need: ['titan'], w: 40 },
    ally: { name: 'Sub-commander', tip: 'A computer ally fights beside you in every battle', ally: 1, w: 55 }, ally2: { name: 'Veteran staff', tip: 'Your computer ally becomes one step better', ally: 1, after: 'ally', w: 45 }, slot: { name: 'Command deck', tip: 'One more place for technology. Takes up no place itself', free: 1, many: 1, w: 45 },
    ...Object.fromEntries(ARMS.flatMap(([c, n, l, need, v]) => [[c + 'C', { name: `${n} combat`, tip: `Your ${l} are ${v === 1.25 ? '25' : '50'}% faster, 50% tougher and do 25% more damage`, mod: { hp: { [c]: 1.5 }, dmg: { [c]: 1.25 }, spd: { [c]: v } }, need: [need], late: 1, w: 35 }], [c + 'D', { name: `${n} ammunition`, tip: `Your ${l} do 25% more damage`, mod: { dmg: { [c]: 1.25 } }, need: [need], w: 30 }], [c + 'H', { name: `${n} armour`, tip: `Your ${l} are 50% tougher`, mod: { hp: { [c]: 1.5 } }, need: [need], w: 30 }], [c + 'S', { name: `${n} engines`, tip: `Your ${l} are ${v === 1.25 ? '25' : '50'}% faster`, mod: { spd: { [c]: v } }, need: [need], w: 25 }], [c + 'M', { name: `${n} fabrication`, tip: `Your ${l} cost 25% less metal`, mod: { cost: { [c]: .75 } }, need: [need], w: 30 }]])) };
  const SLOTS = 5;

  // ---------- the galaxy: stars that keep their distance, joined to their true neighbours only (no third star lies nearer to both)
  const made = new Map();
  function galaxy(seed, size, skill) {
    const id = [seed, size, skill].join(); if (made.has(id)) return made.get(id); const { n, r: nr } = SIZES[size], K = SKILL[skill], r = dice(seed), L = [], gap = n > 20 ? 11.5 : n > 14 ? 13.5 : 16;
    for (let i = 0, g = gap; L.length < n; i++) { if (i > 400) { i = 0; g *= .92; } const x = 6 + r() * 88, y = 7 + r() * 46; if (L.every(s => Math.hypot(s.x - x, s.y - y) > g)) L.push({ x, y }); }
    L.sort((a, b) => a.x - b.x); const D = (a, b) => Math.hypot(L[a].x - L[b].x, L[a].y - L[b].y); L.forEach((s, i) => { s.id = i; s.to = []; });
    for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) if (L.every((_, c) => c === a || c === b || Math.max(D(a, c), D(b, c)) >= D(a, b))) { L[a].to.push(b); L[b].to.push(a); }
    const walk = from => { const d = L.map(() => -1), q = [from]; d[from] = 0; for (const a of q) for (const b of L[a].to) if (d[b] < 0) { d[b] = d[a] + 1; q.push(b); } return d; }, far = walk(0), top = Math.max(...far); L.forEach((s, i) => { s.d = far[i]; s.own = -1; s.foes = 0; });
    // every battlefield has land for everybody, and near your home it is not mostly sea
    for (const s of L) for (let k = 0; k < 40; k++) { s.sys = 1 + Math.floor(r() * 99999); const y = Rules.makeSystem(s.sys), h = y.worlds[y.homes[0]].kind; if (h !== 'deep' && h !== 'gas' && !(h === 'ocean' && s.d < 3) && !L.some(q => q !== s && q.name === y.name.replace(/ system$/i, ''))) { s.name = y.name.replace(/ system$/i, ''); break; } }
    // strongholds: far from you and from each other
    const boss = []; for (let k = 0; k < nr; k++) { let best = -1, bs = -1; for (let i = 1; i < n; i++) { if (boss.includes(i)) continue; const v = far[i] + (far[i] < top * .6 ? -50 : 0) + (boss.length ? 1.4 * Math.min(...boss.map(b => walk(b)[i])) : 0); if (v > bs) { bs = v; best = i; } } boss.push(best); }
    const turn = Math.floor(r() * 3), order = [0, 1, 2].map(i => (i + turn) % 3), from = boss.map(walk); L.forEach((s, i) => { if (!i) return; let k = 0; for (let j = 1; j < nr; j++) if (from[j][i] < from[k][i]) k = j; s.own = order[k]; s.boss = boss.includes(i); const f = s.boss ? 1 : top > 1 ? (s.d - 1) / Math.max(1, top - 1) : 0; if (s.boss) s.own = order[boss.indexOf(i)]; s.quiet = !s.boss && s.d > 0 && r() < (s.d === 1 ? .34 : .2); const lv = K.from + (K.to - K.from) * f; s.level = LV[Math.max(0, Math.min(3, Math.floor(lv + (s.boss ? .3 : r() * .5))))]; s.foes = s.quiet ? 0 : s.boss ? 2 : f > .55 && r() < .3 ? 2 : 1; s.eco = s.boss ? K.eco : 1; });
    // there is always a first fight that can be reached
    if (L[0].to.every(i => L[i].quiet)) { const s = L[L[0].to[0]]; s.quiet = false; s.foes = 1; }
    const g = { stars: L, boss, nr, top }; made.set(id, g); return g;
  }
  const map = c => galaxy(c.seed, c.size, c.skill);

  // ---------- the run
  const begin = o => ({ v: 1, seed: (o.seed >>> 0) || 1, size: SIZES[o.size] ? o.size : 'small', skill: SKILL[o.skill] ? o.skill : 'normal', start: START[o.start] ? o.start : 'vehicles', once: o.once ? 1 : 0, cards: [], won: [0], pend: null, fight: null, wins: 0, losses: 0, min: 0, over: 0 });
  const store = c => { try { c ? localStorage.setItem(KEY, JSON.stringify(c)) : localStorage.removeItem(KEY); return true; } catch { return false; } }, fetch = () => { try { const c = JSON.parse(localStorage.getItem(KEY)); return c && c.v === 1 && SIZES[c.size] && SKILL[c.skill] && START[c.start] && Array.isArray(c.won) && Array.isArray(c.cards) ? c : null; } catch { return null; } };
  const open = c => new Set([...START[c.start].open, ...c.cards.flatMap(k => CARDS[k].open || [])]), locks = c => { const o = open(c); return Object.keys(LOCKED).filter(k => !o.has(k)).flatMap(k => LOCKED[k]); };
  const room = c => SLOTS + c.cards.filter(k => k === 'slot').length, used = c => c.cards.filter(k => !CARDS[k].free).length, allies = c => (START[c.start].ally || 0) + c.cards.reduce((n, k) => n + (CARDS[k].ally || 0), 0);
  const sum = c => { const m = {}; for (const q of [START[c.start].mod, ...c.cards.map(k => CARDS[k].mod)]) if (q) for (const k in q) if (typeof q[k] === 'number') m[k] = (m[k] || 1) * q[k]; else for (const j in q[k]) (m[k] ||= {})[j] = (m[k][j] || 1) * q[k][j]; return m; };
  const reach = (c, i) => { const s = map(c).stars[i]; return !!s && !c.over && !c.won.includes(i) && s.to.some(j => c.won.includes(j)); };
  // three offers for one star. The same star always offers the same to the same collection
  function deal(c, i) {
    const s = map(c).stars[i], has = open(c), late = s.d / map(c).top, r = dice(c.seed * 31 + i * 7919 + c.cards.length * 13), L = Object.entries(CARDS).filter(([k, d]) => (d.many || !c.cards.includes(k)) && !(d.open && d.open.every(o => has.has(o))) && !(d.need && !d.need.some(o => has.has(o))) && !(d.after === 'ally' && !allies(c)) && !(k === 'ally' && allies(c)) && !(k === 'slot' && room(c) >= 9) && !(d.late && late < .3)).map(([k, d]) => [k, d.w * (s.boss && d.late ? 3 : 1)]), out = [];
    while (out.length < 3 && L.length) { let x = r() * L.reduce((n, q) => n + q[1], 0), j = 0; while (j < L.length - 1 && (x -= L[j][1]) > 0) j++; out.push(L.splice(j, 1)[0][0]); } return out;
  }
  const take = (c, i) => { if (!c.won.includes(i)) c.won.push(i); c.pend = { i, l: deal(c, i) }; if (!c.pend.l.length) c.pend = null; const g = map(c); if (g.boss.every(b => c.won.includes(b))) c.over = 1; c.fight = null; };
  // a quiet star is searched, not fought over
  const search = (c, i) => { if (!reach(c, i) || !map(c).stars[i].quiet || c.pend) return false; take(c, i); return true; };
  const pick = (c, k, drop) => { if (!c.pend || !c.pend.l.includes(k)) return 'Not on offer'; const d = CARDS[k]; if (!d.free && used(c) >= room(c)) { const at = c.cards.indexOf(drop); if (at < 0 || CARDS[drop].free) return 'All places are taken. Choose what to give up'; c.cards.splice(at, 1); if (drop === 'ally') c.cards = c.cards.filter(q => q !== 'ally2' || START[c.start].ally); } c.cards.push(k); c.pend = null; return ''; }, skip = c => { c.pend = null; };
  // the match behind a star
  function match(c, i, me = {}) {
    const s = map(c).stars[i], R = RIVALS[s.own], n = allies(c), teams = [{ human: true, name: me.name, look: me.look, brief: me.brief, col: me.col, side: 0, mod: sum(c), lock: locks(c) }];
    if (n) teams.push({ name: 'Sub-commander', level: LV[Math.min(3, (c.skill === 'easy' ? 0 : 1) + n - 1)], style: 'balanced', side: 0 });
    for (let k = 0; k < s.foes; k++) teams.push({ name: s.boss && !k ? R.lead : R.name, level: k ? LV[Math.max(0, LV.indexOf(s.level) - 1)] : s.level, style: k ? 'rusher' : R.style, side: 1, ...(k ? {} : { col: R.paint }), mod: R.mod, eco: k ? 1 : s.eco });
    return { seed: s.sys, system: 'random', mode: 'war', start: 'same', fog: true, succ: false, flee: false, cities: false, stores: 'standard', pace: 'normal', diplomacy: false, teams };
  }
  const attack = (c, i) => { if (!reach(c, i) || map(c).stars[i].quiet || c.pend) return false; c.fight = i; return true; };
  const result = (c, i, win, min = 0) => { if (c.over || c.won.includes(i)) return; c.min += min; if (win) { c.wins++; take(c, i); } else { c.losses++; c.fight = null; if (c.once) c.over = -1; } };
  return { SIZES, SKILL, RIVALS, START, CARDS, LOCKED, SLOTS, galaxy, map, begin, store, fetch, open, locks, room, used, allies, sum, reach, deal, search, pick, skip, match, attack, result };
})();
if (typeof module !== 'undefined') module.exports = Conquest;
