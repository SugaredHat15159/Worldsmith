// Writes docs/NUMBERS.md from the rules, so the design spec can copy tables that are always right
const fs = require('node:fs'), path = require('node:path'), Sim = require('../game/sim.js');
function text() {
  Sim.create({ seed: 1, mode: 'war', events: false, system: 'random', start: 'same', teams: [{ human: true }, {}] });
  const n = x => String(Math.round(x * 100) / 100), row = l => `| ${l.join(' | ')} |`, table = (h, l) => [row(h), row(h.map(() => '---')), ...l.map(row)].join('\n'), dps = u => u.dmg ? n(u.dmg / u.cd) : '';
  const B = Sim.B, U = Sim.U, war = Object.keys(B).filter(k => Sim.WARB.has(k) && !Sim.isTB(k)), units = [...new Set(Sim.UK)].filter(k => U[k].cost && U[k].cost.metal && U[k].f);
  return `# Numbers

Written by \`npm run numbers\`. Do not edit by hand.

## Building speed

Metal supply × energy supply × energy supply. A Power plant makes ${Sim.PLANT} energy a second on a normal planet.

${table(['Energy supply', 'Speed'], [1, .9, .75, .5, .38, .25].map(e => [Math.round(e * 100) + '%', Math.round(Sim.speed(e) * 100) + '%']))}

## Builders

${table(['Builder', 'Metal a second', 'Energy a second'], Object.keys(Sim.POW).map(k => [U[k].name, n(Sim.buildRate(k)), n(Sim.buildDrain(k))]))}

## Titans

${table(['Titan', 'Metal', 'Health', 'Damage a second', 'Range', 'Speed', 'Scale', 'Radius'], Object.keys(Sim.TB).filter(k => Sim.TB[k] >= 0).map(k => { const u = U['x0' + Sim.TB[k]]; return [u.name, u.cost.metal, u.hp, dps(u), u.range, u.sp, u.size, Sim.foot(k)]; }))}

## Buildings

${table(['Building', 'Tier', 'Metal', 'Health', 'Radius', 'Drawn at'], war.map(k => [B[k].name, Sim.BRANCHOF[k] ? 2 : 1, B[k].cost.metal, B[k].hp, Sim.foot(k), Sim.drawn(k)]))}

## Units

${table(['Unit', 'Squad', 'Metal', 'Health', 'Damage a second', 'Range', 'Speed'], units.map(k => { const u = U[k]; return [u.name, u.sq || 1, u.cost.metal, u.hp, dps(u), u.range || '', u.sp]; }))}
`;
}
module.exports = { text };
if (require.main === module) { fs.mkdirSync(path.join(__dirname, '..', 'docs'), { recursive: true }); fs.writeFileSync(path.join(__dirname, '..', 'docs', 'NUMBERS.md'), text()); }
