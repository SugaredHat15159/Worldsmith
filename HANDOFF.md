# Worldsmith handoff

As of 26 December 2026, version 11.0.0. Paste or attach this file in a new chat and say what you want next.

## What it is

Worldsmith is Alex's own PC game: a 3D, multi-planet combat RTS in the spirit of Planetary Annihilation: TITANS, plus his own ideas. It is built with three.js and Electron, installs on Windows, and updates itself.

- Repo: https://github.com/SugaredHat15159/Worldsmith (latest release 11.0.0, commit b06edf1 on main)
- Private browser copy: https://claude.ai/artifact/QVgyob5rXxzwdgjepdnKwc (matches 11.0.0; no multiplayer there)
- Design spec, two tabs (economy and Tier 2; control, combat and replay): https://claude.ai/artifact/PD9TXJQXSmaiN9Lno9Z9cq
- The Planetary Annihilation mod, "Worldsmith Arsenal", is a separate project in its own chat. It is not in this repo.

## What Alex wants

- It should play and feel like PA: Titans, with his own spin. Combat first. Work and be fun.
- His additions: cities, custom titans, planet-wide shields, Sunlance, more superweapons, orbital war, epic battles.
- Start with a Commander. Losing it, destroyed or captured, ends the match. Sub-commander takeover is a match option, off by default. Fabricators build things.
- Bots, vehicles, air, naval and orbital are separate, each with basic and advanced tiers.
- Every unit has working AI. Titans can be controlled but do not have to be.
- Playable against AI or in multiplayer. PC only, mouse and keyboard. He cannot test on a phone.
- Menus: minimal, professional, useful. Not blocky, bubbly, tacky or AI-looking.
- Scrolling out stops at the planet and must never force the player off it. Shift and scroll carries on to the whole system. Clicking a planet goes to it.
- Patrol is the units' own AI. Direct orders always win.
- Colony and peace systems are out.
- He gave full permission to push to the repo.

### Feedback so far

- Early versions: "clunky" and "boring", "the gameplay is just not it".
- 8.1: "extremely laggy". 9.0 fixed the main causes, but he has not said yet whether it runs well on his PC.
- After 9.0: "this isn't really getting what I want". That led to the PA mod. He still wants to keep making Worldsmith, but has not said what exactly was missing. Ask him that first.

## New in 11.0.0

- **Free placement:** a building's exact spot is `b.at` (unit vector), read through `bpos(b)`. `b.tile` is only the ground type under it. Never call it `b.p`: having `p` is how the code tells units from buildings. Computer players and tests still place by tile centre.
- **Checks:** `canPlace` calls `clash` (room, `FOOT` radii) and `lie` (slope, water, mountains). `snap` moves Mines to deposits.
- **Blueprints:** `b.gh` until the first work arrives (`wake`). They are left out of `LB`, so nothing can target them.
- **Ground:** `ground(w, p)` in `sim.js` is the only height function. `skin()` in `view.js` draws it. `crust(full)` remains for exploding planets.
- **Line of fire:** `clear`, `shot`, `aims`. `u.bl` means the current target is behind the horizon or a mountain.
- **Orbit:** ships have `p, d, ord, cq, rt, post, bt, up`. `orbitWar` moves and fights, `fly` takes orders, `spotShips` sets `f.sn` (who can see it). Commands: `fly`, `fpat`, `fstop`.
- **Interface:** `selF` holds selected ships, `layout()` fills a dragged row or circle, `course` is planet picking on the system view.

## Already in 10.0.0

- **Orders:** Shift queue, clicked patrol routes, pause and resume, Fabricator work list, economy guard, orbital patrols.
- **Sight in the rules:** `S.see[planet][team]` strings, refreshed one planet a tick. Radar gives blips, mountains block ground sight, computer players obey fog and scout.
- **Wreckage, reclaim, capture.** `S.X` holds wrecks. Superweapons leave none.
- **Superweapon warnings:** `WARN` 6 s, `KILL` 45 s. Starforge and falling moons can be stopped.
- **History (L):** recorder and second copy of the simulation at the end of `sim.js`. `Sim.view(copy)` switches what the game shows, `Sim.view(null)` returns to the live match.
- **Commander:** 20,000 health, 66 damage a shot. Computer players keep a guard around theirs.

## What was already in 9.0.0

- **War:** same-planet or separate-planet starts, fog of war, cities, war plans (Defend, Expand, Attack), 72 trainable units, three custom titans, Quick and Standard length.
- **Economy:** metal and energy stream while things are built, nothing is paid up front. Build speed = metal supply x energy supply squared. Energy stalls fade radar, shields and superweapons. High, Normal and Low priorities.
- **Tier 2:** Commanders and Sub-commanders build Tier 1 only. Each Fabricator raises its own branch's advanced factory, whose Advanced Fabricator starts that branch's Tier 2. Orbital Fabricators cover both tiers. Others can help while the right one, the lead, is working.
- **Build power:** adds up in full. Fabricators can speed up factories.
- **Big weapons:** nukes, Sunlance, Planetary shield, Meteor caller, Stasis engine, Drop cannon, Interceptor silo, Starforge, Doomspike, falling moons, drilling titans.
- **Rendering:** only visible cliffs get walls, distant planets are simple balls, buildings are drawn in batches, off-screen things are skipped, resolution adapts to the frame rate.

## Code map

| File | What it holds |
|---|---|
| `game/sim.js` | All rules, units, buildings, map generation and computer players |
| `game/view.js`, `game/models.js` | 3D drawing, camera, effects, procedural models |
| `game/ui.js`, `game/menu.js`, `game/style.css` | In-battle interface, menus, looks |
| `game/net.js` | Multiplayer over WebRTC with copy-paste invite codes |
| `electron/` | Desktop window and auto-update |
| `test/rules.test.js` | 127 rule tests, all passing |

Useful names in `sim.js`: `flow` (economy), `crew` (builders at work), `BRANCHOF`, `FAB`, `canStart`, `starter` (Tier 2 access), `ai`, `warcmd`, `brains` (computer and automatic units), `pull` and `LEVELS` (difficulty), `unit()`, `orb()`, `bld()` (adding content).

### Rules that must not be broken

- `sim.js` may only use its own `rnd()`. Never `Math.random()` or the clock.
- Every player action goes through `Sim.exec(team, command)`. State `S` stays plain JSON.
- Breaking either desyncs multiplayer.
- If the shape of saved state changes, raise the save number `v` in `ui.js` (now 12, checked in several places).
- Nothing may copy PA's code, models, art or names. Only roles and ideas are shared.
- `S.war` is the real game. The old colony mode only remains because old tests use it.

## Releasing

1. Work on a branch. Run `npm test`.
2. Raise the version in `package.json` and the first two places in `package-lock.json`.
3. Add a `## <version>` section to `CHANGELOG.md`. It becomes the release notes.
4. Push to `main`. The Release workflow tests, builds Windows and Linux, and publishes five files. Installed games then update themselves, so a push to main with a new version reaches Alex's PC.
5. Update the browser copy with the changed `game/` files.

`gh` GraphQL calls were blocked in the old workspace. `gh api repos/...` worked.

## Test scripts

They are on the `dev-notes` branch in `dev/`, never on main. They expect the repo at `/home/claude/repo` and the scripts in `/tmp`. The Python ones need Playwright and Chromium.

| Script | Use |
|---|---|
| `ec.js 1,2 same` | Two computer players: economy, stalls, first Advanced Fabricator, match length |
| `wd3.js relaxed,normal,hard same attack` | Crude scripted player against each level |
| `prof.js` | Time taken by the rules |
| `length.js 1,2,3 same normal,normal` | Match length, winner, step time and wrecks |
| `perf.js <path to sim.js>` | Rules time per unit, to compare two versions |
| `orders.py` | Patrol, reclaim, zoom, history, play from here and results in a real browser |
| `orbit_place.py`, `base_moon.py` | 11.0 in a real browser: placing, rows, circles, launch, ship orders, patrol, transfer, a moon base |
| `gfx.py <game folder> ...` | Draw calls, triangles and frame cost, to compare two versions |
| `orb.js` | How much computer players use orbit |
| `late.py high`, `iso.py high` | Late battle: draw calls, triangles, time for each part of the picture |
| `mm.py 1366x768 n` | Pictures of every menu |
| `v14.py`, `st.py` | Clicks through the battle interface; stall and priority panels |
| `mp.py`, `el.py` | Two-player sync; desktop app start, save and load. `el.py` leaves Electron running, so close it before the next run |

## Known state

- **Match length, computer against computer, 11.0:** 16 to 17 minutes on one planet. On separate planets 25 and 36 minutes, and one of three was unfinished at 45.
- **Difficulty with the scripted player, shared planet, attack plan, 11.0:** Relaxed beaten 4 of 4 in 6 to 7 minutes. Normal beaten 3 of 4 in 6 to 9, one unfinished at 40. Hard lost 4 of 4 in 7 to 11.
- **Rules speed:** about the same as 10.0. Triangles and draw calls in a late battle are also about the same.
- **Drawing speed:** the same late battle draws 2.2 to 3.4 times faster than 8.1, measured without a real graphics card.

### Never tested

- The Windows installer and auto-update on a real PC by me
- A real graphics card
- Multiplayer between two homes
- Whether a person finds it fun

### Known gaps

- Mine and Power plant upgrades, nukes, outposts and launch fuel are still paid at once, not streamed.
- The computer rarely uses some things: Cloud rigs, Motherships, Starforge.
- No picture-in-picture view. Left out to protect the frame rate.
- Dropships do not fly to the army first. Units leave from where they stand.
- No storage buildings, sea mines or deep-space radar, which PA has.
- A stall or a lost lead is explained in text only, with no sound.

### Decisions still open

- If a campaign is ever added: does losing a battle end the run, or only cost ground?
- Tuning: how often the first big fight decides the match, now that wreckage can be reclaimed.

## Good first steps

1. Ask Alex what 11.0 is missing compared with PA, and whether the lag is gone. Settings can show the frame rate and which graphics card the game uses.
2. Fix that before adding any more content. The game has plenty of units already; feel is what he keeps pointing at.
