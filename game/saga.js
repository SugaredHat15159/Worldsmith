/* The campaign: one solar system that remembers everything. Every planet keeps its bases, wrecks, craters and garrison from one battle to the next.
   The planets go on moving round their sun, and only what is close enough can be reached, so the front changes every turn.
   This file is the war between the battles. A battle itself is a normal match: match() describes it, result() takes in what Sim.keep() saved. */
const Saga = (() => {
  const KEY = 'ws-saga', Rules = typeof Sim !== 'undefined' ? Sim : require('./sim.js');
  const REACH = 62, CARRY = 50, STAY = 80, PRICE = 1500;
  const SIZES = { small: { name: 'Small', tip: '5 planets, one rival who holds three', n: 5, r: 1 }, medium: { name: 'Medium', tip: '7 planets, two rivals', n: 7, r: 2 }, large: { name: 'Large', tip: '9 planets, three rivals', n: 9, r: 3 } };
  // lv: how good the computer fights, now and after ten turns. grow: how fast rivals arm. peace: turns before anyone comes for you. rest: turns after an attack without another one
  const SKILL = { easy: { name: 'Easy', tip: 'Rivals arm slowly and leave you time', lv: ['relaxed', 'normal'], grow: .6, peace: 5, rest: 3 }, normal: { name: 'Normal', tip: 'Rivals grow as fast as you do', lv: ['normal', 'normal'], grow: 1, peace: 3, rest: 2 }, hard: { name: 'Hard', tip: 'Strong rivals who come early', lv: ['hard', 'brutal'], grow: 1.5, peace: 2, rest: 1 } };
  const RIVALS = [{ name: 'Harrow Combine', paint: 1, col: '#e8806c', style: 'armour' }, { name: 'Vael Directorate', paint: 3, col: '#e3b25c', style: 'fortress' }, { name: 'Sunder Clans', paint: 2, col: '#b795e0', style: 'swarm' }];
  const PACKS = { tanks: { name: '10 Maulers', l: { tank: 10 } }, bots: { name: '20 Scrappers', l: { bot: 20 } }, guns: { name: '8 Lobbers, 2 Longshots', l: { gren: 8, arty: 2 } }, flak: { name: '5 Thornbacks, 5 Skyhooks', l: { flak: 5, aabot: 5 } }, heavy: { name: '5 Bulldogs', l: { heavy: 5 } }, wings: { name: '6 Falcons, 6 Stormcrows', l: { fight: 6, bomber: 6 } }, build: { name: '6 Fabricators', l: { mender: 6 } } };
  const dice = (...s) => { let a = 0x51ab37c9; for (const x of s) a = Math.imul(a ^ (x | 0), 2654435761) + 0x9e3779b9 >>> 0; const r = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; for (let i = 0; i < 4; i++) r(); return r; };
  const price = k => (Rules.BAL.U[k] || { metal: /^t\d$/.test(k) ? 30000 : 0 }).metal || 0, sum = (l, f) => l.reduce((n, x) => n + f(x), 0), costOf = k => sum(Object.entries(PACKS[k].l), ([u, n]) => price(u) * n);

  function begin({ seed, size = 'medium', skill = 'normal' }) {
    const { n, r: nr } = SIZES[size], r = dice(seed, 1), names = []; for (let s = seed; names.length < n * 2; s++) for (const w of Rules.makeSystem(s >>> 0).worlds) if (!names.includes(w.name)) names.push(w.name);
    const bag = [], kinds = Rules.STAND.kind, lands = ['continents', 'ridges', 'highlands', 'craters', 'continents']; while (bag.length < n) { const l = [...kinds]; while (l.length) bag.push(l.splice(Math.floor(r() * l.length), 1)[0]); }
    const pl = Array.from({ length: n }, (_, i) => ({ name: names[i], kind: bag[i], land: lands[Math.floor(r() * lands.length)], hue: +((r() - .5) * .07).toFixed(3), moon: r() < .45 ? names[n + i] : '', orb: +(24 + 64 * i / (n - 1)).toFixed(1), ang: +(r() * 6.283).toFixed(3), own: -1, fort: 0, st: null }));
    // you start in the middle, the rivals as far from you and from each other as the orbits allow
    const homes = [Math.floor(n / 2)], left = pl.map((_, i) => i).filter(i => i !== homes[0]); const c = { v: 1, seed: seed >>> 0, size, skill, turn: 1, last: 1, calm: 0, at: homes[0], metal: 2500, pl, rv: [], raid: null, bat: null, stay: [], log: [], won: 0, lost: 0, min: 0, over: 0 };
    for (let k = 0; k < nr; k++) { left.sort((a, b) => Math.min(...homes.map(h => Math.abs(b - h))) - Math.min(...homes.map(h => Math.abs(a - h))) || a - b); homes.push(left.shift()); c.rv.push({ k, pow: 2600 * SKILL[skill].grow }); }
    pl[homes[0]].own = 0; pl[homes[0]].fort = 12; pl[homes[0]].st = { bld: [], gar: gang({ bot: 8, tank: 6, mender: 3, flak: 2 }), fleet: [], saved: null, base: null };
    c.rv.forEach((_, k) => { const p = pl[homes[k + 1]]; p.own = k + 1; p.fort = 20; });
    // everyone already holds a second planet next to home. In a small system the rival has three, in a larger one a planet is still free
    for (let k = 0; left.length > (n > 5 ? 1 : 0); k++) { const o = (k + 1) % (nr + 1), h = homes[o]; left.sort((a, b) => Math.abs(a - h) - Math.abs(b - h) || a - b); const p = pl[left.shift()]; p.own = o; p.fort = 14; }
    note(c, `The war begins. ${pl[homes[0]].name} is your home`); return c;
  }
  const gang = o => Object.entries(o).flatMap(([k, n]) => Array.from({ length: n }, () => [0, k, 1])), note = (c, t, tone = 'info') => { c.log.unshift([c.turn, t, tone]); c.log.length = Math.min(c.log.length, 24); };

  // ---------- where the planets are. Inner planets go round faster
  const angle = (p, turn) => p.ang + turn * .62 * Math.pow(24 / p.orb, 1.5), place = (c, i, turn = c.turn) => { const p = c.pl[i], a = angle(p, turn); return [Math.cos(a) * p.orb, Math.sin(a) * p.orb]; };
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
  function troop(budget, turn, r) { const pool = [['bot', 1], ['tank', 1], ['flak', 1], ['gren', 1], ['tesla', 2], ['aabot', 2], ['heavy', 4], ['arty', 4], ['brute', 5], ['bomber', 5], ['flak2', 7], ['ram', 8], ['tacbot', 9]].filter(x => x[1] <= turn).map(x => x[0]), pick = []; for (let i = 0; i < 5 && pool.length; i++) pick.push(pool.splice(Math.floor(r() * pool.length), 1)[0]); const l = []; for (let i = 0; i < 80 && budget > 0; i++) { const k = pick[i % pick.length]; l.push([0, k, 1]); budget -= price(k); } return l; }

  // ---------- your army is what stands with your Commander. Ships of the sea stay, and so does every kind you leave behind
  const sea = k => !!(Rules.U[k] && Rules.U[k].sea), army = c => { const p = c.pl[c.at]; return p.st ? p.st.gar.filter(u => !sea(u[1]) && !c.stay.includes(u[1])).sort((a, b) => price(b[1]) - price(a[1])).slice(0, CARRY) : []; };
  const blank = () => ({ bld: [], gar: [], fleet: [], saved: null, base: null }), lift = c => { const l = army(c), st = c.pl[c.at].st, s = new Set(l); if (st) st.gar = st.gar.filter(u => !s.has(u)); return l; };
  // what you can do with a planet now: attack, land, move, or why not
  function orders(c, p) { const q = c.pl[p]; if (c.over || c.raid || c.bat) return ''; if (q.own === -2 || p === c.at) return ''; if (!near(c, c.at, p)) return ''; return q.own > 0 ? 'attack' : q.own === 0 ? 'move' : 'land'; }
  function act(c, what, p) {
    if (c.over || c.raid || c.bat) return 'Not now'; if (what === 'wait') { next(c); return ''; } if (orders(c, p) !== what) return 'Out of reach';
    if (what === 'attack') { c.bat = { p, kind: 'attack', by: c.pl[p].own, from: c.at, army: lift(c), foe: garrison(c, p) }; return ''; }
    const q = c.pl[p], l = lift(c); q.st ||= blank(); q.st.gar.push(...l.map(u => [0, u[1], u[2]])); if (what === 'land') { q.own = 0; q.fort = 0; note(c, `You took ${q.name} without a fight`, 'good'); } c.at = p; next(c); return '';
  }
  function garrison(c, p) { const o = c.pl[p].own, R = c.rv[o - 1], b = R.pow / Math.max(1, mine(c, o).length) * .8; R.pow -= b * .7; return troop(b, c.turn, dice(c.seed, c.turn, p, 5)); }
  const buy = (c, k) => { const m = PACKS[k] ? costOf(k) : 1e9; if (c.over || c.raid || c.bat) return 'Not now'; if (c.metal < m) return 'Not enough metal'; c.metal -= m; const p = c.pl[c.at]; p.st ||= blank(); p.st.gar.push(...gang(PACKS[k].l)); return ''; };
  const fortify = (c, p) => { const q = c.pl[p]; if (c.over || c.bat || q.own !== 0) return 'Not now'; if (c.raid) return 'Too late, they are already landing'; if (c.metal < PRICE) return 'Not enough metal'; if (q.fort >= 30) return 'There is no room for more'; c.metal -= PRICE; q.fort += q.st && q.st.bld.length ? 3 : 6; return ''; };

  // ---------- a turn: planets move, everyone earns, damage is repaired, and the rivals make their moves
  function next(c) {
    c.turn++; c.metal += income(c); for (const p of c.pl) if (p.st) { for (const b of p.st.bld) b[5] = Math.min(1, +(b[5] + .25).toFixed(2)); for (const u of p.st.gar) u[2] = Math.min(1, +(u[2] + .34).toFixed(2)); }
    const K = SKILL[c.skill]; c.rv.forEach((R, k) => { const o = k + 1, home = mine(c, o); if (!home.length) return; R.pow += (700 + 350 * home.length) * K.grow * (1 + c.turn * .05); for (const i of home) if (c.turn % 2 === 0 || !c.pl[i].st) c.pl[i].fort = Math.min(c.pl[i].st && c.pl[i].st.bld.length ? 12 : Rules.FORT.length, c.pl[i].fort + 1);
      const r = dice(c.seed, c.turn, o, 3); if (r() < .22) return; const l = []; c.pl.forEach((q, i) => { if (q.own === o || q.own === -2 || !home.some(h => near(c, h, i))) return; if (q.own === -1) l.push([3 + r(), i]); else if (q.own > 0) { if (R.pow * .65 > hold(c, i) * 1.1) l.push([2 + r(), i]); } else if (c.turn > K.peace && c.turn > c.calm && !c.raid && R.pow * .65 > Math.max(1800, guard(q) * .55)) l.push([1.4 + r() * 2, i]); });
      l.sort((a, b) => b[0] - a[0]); if (!l.length) return; const p = l[0][1], q = c.pl[p], N = RIVALS[R.k].name;
      if (q.own === -1) { q.own = o; q.fort = Math.max(q.fort, 8); note(c, `${N} settled on ${q.name}`, 'info'); return; }
      const force = Math.round(R.pow * .65); R.pow -= force;
      if (q.own === 0) { c.calm = c.turn + K.rest; c.raid = { p, by: o, force, army: troop(force, c.turn, r) }; note(c, `${N} is attacking ${q.name}`, 'bad'); return; }
      const O = c.rv[q.own - 1], T = RIVALS[O.k].name, d = hold(c, p); if (r() < odds(d, force)) { O.pow *= .8; note(c, `${T} threw ${N} back from ${q.name}`, 'info'); } else { O.pow *= .85; q.own = o; ruin(q, .6, r); note(c, `${N} took ${q.name} from ${T}`, 'info'); } });
    check(c);
  }
  const ruin = (q, k, r) => { if (q.st) { q.st.bld = q.st.bld.filter(() => r() > k); q.st.gar = q.st.gar.filter(() => r() > k); q.st.fleet = []; } q.fort = Math.round(q.fort * (1 - k)); };
  // your Commander falls back to the strongest planet you have left
  const rally = c => { const l = mine(c); if (c.pl[c.at].own !== 0 && l.length) c.at = l.sort((a, b) => guard(c.pl[b]) - guard(c.pl[a]))[0]; };
  function check(c) { rally(c); if (!mine(c).length) { c.over = -1; note(c, 'Your last planet has fallen', 'bad'); } else if (c.rv.every((_, k) => !mine(c, k + 1).length)) { c.over = 1; note(c, 'The system is yours', 'good'); } if (c.over) { c.raid = null; c.bat = null; } }
  // ---------- somebody attacks you: fight yourself, leave it to the garrison, or pull out
  const chance = c => c.raid ? odds(guard(c.pl[c.raid.p]), c.raid.force) : 0;
  function answer(c, how) {
    const R = c.raid; if (!R || c.over) return 'Not now'; const q = c.pl[R.p], N = rival(c, R.by).name, r = dice(c.seed, c.turn, R.p, 7);
    if (how === 'fight') { const help = c.at !== R.p && near(c, c.at, R.p); c.bat = { p: R.p, kind: 'defend', by: R.by, from: c.at, army: help ? lift(c) : [], foe: R.army }; c.raid = null; return ''; }
    c.raid = null;
    if (how === 'leave') { // everyone who can reach your Commander gets away. Nothing is left standing
      const st = q.st; if (st && c.at !== R.p && near(c, c.at, R.p)) { const to = c.pl[c.at]; to.st ||= blank(); to.st.gar.push(...st.gar.filter(u => !sea(u[1])).map(u => [0, u[1], u[2]])); } if (st) { st.bld = []; st.gar = []; st.fleet = []; } q.fort = 4; q.own = R.by; note(c, `You gave up ${q.name}`, 'bad'); check(c); return ''; }
    const k = odds(guard(q), R.force); if (r() < k) { ruin(q, .12 + .35 * (1 - k), r); note(c, `The garrison of ${q.name} beat ${N}`, 'good'); } else { q.own = R.by; ruin(q, .7, r); if (q.st) q.st.gar = []; q.fort = Math.max(4, q.fort); note(c, `${q.name} fell to ${N}`, 'bad'); } check(c); return '';
  }

  // ---------- the battle as a match, and what comes back from it
  function match(c, me = {}) {
    const b = c.bat, q = c.pl[b.p], st = q.st || {}, R = rival(c, b.by), K = SKILL[c.skill], holder = b.kind === 'attack' ? 1 : 0, bare = l => l.map(u => [u[1], u[2]]);
    return { seed: (c.seed % 1e6) * 100 + b.p * 7 + 3, system: 'haven', mode: 'war', start: 'same', fog: true, succ: false, flee: false, cities: false, stores: 'standard', pace: 'normal', diplomacy: false, rough: 'some',
      teams: [{ human: true, name: me.name, look: me.look, brief: me.brief, col: me.col, side: 0 }, { name: R.name, level: K.lv[c.turn > 10 ? 1 : 0], style: R.style, side: 1, col: R.paint }],
      siege: { world: { name: q.name, kind: q.kind, land: q.land, hue: q.hue, moon: q.moon || undefined }, holder, base: st.base, saved: st.saved, bld: st.bld, gar: [...(st.gar || []), ...(holder ? b.foe : [])], fleet: st.fleet, fort: q.fort, army: holder ? [bare(b.army), []] : [bare(b.army), bare(b.foe)] } };
  }
  // side: 0 you won, 1 the rival did, -1 nobody was left
  function result(c, side, min, o) {
    const b = c.bat; if (!b || c.over) return; const q = c.pl[b.p], N = rival(c, b.by).name; c.bat = null; c.last = c.turn; c.min += min; q.st = { saved: o.saved, bld: side < 0 ? [] : o.bld, gar: side < 0 ? [] : o.gar, fleet: side < 0 ? [] : o.fleet, base: side < 0 ? null : o.base }; q.fort = 0; if (q.moon && o.saved && o.saved.length > 1 && !o.saved[1]) q.moon = ''; side === 0 ? c.won++ : c.lost++;
    if (o.gone) { q.own = -2; q.st = null; c.metal += 2500; if (side === 0 && c.at === b.p) c.at = b.from; note(c, `${q.name} is gone. Its wreck brought you 2,500 metal`, side === 0 ? 'good' : 'bad'); }
    else if (side === 0) { q.own = 0; c.at = b.p; const cut = q.st.gar.sort((a, b) => price(b[1]) - price(a[1])).splice(STAY), m = Math.round(sum(cut, u => price(u[1])) * .25); c.metal += m; if (m) note(c, `${cut.length} machines were more than ${q.name} can keep. They brought you ${m.toLocaleString('en')} metal`, 'info'); note(c, b.kind === 'attack' ? `You took ${q.name} from ${N}` : `You held ${q.name} against ${N}`, 'good'); }
    else { q.own = side < 0 ? -1 : b.by; if (b.kind === 'attack') c.at = b.from; note(c, side < 0 ? `Nobody is left on ${q.name}` : b.kind === 'attack' ? `Your attack on ${q.name} failed` : `You lost ${q.name} to ${N}`, 'bad'); if (side > 0 && c.rv[b.by - 1]) { const l = q.st.gar.sort((a, b) => price(b[1]) - price(a[1])), stay = l.filter((_, i) => i % 3 === 0 && i < STAY); c.rv[b.by - 1].pow += Math.min(4000, (sum(l, u => price(u[1])) - sum(stay, u => price(u[1]))) * .25); q.st.gar = stay; const n = {}; q.st.bld = q.st.bld.filter(x => (n[x[1]] = (n[x[1]] || 0) + 1) <= ({ mine: 14, power: 10 }[x[1]] || 4)); } } // most of a victorious rival's army moves on, and it takes down what it does not need
    if (q.own > 0 && q.st) q.fort = 2; check(c); if (!c.over) next(c);
  }
  const store = c => { try { c ? localStorage.setItem(KEY, JSON.stringify(c)) : localStorage.removeItem(KEY); return true; } catch { return false; } }, fetch = () => { try { const c = JSON.parse(localStorage.getItem(KEY)); return c && c.v === 1 && Array.isArray(c.pl) ? c : null; } catch { return null; } };
  return { reach, CARRY, STAY, PRICE, SIZES, SKILL, RIVALS, PACKS, begin, place, near, when, mine, rival, mines, income, guard, hold, threat, army, orders, act, buy, costOf, fortify, chance, answer, match, result, store, fetch, next };
})();
if (typeof module !== 'undefined') module.exports = Saga;
