/* The campaign: one solar system that remembers everything. Every planet keeps its bases, wrecks, craters and garrison from one battle to the next.
   The planets go on moving round their sun, and only what is close enough can be reached, so the front changes every turn.
   This file is the war between the battles. A battle itself is a normal match: match() describes it, result() takes in what Sim.keep() saved. */
const Saga = (() => {
  const KEY = 'ws-saga', KEY2 = 'ws-saga2', Rules = typeof Sim !== 'undefined' ? Sim : require('./sim.js');
  const REACH = 62, CARRY = 80, STAY = 80, PRICE = 1500, MOON = 6000, FIX = 8000, TOW = 4000, BESIDE = 20;
  const SIZES = { small: { name: 'Small', tip: '5 planets, one rival who holds three', n: 5, r: 1 }, medium: { name: 'Medium', tip: '7 planets, two rivals', n: 7, r: 2 }, large: { name: 'Large', tip: '9 planets, three rivals', n: 9, r: 3 } };
  // lv: how good the computer fights, now and after ten turns. grow: how fast rivals arm. peace: turns before anyone comes for you. rest: turns after an attack without another one. moon: the first turn a rival may throw one. learn: turns between two new technologies of a rival
  const SKILL = { easy: { name: 'Easy', tip: 'Rivals arm slowly and leave you time', lv: ['relaxed', 'normal'], grow: .6, peace: 5, rest: 3, moon: 12, learn: 6 }, normal: { name: 'Normal', tip: 'Rivals grow as fast as you do', lv: ['normal', 'normal'], grow: 1, peace: 3, rest: 2, moon: 8, learn: 5 }, hard: { name: 'Hard', tip: 'Strong rivals who come early', lv: ['hard', 'brutal'], grow: 1.5, peace: 2, rest: 1, moon: 6, learn: 4 } };
  const RIVALS = [{ name: 'Harrow Combine', paint: 1, col: '#e8806c', style: 'armour', know: ['veh2', 'art', 'ironclad'] }, { name: 'Vael Directorate', paint: 3, col: '#e3b25c', style: 'fortress', know: ['bot2', 'def', 'goliath'] }, { name: 'Sunder Clans', paint: 2, col: '#b795e0', style: 'swarm', know: ['air2', 'orb', 'thunderhead'] }];
  const PACKS = { tanks: { name: '10 Maulers', l: { tank: 10 } }, bots: { name: '20 Scrappers', l: { bot: 20 } }, guns: { name: '12 Lobbers', l: { gren: 12 } }, flak: { name: '5 Thornbacks, 5 Skyhooks', l: { flak: 5, aabot: 5 } }, wings: { name: '6 Falcons, 6 Stormcrows', l: { fight: 6, bomber: 6 } }, build: { name: '6 Fabricators', l: { mender: 6 } },
    heavy: { name: '5 Bulldogs', l: { heavy: 5 }, need: 'veh2' }, siege: { name: '3 Longshots', l: { arty: 3 }, need: 'veh2' }, bots2: { name: '6 Breakers', l: { brute: 6 }, need: 'bot2' }, wings2: { name: '4 Peregrines', l: { fight2: 4 }, need: 'air2' } };
  const LORE = Rules.LORE, ALL = Object.keys(LORE), TITANS = ['goliath', 'thunderhead', 'ironclad', 'tidebreaker'], NEED = { heavy: 'veh2', arty: 'veh2', flak2: 'veh2', ram: 'veh2', brute: 'bot2', tacbot: 'bot2', fight2: 'air2' };
  const dice = (...s) => { let a = 0x51ab37c9; for (const x of s) a = Math.imul(a ^ (x | 0), 2654435761) + 0x9e3779b9 >>> 0; const r = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; for (let i = 0; i < 4; i++) r(); return r; };
  const price = k => (Rules.BAL.U[k] || { metal: /^t\d$/.test(k) ? 30000 : 0 }).metal || 0, sum = (l, f) => l.reduce((n, x) => n + f(x), 0), costOf = k => sum(Object.entries(PACKS[k].l), ([u, n]) => price(u) * n);

  // ---------- with a friend: one side with two Commanders. The planets, the technology and the war are shared. Each has a place, an army and metal of their own: the first one's are
  // in the campaign itself (at, metal, stay), the second one's in c.p2. Soldiers, buildings and ships of the second carry a 1 at the end of their entry. A turn is over when both have chosen
  const DUO = { metal: 3000, share: .6, grow: 1.4, stay: 140 }, cm = (c, P) => P ? c.p2 : c, his = (c, u) => c.p2 && u[6] ? 1 : 0;
  const share = c => Math.round(income(c) * (c.p2 ? DUO.share : 1)), pay = (c, m) => { if (!c.p2) c.metal += m; else { c.metal += Math.round(m / 2); c.p2.metal += Math.round(m / 2); } };

  function begin({ seed, size = 'medium', skill = 'normal', danger = 'off', duo = false }) {
    const { n, r: nr } = SIZES[size], r = dice(seed, 1), names = []; for (let s = seed; names.length < n * 2; s++) for (const w of Rules.makeSystem(s >>> 0).worlds) if (!names.includes(w.name)) names.push(w.name);
    const bag = [], kinds = Rules.STAND.kind, lands = ['continents', 'ridges', 'highlands', 'craters', 'continents']; while (bag.length < n) { const l = [...kinds]; while (l.length) bag.push(l.splice(Math.floor(r() * l.length), 1)[0]); }
    const pl = Array.from({ length: n }, (_, i) => ({ name: names[i], kind: bag[i], land: lands[Math.floor(r() * lands.length)], hue: +((r() - .5) * .07).toFixed(3), moon: r() < .45 ? names[n + i] : '', orb: +(24 + 64 * i / (n - 1)).toFixed(1), ang: +(r() * 6.283).toFixed(3), own: -1, fort: 0, st: null }));
    // you start in the middle, the rivals as far from you and from each other as the orbits allow
    const homes = [Math.floor(n / 2)], left = pl.map((_, i) => i).filter(i => i !== homes[0]); const c = { v: 2, danger, tech: [], moon: null, aces: [], fallen: [], seed: seed >>> 0, size, skill, turn: 1, last: 1, calm: 0, at: homes[0], metal: 4000, pl, rv: [], raid: null, bat: null, stay: [], log: [], won: 0, lost: 0, min: 0, over: 0 };
    for (let k = 0; k < nr; k++) { left.sort((a, b) => Math.min(...homes.map(h => Math.abs(b - h))) - Math.min(...homes.map(h => Math.abs(a - h))) || a - b); homes.push(left.shift()); c.rv.push({ k, pow: 2600 * SKILL[skill].grow, tech: nr === 1 ? ['veh2', 'art', 'ironclad', 'bot2'] : [...RIVALS[k].know], plan: null, mad: -1 }); }
    pl[homes[0]].own = 0; pl[homes[0]].fort = 18; pl[homes[0]].st = { bld: [], gar: gang({ bot: 8, tank: 6, mender: 3, flak: 2 }), fleet: [], saved: null, base: null };
    if (duo) { c.p2 = { at: c.at, metal: DUO.metal, stay: [], name: 'Friend' }; c.metal = DUO.metal; c.pick = [null, null]; pl[homes[0]].st.gar.push(...gang({ bot: 8, tank: 6, mender: 3, flak: 2 }).map(u => trip(u, 1))); }
    c.rv.forEach((_, k) => { const p = pl[homes[k + 1]]; p.own = k + 1; p.fort = 20; });
    // everyone already holds a second planet next to home. In a small system the rival has three, in a larger one a planet is still free
    for (let k = 0; left.length > (n > 5 ? 1 : 0); k++) { const o = (k + 1) % (nr + 1), h = homes[o]; left.sort((a, b) => Math.abs(a - h) - Math.abs(b - h) || a - b); const p = pl[left.shift()]; p.own = o; p.fort = 14; }
    note(c, `The war begins. ${pl[homes[0]].name} is your home`); return c;
  }
  const gang = o => Object.entries(o).flatMap(([k, n]) => Array.from({ length: n }, () => [0, k, 1])), note = (c, t, tone = 'info') => { c.log.unshift([c.turn, t, tone]); c.log.length = Math.min(c.log.length, 24); };

  // ---------- where the planets are. Inner planets go round faster
  const pace = orb => .62 * Math.pow(24 / orb, 1.5), angle = (p, turn) => p.ang + turn * pace(p.orb), place = (c, i, turn = c.turn) => { const [r, a] = polar(c, i, turn); return [Math.cos(a) * r, Math.sin(a) * r]; };
  // orbit and angle at some turn. A planet with engines (p.mv: { to, off beside it, t turns left, by }) covers an even share of what is left every turn, round the sun and never through it
  function polar(c, i, turn) { const p = c.pl[i], m = p.mv; if (!m || turn <= c.turn || !c.pl[m.to]) return [p.orb, angle(p, turn)]; let s = [p.orb, angle(p, c.turn)], T = c.turn, t = m.t; for (;;) { const n = T + 1, a = s[1] + pace(s[0]); let to = [s[0], a]; if (t > 0) { const [r, b] = polar(c, m.to, n), d = b + m.off - a, w = Math.atan2(Math.sin(d), Math.cos(d)); to = [s[0] + (r - s[0]) / t, a + w / t]; t--; } if (n >= turn) { const k = turn - T; return [s[0] + (to[0] - s[0]) * k, s[1] + (to[1] - s[1]) * k]; } s = to; T = n; } }
  const gap = (c, a, b, turn) => { const p = place(c, a, turn), q = place(c, b, turn); return Math.hypot(p[0] - q[0], p[1] - q[1]); }, 
    // the longer nobody fights, the further everyone can go, so a war cannot get stuck
    reach = (c, turn = c.turn) => REACH + Math.min(120, Math.max(0, turn - c.last - 2) * 8), near = (c, a, b, turn) => a !== b && gap(c, a, b, turn) <= reach(c, turn);
  const mine = (c, o = 0) => c.pl.map((p, i) => p.own === o ? i : -1).filter(i => i >= 0), rival = (c, o) => o > 0 && c.rv[o - 1] ? RIVALS[c.rv[o - 1].k] : null;
  // in how many turns a planet comes into reach of another. 0: now, -1: not in the next eight
  const when = (c, a, b) => { for (let t = 0; t < 9; t++) if (near(c, a, b, c.turn + t)) return t; return -1; };

  // ---------- strength
  const mines = p => p.st && p.st.bld.length ? p.st.bld.filter(b => b[1] === 'mine').length : Rules.FORT.slice(0, p.fort).filter(k => k === 'mine').length, income = (c, o = 0) => sum(mine(c, o), i => 250 + 25 * Math.min(40, mines(c.pl[i])));
  const GUN = { gun1: 350, turret: 600, turret2: 1500, aa: 400, aa2: 900, howie: 1500, mortar: 700, torp: 400, torp2: 900, tac: 1200, spire: 1500 }, troops = p => p.st ? sum(p.st.gar, u => price(u[1]) * u[2]) : 0;
  const guard = p => Math.round(400 + troops(p) + (p.st && p.st.bld.length ? sum(p.st.bld, b => (GUN[b[1]] || 0) * b[5]) + 500 * p.fort : sum(Rules.FORT.slice(0, p.fort), k => GUN[k] || 0)));
  const hold = (c, p) => { const o = c.pl[p].own; return guard(c.pl[p]) + (o > 0 ? c.rv[o - 1].pow / Math.max(1, mine(c, o).length) * .8 : 0); }, odds = (def, att) => Math.max(.05, Math.min(.95, Math.pow(def, 1.4) / (Math.pow(def, 1.4) + Math.pow(att, 1.4))));
  // how hard a planet looks, in words
  const threat = (c, p) => { const x = hold(c, p); return x < 3500 ? 'Lightly held' : x < 8000 ? 'Defended' : x < 16000 ? 'Heavily defended' : 'Fortress'; };
  function troop(budget, turn, r, know = ALL) { const pool = [['bot', 1], ['tank', 1], ['flak', 1], ['gren', 1], ['tesla', 2], ['aabot', 2], ['heavy', 4], ['arty', 4], ['brute', 5], ['bomber', 5], ['flak2', 7], ['ram', 8], ['tacbot', 9], ['fight2', 9]].filter(x => x[1] <= turn && (!NEED[x[0]] || know.includes(NEED[x[0]]))).map(x => x[0]), pick = []; for (let i = 0; i < 5 && pool.length; i++) pick.push(pool.splice(Math.floor(r() * pool.length), 1)[0]); const l = []; for (let i = 0; i < 80 && budget > 0; i++) { const k = pick[i % pick.length]; l.push(r() < Math.min(.5, turn * .025) ? [0, k, 1, null, 1 + Math.floor(r() * Math.min(3, turn / 6))] : [0, k, 1]); budget -= price(k); } return l; }

  // ---------- your army is what stands with your Commander. Ships of the sea stay, and so does every kind you leave behind
  const sea = k => !!(Rules.U[k] && Rules.U[k].sea), army = (c, P = 0) => { const m = cm(c, P), p = c.pl[m.at]; return p.st ? p.st.gar.filter(u => !sea(u[1]) && his(c, u) === P && !m.stay.includes(u[1])).sort((a, b) => !!b[5] - !!a[5] || price(b[1]) - price(a[1])).slice(0, CARRY) : []; };
  function trip(u, who = u[6] || 0) { const l = [0, u[1], u[2]]; if (u[4] || u[5] || who) l.push(null, u[4] || 0); if (u[5] || who) l.push(u[5] || ''); if (who) l.push(1); return l; }
  const blank = () => ({ bld: [], gar: [], fleet: [], saved: null, base: null }), lift = (c, P = 0) => { const l = army(c, P), st = c.pl[cm(c, P).at].st, s = new Set(l); if (st) st.gar = st.gar.filter(u => !s.has(u)); return l; };
  // what you can do with a planet now: attack, land, move, or why not
  function orders(c, p, P = 0) { const q = c.pl[p], m = cm(c, P); if (!q || c.over || c.raid || c.bat) return ''; if (q.own === -2 || p === m.at) return ''; if (!near(c, m.at, p)) return ''; return q.own > 0 ? 'attack' : q.own === 0 ? 'move' : 'land'; }
  function go(c, what, p, P) { const q = c.pl[p], l = lift(c, P); q.st ||= blank(); q.st.gar.push(...l.map(u => trip(u))); if (what === 'land') { q.own = 0; q.fort = 0; note(c, c.p2 ? `${P ? c.p2.name : c.name || 'The host'} took ${q.name} without a fight` : `You took ${q.name} without a fight`, 'good'); } cm(c, P).at = p; }
  function strike(c, p, who) { c.rv[c.pl[p].own - 1].mad = 0; c.bat = { p, kind: 'attack', by: c.pl[p].own, from: c.at, army: who.flatMap(P => lift(c, P)), ...(c.p2 ? { who } : {}), foe: garrison(c, p) }; }
  function act(c, what, p) {
    if (c.over || c.raid || c.bat) return 'Not now'; if (what === 'wait') { next(c); return ''; } if (orders(c, p) !== what) return 'Out of reach';
    if (what === 'attack') { strike(c, p, [0]); return ''; } go(c, what, p, 0); next(c); return '';
  }
  // with a friend: everyone picks, and can pick again until the other one has. alone: the friend is not here, so that side follows the first as well as it can
  const HOW = ['fight', 'garrison', 'leave'];
  function choose(c, P, what, p, alone) {
    if (!c.p2 || c.over || c.bat) return 'Not now'; const k = c.pick ||= [null, null]; if (!what) { k[P] = null; return ''; }
    if (c.raid) { if (!HOW.includes(what)) return 'Somebody is attacking you'; k[P] = { what, p: c.raid.p }; if (alone) k[1 - P] = { ...k[P] }; }
    else { if (what !== 'wait' && !(['attack', 'land', 'move'].includes(what) && orders(c, p, P) === what)) return 'Out of reach'; const o = k[1 - P]; if (what === 'attack' && o && o.what === 'attack' && o.p !== p) return `One attack a turn. The other Commander goes for ${c.pl[o.p].name}, so join that one`; k[P] = what === 'wait' ? { what } : { what, p }; if (alone) k[1 - P] = what === 'attack' && orders(c, p, 1 - P) === 'attack' ? { what, p } : { what: 'wait' }; }
    if (!k[0] || !k[1]) return ''; c.pick = [null, null];
    if (c.raid) return answer(c, HOW.find(h => k.some(x => x.what === h))); const l = [0, 1].filter(P => k[P].what === 'attack');
    for (const P of [0, 1]) if (k[P].what === 'land' || k[P].what === 'move') { const w = orders(c, k[P].p, P); if (w === 'land' || w === 'move') go(c, w, k[P].p, P); } if (l.length) strike(c, k[l[0]].p, l); else next(c); return '';
  }
  function garrison(c, p) { const o = c.pl[p].own, R = c.rv[o - 1], know = strong(c.pl[p]) ? R.tech : [], b = R.pow / Math.max(1, mine(c, o).length) * .8; R.pow -= b * .7; return troop(b, c.turn, dice(c.seed, c.turn, p, 5), know); }
  const buy = (c, k, P = 0) => { const a = cm(c, P), m = PACKS[k] ? costOf(k) : 1e9; if (PACKS[k] && PACKS[k].need && !c.tech.includes(PACKS[k].need)) return 'You have not learned to build those yet'; if (c.over || c.raid || c.bat) return 'Not now'; if (a.metal < m) return 'Not enough metal'; a.metal -= m; const p = c.pl[a.at]; p.st ||= blank(); p.st.gar.push(...gang(PACKS[k].l).map(u => P ? trip(u, 1) : u)); return ''; };
  const fortify = (c, p, P = 0) => { const q = c.pl[p], a = cm(c, P); if (c.over || c.bat || q.own !== 0) return 'Not now'; if (c.raid) return 'Too late, they are already landing'; if (a.metal < PRICE) return 'Not enough metal'; if (q.fort >= 30) return 'There is no room for more'; a.metal -= PRICE; q.fort += q.st && q.st.bld.length ? 3 : 6; return ''; };

  // ---------- aces: soldiers with three chevrons have a name. The list follows them from planet to planet, and whoever is missing has fallen
  function muster(c, where) {
    c.aces ||= []; c.fallen ||= []; if (c.bat) return; const now = new Map(), used = [...c.aces, ...c.fallen].map(a => a.n); c.pl.forEach((p, i) => { if (p.own === 0 && p.st) for (const u of p.st.gar) if ((u[4] || 0) >= 3) { if (!u[5]) { if (u[3] === undefined) u[3] = null; u[5] = Rules.callFor(used, Math.floor(dice(c.seed, used.length, 11)() * 1e6)); } if (!used.includes(u[5])) used.push(u[5]); now.set(u[5], [u[1], i]); } });
    for (const a of c.aces) if (!now.has(a.n)) { const at = where || (c.pl[a.p] || {}).name || ''; c.fallen.unshift({ n: a.n, k: a.k, b: a.b, t: c.turn, at }); note(c, `${a.n} fell on ${at}`, 'bad'); } c.fallen.length = Math.min(c.fallen.length, 60);
    c.aces = [...now].map(([n, [k, p]]) => { const a = c.aces.find(a => a.n === n); return { n, k, p, b: a ? a.b : 0 }; });
  }

  // ---------- wrecked titans on your planets: strip one and you learn to build it, or put it back together and have one now
  const hulks = p => p.st && p.st.saved ? p.st.saved.flatMap((s, w) => s && s.X ? s.X.filter(x => x.hk).map(x => ({ w, x })) : []) : [], clearHulk = (p, h) => { const s = p.st.saved[h.w]; s.X = s.X.filter(x => x !== h.x); }, titan = k => 't' + TITANS.indexOf(k);
  function salvage(c, p, how, P = 0) { const a = cm(c, P), q = c.pl[p], h = hulks(q)[0]; if (c.over || c.bat || c.raid || q.own !== 0 || !h) return 'Not now'; const k = h.x.hk, N = LORE[k].name; if (how === 'fix') { if (a.metal < FIX) return 'Not enough metal'; a.metal -= FIX; q.st.gar.push(trip([0, titan(k), .6], P)); note(c, `The ${N} on ${q.name} stands again`, 'good'); } else { const m = Math.round(h.x.m * .3); a.metal += m; note(c, `You stripped the ${N} on ${q.name} for ${m.toLocaleString('en')} metal${c.tech.includes(k) ? '' : ' and learned to build it'}`, 'good'); if (!c.tech.includes(k)) c.tech.push(k); } clearHulk(q, h); return ''; }
  const teach = (c, o, l) => { for (const g of l || []) { const t = o ? c.rv[o - 1].tech : c.tech; if (LORE[g] && !t.includes(g)) { t.push(g); note(c, o ? `${rival(c, o).name} learned: ${LORE[g].name}` : `You learned to build: ${LORE[g].name}`, o ? 'info' : 'good'); } } };
  // better machines come from strongholds. Small outposts and early attacks have to do without
  const strong = q => q.fort >= 18 || !!q.st && q.st.bld.some(b => /adv$/.test(b[1])), kit = (c, b) => { const R = c.rv[b.by - 1]; return (b.kind === 'attack' ? strong(c.pl[b.p]) : c.turn > 2 + 3 * SKILL[c.skill].rest) ? R.tech : []; };
  // early fights over outposts are one level easier
  const STEP = ['relaxed', 'normal', 'hard', 'brutal'], level = (c, b) => { const k = SKILL[c.skill].lv[c.turn > 10 ? 1 : 0]; return c.turn < 7 && !strong(c.pl[b.p]) ? STEP[Math.max(0, STEP.indexOf(k) - 1)] : k; };
  // what an enemy planet could teach you
  const extra = (c, p) => { const q = c.pl[p], R = c.rv[q.own - 1]; return !R || q.fort < 18 || q.st && q.st.bld.length ? [] : R.tech.filter(g => !TITANS.includes(g) && g !== 'sup' && g !== 'sea2').slice(0, 3).map(g => LORE[g].l[0]); }, prize = (c, p) => { const q = c.pl[p]; return q.own < 1 ? [] : [...new Set([...(q.st ? q.st.bld.map(b => b[1]) : []), ...extra(c, p), ...hulks(q).map(h => h.x.hk)].map(Rules.loreOf))].filter(g => g && !c.tech.includes(g)); };
  // ---------- planet engines: a planet you hold travels round the sun until it stands next to another one. From then on both share an orbit, so they stay in reach of each other for good.
  // One planet a side at a time. Whoever takes the planet on the way stops it, and it stays in the orbit it has reached
  const towing = (c, o = 0) => c.pl.findIndex(p => p.mv && p.mv.by === o), beside = (c, p, to) => Math.abs(c.pl[p].orb - c.pl[to].orb) < .5 && gap(c, p, to) < BESIDE * 1.5, towT = (c, p, to) => Math.max(2, Math.min(5, Math.ceil(gap(c, p, to) / 24)));
  function towable(c, p, to, o = 0) { const q = c.pl[p], x = c.pl[to]; if (c.over || c.bat || c.raid && !o) return 'Not now'; if (!q || q.own !== o) return 'You can only move a planet you hold'; if (towing(c, o) >= 0) return 'One of your planets is moving already'; if (!x || p === to || x.own === -2) return 'Pick another planet'; if (x.mv) return `${x.name} is moving itself`; if (beside(c, p, to)) return `${q.name} is next to ${x.name} already`; if (c.moon && (c.moon.p === p || c.moon.to === p)) return 'Not while a thrown moon is on its way'; return ''; }
  function tow(c, p, to, o = 0, P = 0) {
    const e = towable(c, p, to, o); if (e) return e; if (!o) { const a = cm(c, P); if (a.metal < TOW) return 'Not enough metal'; a.metal -= TOW; } const q = c.pl[p], x = c.pl[to], one = 2 * Math.asin(Math.min(1, BESIDE / 2 / x.orb)), side = Math.sin(angle(q, c.turn) - angle(x, c.turn)) < 0 ? -1 : 1;
    // the first place beside it that nobody has or is heading for
    const taken = off => c.pl.some((y, i) => { if (i === p || i === to || y.own === -2) return false; const a = y.mv ? y.mv.to === to ? y.mv.off : null : Math.abs(y.orb - x.orb) < .5 ? angle(y, c.turn) - angle(x, c.turn) : null; return a !== null && Math.abs(Math.sin((a - off) / 2)) < one * .4; }), off = [1, -1, 2, -2, 3, -3].map(k => k * side * one).find(k => !taken(k)) ?? one * side;
    q.mv = { to, off, t: towT(c, p, to), by: o }; if (o && x.own === 0) c.rv[o - 1].mad = 0; if (!o && x.own > 0) c.rv[x.own - 1].mad = 0; note(c, o ? `${rival(c, o).name} is moving ${q.name} next to ${x.name}` : `${q.name} leaves its orbit and heads for ${x.name}`, o ? x.own === 0 ? 'bad' : 'info' : 'good'); return '';
  }
  const halt = (c, p) => { const q = c.pl[p]; if (c.over || c.bat || !q || !q.mv || q.mv.by !== 0 || q.own !== 0) return 'Not now'; delete q.mv; note(c, `${q.name} stays in the orbit it has reached`); return ''; };
  // one turn of travel, worked out for everybody before anybody moves. It also counts the turn
  function drive(c) {
    for (const p of c.pl) if (p.mv && (p.own !== p.mv.by || c.pl[p.mv.to].own === -2)) { if (p.own !== -2) note(c, `The engines of ${p.name} have stopped`, p.mv.by ? 'good' : 'bad'); delete p.mv; }
    const l = c.pl.map((p, i) => p.mv ? polar(c, i, c.turn + 1) : null); c.turn++;
    l.forEach((s, i) => { if (!s) return; const p = c.pl[i]; p.orb = s[0]; p.ang = s[1] - c.turn * pace(s[0]); if (--p.mv.t <= 0) { const x = c.pl[p.mv.to]; if (!x.mv) p.orb = x.orb, p.ang = x.ang + p.mv.off; note(c, `${p.name} has reached ${x.name}. They stay together from now on`, p.mv.by ? 'info' : 'good'); delete p.mv; } });
  }
  // ---------- thrown moons. It takes some turns to speed one up, and whoever takes the planet it belongs to stops it
  const gunner = c => mine(c).find(i => c.pl[i].moon) ?? -1;
  function hurl(c, to, P = 0) { const a = cm(c, P); if (c.over || c.bat || c.raid) return 'Not now'; if (c.moon) return 'A moon is already on its way'; const p = gunner(c), q = c.pl[to]; if (p < 0) return 'None of your planets has a moon'; if (!q || q.own < 1) return 'Pick a planet of a rival'; if (a.metal < MOON) return 'Not enough metal'; a.metal -= MOON; c.moon = { p, to, by: 0, t: 3 }; c.rv[q.own - 1].mad = 0; note(c, `${c.pl[p].moon} leaves its orbit, aimed at ${q.name}`, 'good'); return ''; }
  function moonfall(c) { const m = c.moon; if (!m) return; const p = c.pl[m.p], q = c.pl[m.to]; if (p.own !== m.by || !p.moon || q.own === -2) { c.moon = null; if (p.moon) note(c, `${p.moon} stays where it is`, 'good'); return; } if (--m.t > 0) return; const was = q.own, n = p.moon; p.moon = ''; q.own = -2; q.st = null; q.fort = 0; q.moon = ''; c.moon = null; c.last = c.turn; if (c.raid && c.raid.p === m.to) c.raid = null; note(c, `${n} hit ${q.name}. There is no planet any more`, was === 0 ? 'bad' : m.by === 0 ? 'good' : 'info'); if (was > 0) c.rv[was - 1].mad = m.by; }
  // ---------- what a rival is up to. Everyone can see it: arm (grow, then strike hard), war (on one side), settle, fix (a wrecked titan), moon
  function scheme(c, R, o, home, r) {
    const K = SKILL[c.skill], l = [], foes = [0, ...c.rv.map((_, i) => i + 1)].filter(x => x !== o && mine(c, x).length), fix = home.find(i => hulks(c.pl[i]).length), src = home.find(i => c.pl[i].moon); const add = (w, p) => l.push([w * (.6 + r()), p]);
    if (fix !== undefined) add(5, { k: 'fix', p: fix, t: 2 }); if (c.pl.some(q => q.own === -1)) add(2.5, { k: 'settle', t: 2 }); add(1.6, { k: 'arm', t: 3 });
    // a grudge comes first, then whoever is closest
    const on = foes.includes(R.mad) ? R.mad : foes.sort((a, b) => Math.min(...mine(c, a).flatMap(x => home.map(h => gap(c, h, x)))) - Math.min(...mine(c, b).flatMap(x => home.map(h => gap(c, h, x)))))[0]; if (on !== undefined) add(2.6, { k: 'war', o: on, t: 4 });
    // a planet of its own goes next to one it wants, when nothing it has stays near
    if (on !== undefined && c.turn > K.peace + 3 && home.length > 1 && R.pow > 3000 && towing(c, o) < 0) { const l2 = mine(c, on).filter(x => !c.pl[x].mv && !home.some(h => beside(c, h, x))); if (l2.length) { const x = l2[Math.floor(r() * l2.length)], h = home.filter(h => !(c.moon && (c.moon.p === h || c.moon.to === h))).sort((a, b) => gap(c, a, x) - gap(c, b, x))[0]; if (h !== undefined) add(1.5, { k: 'tow', p: h, to: x, t: 9 }); } }
    // never at somebody's last planet
    const big = foes.filter(x => mine(c, x).length > 1); if (!c.moon && src !== undefined && c.turn >= K.moon && home.length > 1 && big.length) { const x = big.includes(R.mad) ? R.mad : big[Math.floor(r() * big.length)], t = mine(c, x).sort((a, b) => hold(c, b) - hold(c, a))[0]; add(3, { k: 'moon', p: src, to: t, t: 4 }); }
    const p = l.sort((a, b) => b[0] - a[0])[0][1]; if (p.k === 'tow') { if (tow(c, p.p, p.to, o)) return { k: 'arm', t: 2 }; R.pow -= 1200; } if (p.k === 'moon') { c.moon = { p: p.p, to: p.to, by: o, t: 4 }; note(c, `${RIVALS[R.k].name} is throwing ${c.pl[p.p].moon} at ${c.pl[p.to].name}. Take ${c.pl[p.p].name} to stop it`, 'bad'); } return p;
  }
  const plan = (c, k) => { const R = c.rv[k], p = R.plan; if (!mine(c, k + 1).length) return 'Defeated'; if (!p) return 'Making plans'; return { tow: p.to !== undefined && c.pl[p.p] ? `Moving ${c.pl[p.p].name} next to ${c.pl[p.to].name}` : '', arm: 'Building up for a big strike', settle: 'Looking for free planets', fix: p.p !== undefined && c.pl[p.p] ? `Rebuilding a titan on ${c.pl[p.p].name}` : '', moon: p.to !== undefined ? `Throwing a moon at ${c.pl[p.to].name}` : '', war: p.o === 0 ? 'At war with you' : `At war with the ${p.o ? rival(c, p.o).name : ''}` }[p.k]; };
  function scheming(c, R, o, home, r) {
    const K = SKILL[c.skill]; if (c.turn % K.learn === 0) { const g = ALL.filter(g => !R.tech.includes(g)); if (g.length) R.tech.push(g[Math.floor(r() * g.length)]); }
    const p = R.plan; if (p) { p.t--; if (p.k === 'moon' && !(c.moon && c.moon.by === o)) R.plan = null; else if (p.k === 'tow' && towing(c, o) < 0) R.plan = null; else if (p.k === 'war' && !mine(c, p.o).length) R.plan = null; else if (p.k === 'fix' && (c.pl[p.p].own !== o || !hulks(c.pl[p.p]).length)) R.plan = null; else if (p.t <= 0) { if (p.k === 'fix') { const q = c.pl[p.p], h = hulks(q)[0]; clearHulk(q, h); q.st.gar.push([0, titan(h.x.hk), .7]); if (!R.tech.includes(h.x.hk)) R.tech.push(h.x.hk); note(c, `${RIVALS[R.k].name} rebuilt a ${LORE[h.x.hk].name} on ${q.name}`, 'bad'); } R.plan = p.k === 'arm' ? { ...scheme(c, { ...R, plan: null }, o, home, r), strike: 1 } : null; if (R.plan && R.plan.k === 'arm') R.plan.t = 1; } }
    if (!R.plan) R.plan = scheme(c, R, o, home, r);
  }

  // ---------- a turn: planets move, everyone earns, damage is repaired, and the rivals make their moves
  function next(c) {
    drive(c); { const m = share(c); c.metal += m; if (c.p2) c.p2.metal += m; } for (const p of c.pl) if (p.st) { for (const b of p.st.bld) b[5] = Math.min(1, +(b[5] + .25).toFixed(2)); for (const u of p.st.gar) u[2] = Math.min(1, +(u[2] + .34).toFixed(2)); } moonfall(c); muster(c); check(c); if (c.over) return;
    const K = SKILL[c.skill]; c.rv.forEach((R, k) => { const o = k + 1, home = mine(c, o); if (!home.length) return; R.pow += (700 + 350 * home.length) * K.grow * (c.p2 ? DUO.grow : 1) * (1 + c.turn * .05) * (R.plan && R.plan.k === 'arm' ? 1.5 : 1); R.pow = Math.min(R.pow, (5000 + 800 * c.turn) * K.grow * (c.p2 ? DUO.grow : 1)); for (const i of home) if (c.turn % 2 === 0) c.pl[i].fort = Math.min(c.pl[i].st && c.pl[i].st.bld.length ? 12 : Rules.FORT.length, c.pl[i].fort + 1);
      const r = dice(c.seed, c.turn, o, 3); scheming(c, R, o, home, r); const P = R.plan, big = P.strike ? .85 : .65, at = c.moon && c.moon.by !== o && c.pl[c.moon.to].own === o ? c.moon.p : -1; if (P.k === 'arm' && at < 0 || at < 0 && r() < .22) return; const want = (i, x) => (i === at ? 6 : 0) + (P.k === 'war' && P.o === x ? 2.5 : 0), l = []; c.pl.forEach((q, i) => { if (q.own === o || q.own === -2 || !home.some(h => near(c, h, i))) return; if (q.own === -1) l.push([(P.k === 'settle' ? 6 : 3) + r(), i]); else if (q.own > 0) { if (R.pow * big > hold(c, i) * (P.k === 'war' && P.o === q.own ? .8 : 1.1)) l.push([2 + r() + want(i, q.own), i]); } else if (c.turn > K.peace && c.turn > c.calm && !c.raid && R.pow * big > Math.max(1800, guard(q) * .55)) l.push([1.4 + r() * 2 + want(i, 0), i]); });
      l.sort((a, b) => b[0] - a[0]); if (!l.length) return; const p = l[0][1], q = c.pl[p], N = RIVALS[R.k].name;
      if (q.own === -1) { q.own = o; q.fort = Math.max(q.fort, 8); note(c, `${N} settled on ${q.name}`, 'info'); return; }
      const force = Math.round(R.pow * big); R.pow -= force; delete P.strike;
      if (q.own === 0) { c.calm = c.turn + K.rest; c.raid = { p, by: o, force, army: troop(force, c.turn, r, R.tech) }; note(c, `${N} is attacking ${q.name}`, 'bad'); return; }
      const O = c.rv[q.own - 1], T = RIVALS[O.k].name, d = hold(c, p); if (r() < odds(d, force)) { O.pow *= .8; O.mad = o; note(c, `${T} threw ${N} back from ${q.name}`, 'info'); } else { O.pow *= .85; O.mad = o; q.own = o; ruin(q, .6, r); const g = O.tech.find(g => !R.tech.includes(g)); if (g) R.tech.push(g); note(c, `${N} took ${q.name} from ${T}`, 'info'); } });
    muster(c); check(c);
  }
  const ruin = (q, k, r) => { if (q.st) { q.st.bld = q.st.bld.filter(() => r() > k); q.st.gar = q.st.gar.filter(() => r() > k); q.st.fleet = []; } q.fort = Math.round(q.fort * (1 - k)); };
  // your Commander falls back to the strongest planet you have left
  const rally = c => { const l = mine(c).sort((a, b) => guard(c.pl[b]) - guard(c.pl[a])); for (const m of c.p2 ? [c, c.p2] : [c]) if (c.pl[m.at].own !== 0 && l.length) m.at = l[0]; };
  function check(c) { rally(c); if (!mine(c).length) { c.over = -1; note(c, 'Your last planet has fallen', 'bad'); } else if (c.rv.every((_, k) => !mine(c, k + 1).length)) { c.over = 1; note(c, 'The system is yours', 'good'); } if (c.over) { c.raid = null; c.bat = null; } }
  // ---------- somebody attacks you: fight yourself, leave it to the garrison, or pull out
  const chance = c => c.raid ? odds(guard(c.pl[c.raid.p]), c.raid.force) : 0;
  function answer(c, how) {
    const R = c.raid; if (!R || c.over) return 'Not now'; const q = c.pl[R.p], N = rival(c, R.by).name, r = dice(c.seed, c.turn, R.p, 7);
    if (how === 'fight') { const who = (c.p2 ? [0, 1] : [0]).filter(P => cm(c, P).at !== R.p && near(c, cm(c, P).at, R.p)); c.bat = { p: R.p, kind: 'defend', by: R.by, from: c.at, army: who.flatMap(P => lift(c, P)), ...(c.p2 ? { who } : {}), foe: R.army }; c.raid = null; return ''; }
    c.raid = null;
    if (how === 'leave') { // everyone who can reach your Commander gets away. Nothing is left standing
      const st = q.st; if (st) for (const P of c.p2 ? [0, 1] : [0]) { const m = cm(c, P); if (m.at === R.p || !near(c, m.at, R.p)) continue; const to = c.pl[m.at]; to.st ||= blank(); to.st.gar.push(...st.gar.filter(u => !sea(u[1]) && his(c, u) === P).map(u => trip(u))); } if (st) { st.bld = []; st.gar = []; st.fleet = []; } q.fort = 4; q.own = R.by; note(c, `You gave up ${q.name}`, 'bad'); muster(c, q.name); check(c); return ''; }
    const k = odds(guard(q), R.force); if (r() < k) { ruin(q, .12 + .35 * (1 - k), r); note(c, `The garrison of ${q.name} beat ${N}`, 'good'); } else { q.own = R.by; ruin(q, .7, r); if (q.st) q.st.gar = []; q.fort = Math.max(4, q.fort); note(c, `${q.name} fell to ${N}`, 'bad'); } muster(c, q.name); check(c); return '';
  }

  // ---------- the battle as a match, and what comes back from it
  function match(c, me = {}, friend = null) {
    const b = c.bat, q = c.pl[b.p], st = q.st || {}, R = rival(c, b.by), K = SKILL[c.skill], holder = b.kind === 'attack' ? 1 : 0, bare = l => l.map(u => [u[1], u[2], u[4] || 0, u[5] || '']), duo = !!c.p2, half = (l, n) => l.filter((_, i) => i % 2 === n), ours = duo ? [0, 1].map(P => bare(b.army.filter(u => his(c, u) === P))) : [bare(b.army)], foe = duo ? [0, 1].map(n => bare(half(b.foe, n))) : [bare(b.foe)], low = level(c, b);
    return { seed: (c.seed % 1e6) * 100 + b.p * 7 + 3, system: 'haven', mode: 'war', start: 'same', fog: true, succ: false, flee: false, cities: false, stores: 'standard', pace: 'normal', diplomacy: false, rough: 'some', danger: c.danger || 'off',
      teams: [{ human: true, name: me.name, look: me.look, brief: me.brief, col: me.col, side: 0, know: c.tech }, { name: R.name, level: low, style: R.style, side: 1, col: R.paint, know: kit(c, b) }, ...(duo ? [{ human: !!friend, name: (friend || c.p2).name || 'Friend', look: (friend || {}).look, brief: (friend || {}).brief, col: (friend || {}).col, side: 0, level: 'normal', style: 'balanced', know: c.tech }, { name: `${R.name.split(" ")[0]} reserve`, level: low, style: R.style, side: 1, know: kit(c, b) }] : [])],
      siege: { world: { name: q.name, kind: q.born || q.kind, land: q.land, hue: q.hue, moon: q.moon || undefined }, holder, ...(duo ? { duo: 1, base2: st.base2 } : {}), base: st.base, saved: st.saved, bld: st.bld, gar: [...(st.gar || []), ...(holder ? b.foe : [])], fleet: st.fleet, fort: q.fort, plus: holder ? extra(c, b.p) : [], army: duo ? [ours[0], holder ? [] : foe[0], ours[1], holder ? [] : foe[1]] : holder ? [ours[0], []] : [ours[0], foe[0]], names: [...(c.aces || []), ...(c.fallen || [])].map(a => a.n) } };
  }
  // side: 0 you won, 1 the rival did, -1 nobody was left
  function result(c, side, min, o) {
    const b = c.bat; if (!b || c.over) return; const q = c.pl[b.p], N = rival(c, b.by).name; c.bat = null; { const k = o.saved && o.saved[0]; if (k && k.kind) { q.born ||= k.born; q.kind = k.kind; } } c.last = c.turn; c.min += min; if (o.lore) { teach(c, 0, [...new Set([...(o.lore[0] || []), ...(o.lore[2] || [])])]); teach(c, b.by, [...new Set([...(o.lore[1] || []), ...(o.lore[3] || [])])]); } const who = c.p2 ? b.who || [] : [0]; q.st = { saved: o.saved, bld: side < 0 ? [] : o.bld, gar: side < 0 ? [] : o.gar, fleet: side < 0 ? [] : o.fleet, base: side < 0 ? null : o.base, ...(side === 0 && o.base2 !== undefined ? { base2: o.base2 } : {}) }; q.fort = 0; if (q.moon && o.saved && o.saved.length > 1 && !o.saved[1]) q.moon = ''; side === 0 ? c.won++ : c.lost++;
    if (o.gone) { q.own = -2; q.st = null; pay(c, 2500); if (side === 0 && c.at === b.p) c.at = b.from; note(c, `${q.name} is gone. Its wreck brought you 2,500 metal`, side === 0 ? 'good' : 'bad'); }
    else if (side === 0) { q.own = 0; for (const P of who) cm(c, P).at = b.p; const cut = q.st.gar.sort((a, b) => !!b[5] - !!a[5] || price(b[1]) - price(a[1])).splice(c.p2 ? DUO.stay : STAY), m = Math.round(sum(cut, u => price(u[1])) * .25); pay(c, m); if (m) note(c, `${cut.length} machines were more than ${q.name} can keep. They brought you ${m.toLocaleString('en')} metal`, 'info'); note(c, b.kind === 'attack' ? `You took ${q.name} from ${N}` : `You held ${q.name} against ${N}`, 'good'); }
    else { q.own = side < 0 ? -1 : b.by; if (b.kind === 'attack' && !c.p2) c.at = b.from; note(c, side < 0 ? `Nobody is left on ${q.name}` : b.kind === 'attack' ? `Your attack on ${q.name} failed` : `You lost ${q.name} to ${N}`, 'bad'); if (side > 0 && c.rv[b.by - 1]) { const l = q.st.gar.sort((a, b) => price(b[1]) - price(a[1])), stay = l.filter((_, i) => i % 3 === 0 && i < STAY); c.rv[b.by - 1].pow += Math.min(4000, (sum(l, u => price(u[1])) - sum(stay, u => price(u[1]))) * .25); q.st.gar = stay; const n = {}; q.st.bld = q.st.bld.filter(x => (n[x[1]] = (n[x[1]] || 0) + 1) <= ({ mine: 14, power: 10 }[x[1]] || 4)); } } // most of a victorious rival's army moves on, and it takes down what it does not need
    muster(c, q.name, b.p); for (const a of c.aces) if (a.p === b.p && side === 0) a.b++; if (q.own > 0 && q.st) q.fort = 2; check(c); if (!c.over) next(c);
  }
  // a campaign from before technology had to be taken goes on with all of it
  const upgrade = c => { c.aces ||= []; c.fallen ||= []; if (c.v === 1) { c.v = 2; c.tech = [...ALL]; c.moon = null; c.last ??= c.turn; c.calm ??= 0; for (const R of c.rv) { R.tech = [...ALL]; R.plan = null; R.mad = -1; } } return c; };
  const store = (c, duo = c && c.p2) => { const K = duo ? KEY2 : KEY; try { c ? localStorage.setItem(K, JSON.stringify(c)) : localStorage.removeItem(K); return true; } catch { return false; } }, fetch = duo => { try { const c = JSON.parse(localStorage.getItem(duo ? KEY2 : KEY)); return c && (c.v === 1 || c.v === 2) && Array.isArray(c.pl) ? upgrade(c) : null; } catch { return null; } };
  return { cm, his, share, choose, DUO, reach, CARRY, STAY, PRICE, SIZES, SKILL, RIVALS, PACKS, begin, place, near, when, mine, rival, mines, income, guard, hold, threat, army, orders, act, buy, costOf, fortify, chance, answer, match, result, store, fetch, next, upgrade, LORE, ALL, MOON, FIX, TOW, tow, towable, towing, towT, halt, beside, hulks, salvage, prize, hurl, gunner, plan };
})();
if (typeof module !== 'undefined') module.exports = Saga;
