# Worldsmith handoff

As of 2 January 2027, version 47.0.0. Paste or attach this file in a new chat and say what you want next.

## What it is

Worldsmith is Alex's own PC game: a 3D, multi-planet combat RTS in the spirit of Planetary Annihilation: TITANS, plus his own ideas. It is built with three.js and Electron, installs on Windows, and updates itself.

- Repo: https://github.com/SugaredHat15159/Worldsmith (latest release 47.0.0 on main)
- Private browser copy: https://claude.ai/artifact/QVgyob5rXxzwdgjepdnKwc (matches 47.0.0; no multiplayer there)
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

## The plan Alex approved on 30 December (one release per stage)

1. Scars: done in 37.0.0
2. Broken planets: done in 38.0.0. Destroyed planets become rubble and metal fields to mine and fight over in orbit. New planet explosion in the same stage. Asteroids as bodies; like moons, they cannot carry a Planetary shield
3. Last stand: done in 39.0.0. Waves on one planet, alone or with friends
4. New campaign: done in 40.0.0. One system that remembers everything
5. Obstacles: done in 41.0.0. Ravines, cliffs, lone rocks
6. Living rivals: done in 42.0.0. This was the last stage of the plan. Ask him what comes next

Not answered by him yet: a match option where enough nukes crack a planet; orbital ships less deadly to Commanders.

## The second plan, chosen by Alex on 31 December (one release per stage)
1. Falling ships: done in 43.0.0, with nukes breaking planets as a setting (off by default)
2. Dangerous planets and the Terraformer: done in 44.0.0
3. Derelict titan and aces: done in 45.0.0
4. Moving your own planets: done in 46.0.0
5. Campaign with a friend: done in 47.0.0. The plan is finished

NEXT: the talk Alex asked for. What sets the game apart from PA, and which mechanics to cut because they confuse people. Talk first, build after he has chosen
Bridges over ravines: he does not want them

## New in 47.0.0: the campaign with a friend
- One side, two Commanders. `c.p2` `{ at, metal, stay, name }` is the second one, `cm(c, P)` gives either. Entries of soldiers, buildings and ships end with a 1 when they belong to the second. `choose(c, P, what, planet, alone)` collects both picks in `c.pick` and then runs the turn. `act` is only for playing alone
- Saved under `ws-saga2`, playing alone under `ws-saga`
- Battles have four teams: 0 host, 1 rival, 2 friend, 3 the rival's reserve. `siege.duo`, `base2`, `wing2` in sim.js. `keep` takes in a whole side
- menu.js: page `co`. The host does every move in `coDo`, the friend sends them with `Net.war` and gets the whole campaign back in `coNews`. `Net.rest` ends a battle without closing the line, `coBackOn` puts the handlers of the map back
- A battle left in the middle is in `ws-mp` with `camp.co`, and `resumeCo` goes on with it
- Test with two connected computers: mp47.py

## New in 46.0.0: moving planets in the campaign
- Only saga.js, menu.js and style.css. `tow(c, planet, next to, side)` starts it, `halt` stops it, `drive(c)` moves everybody one turn and also counts the turn
- `p.mv` `{ to, off, t, by }`. `polar(c, i, turn)` knows where a planet will be, so `place`, `near`, `when` and the trails on the map are right for moving planets too. Always go through it
- `orb` and `ang` of a planet change now. On arrival it takes the orbit of the other one, `BESIDE` apart
- Rivals: plan kind `tow`

## New in 45.0.0: dead titan, aces, Terraformer to any kind
- After the five stages Alex wants to talk about what sets the game apart from PA and which mechanics to cut because they confuse people. Do not start that before
- `cfg.derelict` (menu default on, skirmish and multiplayer only) makes `S.drl`. `drift()` runs it, `landfall()` picks the spot, `DRIFT` holds the times. On the ground it is a normal titan wreck with `x.drl`, the building site has `b.drl`, and `kill` puts the wreck back when the site is lost. `claim` and the group kind `hold` are the computer players
- `starts` and `helps` replace `canStart` and `mayHelp` where a building is known: a site with `b.re` takes any Advanced Fabricator
- Aces: `u.nm`, given in `credit` at three chevrons. Everything that copies `vr` and `xp` must copy `nm` too. saga.js `muster` compares `c.aces` with who is there and moves the missing to `c.fallen`. Garrison entries are `[w, kind, health, tile, rank, name]`
- Terraformer: `STEPS` is the map of kinds, `tfPath` the way between two, `routeT` the time, `W.tf` `{ to next, go target, k, dn, all }`, command `{a:'tform',id,to:kind}`
- `flood` raises and lowers the sea. `W.dry` is the land before the first flood, `W.sunk` the craters and ravines of a water world. Both are saved with a campaign planet
- Screen scripts that store something in localStorage must wait a second before a reload

## New in 44.0.0: Dangerous planets and the Terraformer
- `cfg.danger`: off, mild, full (missing means off). `S.danger` 0 to 2. `RISK` says which danger a kind of planet has, `brew` starts one, `perils(dt)` runs them, `S.haz` holds them. Menu default is mild
- `hazeAt` and `magAt` are used in `vision`: nobody sees into a sandstorm from outside, and radar fails in a magnetic storm
- Terraformer is building `tform`. `HEAT` is the order of kinds, `terraform` starts, `reshape` counts (`W.tf`), `become` changes `W.kind`. `W.born` is the kind the land was made with, and the campaign must create the planet with it, otherwise the land comes out differently
- view.js `regrow` rebuilds a planet after a crater or a change of kind. It has to put the buildings back itself (it did not before 44). `View.drawn(id)` tells a test whether a building is on screen
- Dangers use the game's dice, so scripts that expect a fixed computer player must set danger to off or look for the player's own buildings

## New in 43.0.0: Falling ships
- `tumble` is called from `sink` and puts a wreck into `S.hulls`. `hulls(dt)` moves it, lets every Orbital cannon in range shoot (`b.hc` is its own timer), asks the shield (`absorb`) and does the damage. `WRECKS` holds the three sizes, `shed` leaves the metal
- `S.crack` is the nuke setting (`cfg.crack`). `weaken` counts `W.nk`, `toughness` says how many a planet takes, `W.brk` is the moment it breaks
- Small ships (less than 350 health or 1,000 metal) burn up
- Screen check `t43.py` takes about seven minutes on the slow test machine

## New in 42.0.0: Living rivals
- Campaign only. `S.lore` is set when a side in a siege match has `know` (list of groups). `LORE` in sim.js holds the groups, `lockOf` turns them into `T.lock`, `grasp` unlocks in the middle of a battle, `stands` notes what a falling side still had. `keep().lore[T]` is what each side learned
- Veterans: `u.vr` 0 to 3, `u.xp`. Shots carry `f` (the shooter) only when `S.lore` is set. `credit` counts, `RANK` holds the thresholds
- saga.js version 2: `c.tech`, `c.rv[i].tech/plan/mad`, `c.moon`. `scheme` picks a plan, `scheming` carries it out, `moonfall` lands moons, `salvage` strips or rebuilds a wreck on the map, `hurl` throws a moon. `upgrade` brings old campaigns along with all technology
- Strongholds (`strong`: fort 18 or more, or an advanced factory standing) give the rival its technology in battle. Outposts do not, and are one level easier before turn 7
- Conquest and `game/campaign.js` are gone
- Balance: with the computer on the player's side, outposts fall in 16 to 20 minutes about two times in three. Strongholds are open. Nobody has played a whole campaign by hand
- A function called `learn` already existed. Check names first

## New in 41.0.0: Obstacles
- `carve(W, k)` in sim.js, after bases and deposits are placed, with its own dice. `cfg.rough`: none, some, many. Missing means none, so old tests and maps are unchanged
- A cut tile is type 4 (mountain) with `W.cut[t]`: 1 ravine, 2 cliff, 3 rock. Height comes from `W.dig`. Ravines do not stop sight or shots (`clear`, `vision`)
- `slope` and `wall` keep the ground flat up to the edge. The rules and the picture use the same function
- The sea is only drawn near water when a planet has cuts, otherwise it would fill the ravines
- `keep()` saves `cut`; `dig()` (asteroid impact) removes it
- Campaign and Last stand always use `some`
- Screen check s7 runs with obstacles off, because its enemy Commander otherwise wins the fight

## New in 40.0.0: Campaign
- `game/saga.js` (`Saga`): the war between the battles. Pure rules with their own dice, testable in node. State in localStorage `ws-saga`. `match(c)` makes the battle config, `result(c, side, min, keep)` takes the outcome in
- `cfg.siege` in `Sim.create`: a battle on a remembered planet. `Sim.keep(T)` returns everything the campaign stores (terrain, metal, wrecks, buildings, garrison, ships). Titans are stored as `t0..t3`, because their kind holds the team number
- `camp` in ui.js holds `{ saga: 1, seed, turn }` for campaign battles and `{ seed, i }` for Conquest
- Numbers to tune: `REACH`, `CARRY` 50, `STAY` 80, `SKILL` (grow, peace, rest) and `FORT` in sim.js
- Balance so far only with the computer playing both sides: first attacks went about half and half, wars take 4 to 16 battles
- Player-facing name is Campaign. Conquest stays until Living rivals
- Test helpers wrote: quick wars with odds, whole wars with real battles, and a screen script. They live in the work folder, not in the repo

## New in 39.0.0

- `Sim.create({ stand: { skill, goal, kind } })`. The attackers are an extra team with `horde: 1` (not `raid`, that is an old timer): no Commander, base or economy. `S.st` = state (`n`, `next`, `plan`, `q`, `clear`, `think`). `standstep` runs twice a second from `warstep`, `wavePlan` decides what comes and where, `raidBrain` moves them, command `wave` calls the next one early. Pods with `sky: 1` come straight from orbit
- Up to 4 players plus the attackers, so 5 teams. Red (colour 1) belongs to the attackers: `standCols`
- `menu.js`: page `stand`, `standRules`, `standCfg`, `stood` (best results in `ws-stand`); lobby choice `conf.game`
- `ui.js`: `waveBox` in the panel `#goal`, rings on ground and map
- Balance, computer as the only defender: Normal holds past wave 20, Hard falls at 11, Brutal at 9
- Checks: dev/photo/t39.py, dev/mp39g.py

## New in 38.0.0

- `sim.js`: `doom` calls `wreck(W)`: `W.kind = 'rubble'`, `W.rub`, `W.was` (old kind), `W.back` (when it opens, `WRECK` = 45 s), new arrays, `ore` marks the pieces of the core. `wreckage()` opens it and emits `field`. A thrown moon and an asteroid leave nothing. Station `osift` (site) -> `sift` (F), 28 metal, on `ore` tiles only, `snap` finds the nearest. Radar is ignored in rubble (`vision`, `spotShips`)
- Asteroids: `rocks()` adds two worlds at the end of `S.W` (`ast`, `moon`), `lumps()` shapes them through `W.dig`. `needEng(w)` = 1 for asteroids, 2 for moons. `smash` takes a `tile`, and an asteroid ends in `crash` with `AST.r` instead of `doom`. The seed is put back after them, so maps are the same as before. `cfg.rocks: false` leaves them out
- `watch()` skips empty planets
- `view.js`: `wreckField` (rubble, all tumbling in the shader), `slabs` (crust in pieces), `explode` -> `breaks` -> `breakUp2` -> `breaking(dt)`; `ballR` puts the camera on the orbit above rubble
- `ui.js`: `thrown`, mode `hurl`, `deposit` includes `osift`
- Checks: dev/photo/t38.py clicks through it, b38.py and e38.py photograph the explosion and the impact. `mp36.py` carries localStorage across pages itself: headless Chrome sometimes drops all of it when a heavy page closes (a marker key vanished too, and 37.0.0 showed the same)

## New in 37.0.0

- `sim.js`: `W.dig` (tile -> height offset, used by `ground()`), `W.crat` (list of craters), `crash()`, `dig()`, building `rock` (Asteroid beacon). `cause`, `via`, `note` fill `S.T[i].cm.log`, the last 10 hits on a Commander. Titan hulks are entries in `S.X` with `hk` (building) and `uk` (unit); command `revive`. `fallAt(w, k)` is the path of a thrown moon, `k` from 0 to 1. `dome` is refused on moons
- `view.js`: `regrow(i)` rebuilds one planet when its craters change, `rocks1`, `hulk`, the dashed path in `transfers`
- `ui.js`: `layerOf`, `overlay`, `inOrbit`, `halo`, `popK`/`popT` (selection), `cmdAlarm` (panel `#alarm`), `hitName`, `hitBy`, `report` (end screen), `hulkAt`
- `menu.js`: `GROUPS` puts pages under Singleplayer, Commander and Settings; tabs are `.subnav`
- He confirmed on his own PC that the black flashing is gone

## New in 36.0.0

- `net.js`: rooms. `openRoom(code)` listens on three public MQTT relays over WebSocket (`RELAYS`, or `localStorage['ws-relay']` for tests), topic and AES-GCM key come from the code by PBKDF2. A guest knocks (`enterRoom`), the host answers with an offer, the guest with an answer. The long codes (`invite`, `join`) still work without a relay
- `seats`: team -> `{pid, name, here}`; `pid` is `localStorage['ws-pid']`. `admit(link, team)` seats somebody in a running match: runs `back` for everyone, then sends the packed state (`big`, message `z`). `give(team)` hands a side to the computer, `bye()` says goodbye, `restore(mp)` continues a saved match
- `ui.js`: `netPlay()`, `netDraw()` (panel `#net`), `resumeHost`, `resumeNet`, saves `ws-mp` (host) and `ws-room` (guest)
- `sim.js`: commands `back` and `roam`; `rove()` and `pat.z` are roaming patrols (`z.all` = whole planet); `SITE`/`HUNG` are stations built in place; ground fire of ships uses `gt` (own target), `ga` (ordered target), `gr`, `gcd`, `both`; `barred()` blocks portals under a rival's shield
- `view.js`: pods land upright (`sit`, `husks`), `course()` has a straight last part. `ui.js`: `chosen()`, `brackets()`, `boxHits()`, `unitAt()`
- Tests: `mp36.py` needs a local broker (`npm i aedes ws`, see `dev/broker.js`). The public relays were never reached from the build machine

## New in 35.0: the interface, from a picture and a prompt of Alex
Zones, and what draws them (all in ui.js, all in `ui()`; look in style.css under "the battle interface"):
- Top left `#views` + `#inf` in `#tl`, objective `#goal` (folds: `goalShut`). Top middle `#res` (`flowBar`), `#mid` = `#why`, `#plan`, `#feed`. Top right `#worlds` (globes, `pinfoOpen` opens `#pinfo` = `planetCard` + `#orb`), `#strike`
- Middle left: nothing may ever go there. Middle right `#orders`: `orderBar(h)`. `context()` still writes the panel as HTML, and `orderBar` takes its buttons out of it, so a new order is a button in `context()` plus an icon in `OI`. `CORE` gives the sequence, `TOOLS` = `tool` ('one' | 'row' | 'fill', key \\, action `tool`), `giving` says which one is lit
- Bottom left `#ctx`: `picked1` (pictures only, the words are in `data-n`). Bottom right `#quick` (`#idle`, `#divs`), `#loc`. Bottom middle `#cmd`: only with `maker()`. Groups = `SEC.fac`, `SEC.def`, `SEC.metal` (Factory, Combat, Utility). `.cell.t1` / `.t2` tint the picture with `--t1` / `--t2`
- The dock is only as large as its content: `rows` by the number of cards, Tier 2 starts its own row. Nothing selected = no dock, no order bar, no selection panel (Alex asked for this)
- Units have no limits for players (`LOTS` = 3000 only protects the frame rate, as in the reference). Computer players stop at 500, easy ones at 200. `GROUND` lists what any Advanced Fabricator may start although it belongs to orbit
- `tidy()` ends a mode when nobody selected can carry it out. Menu, Rivals, Statistics and History are only in the menu under Escape
- `--acc` is the interface blue, `--team` the player's colour
- dev/photo/h35t.py clicks through all of it, at any window size

## New in 34.0: conquest, proving ground, fog of war
- game/campaign.js (`Conquest`): galaxy from a seed (`galaxy`), cards (`CARDS`), locked buildings (`LOCKED`), starts (`START`), `match` builds the config of a battle, `result` ends it. Saved under `ws-conquest`. A running battle carries `camp: { seed, i }` in its save. Pages in menu.js (`newWar`, `galaxy`), end of a battle in `Menu.battle`
- sim.js: `S.T[T].mod` (hp, dmg, spd, cost per class, eco, rate, store) read through `mod`, `extra`, `modded`; `clsOf` gives the class. `S.T[T].lock` lists buildings a side cannot build. `eco` on a team = income factor. More health works as less damage taken
- Proving ground: `sandbox: true` in the config, `S.sand`, `S.calm`, `S.free`, command `sand` (`put`, `del`, `free`, `calm`, `fog`). Panel: `sandDraw` in ui.js
- Fog of war: `paintFog`, `shrouded` in view.js. One shell around the planet multiplies what is below it, from a 256 x 128 map (red sight, green radar). The old `aF` attribute on the ground is no longer used
- 33.0.1: the black flash. `adapt` only sets `fit`; `draw` resizes at its start. Never resize a canvas after drawing to it. With glow on, only the inner target changes size. The shadow map is redrawn every other frame, and in between its matrix follows the planet
- dev/photo/cq.py plays through conquest and proving ground, fog.py shows the three states, fl.py measures brightness frame by frame

## New in 33.0: own keys and comforts from the reference
- keys.js: turns the chosen key into the built-in one before the game sees it (`GROUPS`, `set`, `reset`, `hint`). ui.js still only handles built-in keys. New action = a line in `GROUPS` plus its built-in key in the keydown handler
- ui.js: `groupBar`, `CATS`, `sightings`, `peekAt`, `ringAt`, `sample`/`graph`/`statsDraw`, `hueList`, `looks`, `recolor`. view.js: `opt`, `eyes`, `north`
- Saves also hold `tally` and `actN`. sim command `resign`

## New in 32.0: stage 6, the last of the list
- view.js `second(dt)`: draws `P2` into its own texture about 15 times a second by swapping `cam` and `C`, then copies it under `#pip`. ui.js `pipShow`, `pipCopy`, `pipSwap`, `pipPlace`
- Pings: `Net.ping(w, p)`, ui.js `pinged`. Not part of the match state
- Colours: `Sim.hues`, `S.T[i].col`, `Models.PAINT`, `View.paint`. Looks only
- `act('all', 'land' | 'air' | 'sea' | 'orb' + 'near')`. Settings `keyv`, `zoomv`, `edge`
- dev/photo/s6.py clicks through all of it
- All six stages are done. Agree on a new list with Alex

## New in 31.0: stage 5, computer players
- `groups(T, w, now, easy, y)`: groups in `S.T[T].gr`, `u.gi` marks a member. `peril` = known danger around a point, `pick` = best target it can beat, `me.bad` = places where a group was lost. `orbitGroups`: warships only attack with `f.ag`
- Economy in `ai()`: `draw` (what everything would use), `poor`, `big2`, `idleS`, key sites, Commander builds power early, each idle factory picks from `bag`
- `STYLES`: `mix`, `line`, `raid`, `guns`, `tier`. `random` is resolved in `create`
- `spot()` now sorts first and checks after. It was the cause of the long steps
- dev scripts: `sty.js` (style against balanced), `early.js` (first 11 minutes), `duel.js`
- Computer against computer: 26 to 39 minutes, first fight 3 to 4, Tier 2 at 9 to 11

## New in 30.0: audit against the reference's data files
Alex, 29 Dec: "look through all the pat files and find things you did wrogn and redo them". Mechanics and numbers only; no code, models, art or names are taken.
- Who builds what: `NOCMD`, `GROUND`, `ORBT1`, `PICKY`, `canStart`, `mayHelp`, `who`, `starter`, `gate`. The Commander doing no Tier 2 is Alex's own rule
- `facsOf`: advanced factories also build basic units. `COOL` pause between units. `helpRate`: basic Fabricators count half on factories. `upgrade(T, l, ids)` needs builders. `ROT`: abandoned sites
- Silos: `b.hold`, `b.mi`, `ANTIM`, `ICPT`. Bastion `u.mi`. Drones and pods cost metal (`mt`)
- Targets: `TR`, `traitOf`, `ORDER`, `PICKS`, `prefOf`, `findW`. `turn` = degrees a second. `UPGUN` reaches orbit, `netted`/`MISSILE` interception, `tp` can hit submarines, `wade` and `hov` cross water
- `drawsE`/`usesE`/`litE` and `x.off`: energy use, command `energy`, K. `first` on `train` and `ship`: Ctrl and click, `q.once`
- Different on purpose: Goliath's extra cannon, titan extras, Orbital factory builds Anchor, Cloud rig and Space mine, no Commander heavy shot, linked gates, all of Alex's own weapons

## New in 29.0: real scale balance, spacing, orbital flights
Alex, 29 Dec: 28.0 "is just bad", builds too fast; he wants the balance, controls and comfort of the reference game first, then his own additions on top, with better performance. No doctrines. Flights must follow orbits.
- sim.js: `BAL` = one table for U, B and F (1 distance unit = 5 m), `RATE`/`WORKS`/`ARM` = build rates, applied by `rebalance(w)` from `tables`. `TIPS` = texts for the war. Titans take theirs in `register`
- Fields: `af`/`wf` = factor against aircraft / ships, `ep`/`ed`/`ec` = energy a shot, filling speed, store (`u.am`, `charge`), `eye` sight, `rad` radar, `gap` spacing of a drag, `v` shot speed
- Economy is linear in energy and metal. Nothing heals by itself in the war
- `leg`, `travel`, `course(p, z)`: flights; view.js `route` only calls `course`
- ui.js `spread(k)`: spacing. Cities only with `cfg.cities`. Saves v 22
- dev/balance_gen.py builds the table, dev/pace4.js match length, dev/stall.js energy of computer players, dev/crs.js flights
- pa.py "double click" can fail on a machine without a graphics card: 0.8 s pass between the two clicks there
- Next: stage 3 as below, and whatever he says about the new balance

## New in 28.0: stage 2 of 6, repair units
Stage 3 is next: interception (Needler, Halo), Broadside and Javelin against orbit and pods, Scrapper over water, Breaker torpedoes, Shade radar.
- sim.js: `SAP` = short build list of each repair unit (medic, surgeon, tender, angel). They are in `POW`, so `builder(u)` is true, but `isFab(u)` is not. `canStart`, `mayHelp`, `gate`, `may` and `worker` ask `SAP` first
- `RECL`/`salvager` = who clears wreckage, `seizes(u, x)` = who may capture what (Tenders only near water)
- `beats`: repair units on patrol run `worker`, and `fighter` when there is nothing to do
- ui.js: `maker()` gives no grid to a Halo; view.js keeps their Repair marker
- New check: dev/photo/st2.py. Saves still v 21

## New in 27.0: stage 1 of 6, the six missing buildings
Plan and unit-by-unit list: tab "Roster and stages" of the design doc. Alex says "next stage" to go on. Stage 2 is repair units (capture, lay mines, clear wreckage).
- sim.js: `gun1`, `lmine`, `smine2`, `mstore`, `estore`, `deepr`. Fields `trap`, `keepM`, `keepE`
- A `trap` takes no `occ`, no path and no collision, and never counts as base for the computer (`mineB`, `close`, `warcmd`, `foeB`, `foe`). When it did, armies ran out to defend mines and matches got 10 minutes shorter
- `traps()` sets them off, `MINESEE` = who finds them, `knows`/`spotted` use only `b.sn` for them, `heads()` = warning of the Deep space array, `OSEE` for `deepr` is the whole orbit
- view.js: markers `store` and `trap`. Saves still v 21
- New check: dev/photo/st1.py

## New in 26.0: PA controls, idle units hold still, Dropship, troop gun, pod defence
Alex sent a PA: TITANS archive (data and interface scripts, no engine) and asked for its controls and behaviour. Mechanics and key letters only; own code, names and numbers. Spec: tab "Controls and transport" of the design doc.
- sim.js: people's units start with `ms: 1` (hold). `still(u)` + `u.ss` in `crowd`: idle units are never pushed, movers go round, the first to stand there stays
- `assign`/`placeBy`: with `ids` given, only those builders build. Without `ids` (computer, tests) the nearest is drafted
- Dropship `lift: 1`: `takeOn`, `setDown`, `ferry`; ship fields `get`, `put`, `cargo`; events `lifted`, `setdown`. `lift > 1` (Mothership, Daystar) still uses `launch`. `HEAVY` = Titan refusal
- `ucannon` is a factory: `cannoned`, `loadOf`, `GUNMAX`, `volley`; units inside in `b.sh`; pods start with negative `t`
- `UMB` + `screen()`: Orbital cannons (`cannon`) shoot pods in the last 4 seconds, event `ward`
- `warcmd`: the computer Commander leaves a losing fight, only before 1,200 s and against fewer than 20 attackers. Without that limit matches ran 10 minutes longer
- ui.js: `mods`, `choose1`, `boxed`, `dropDrag`, `troops`, `go`/`views`/`spots`/`track`/`follow`; new keydown table. `Net.send` returns the error in solo play
- Saves are v 21. New check: dev/photo/pa.py (selection, broken drags, orders, Dropship, cannon, camera)
- Still open from the 25.0 review: quieter HUD, Tier 2 outlines, more Goliath damage

## New in 25.0: stalls explained, Tier 2 hints, hits, one place for numbers
Alex asked for a review and approved steps 1 to 4 of it. Not built yet from that review: quieter HUD (fold objective and moons), distinct Tier 2 outlines, more damage for the Goliath (test 250 to 290 a shot, now 195).
- sim.js: `SIZES` = [radius, drawn scale] for every building, `speed(e, m)`, `plantOut(w, lv)`, `explain(T)` (read only: drains, best builders to release), `gate(unit, building, lead)` = reason or ''. In `crew`, builders that are not under direct orders leave factories below 70% energy and take power first
- ui.js: `short` (stall line and the release button, action `free`), `speedCard` (#spd), `tierLine` (#gate), `barred` (reason at the pointer), `priceOf`. view.js: `struck` = hit flash and pale part of health bars; models.js: varying `vF`
- docs/NUMBERS.md is written by `npm run numbers`; a test fails when it is out of date. Run it after changing any number
- Saves still v 20. Matches between computer players: 24 to 33 minutes on four maps

## New in 24.0: smaller bases, clearer fights, views, start worlds
- sim.js: `FOOT` (factories about -27%, rest -10%), `rim` at least 1.45, `room(e)` = space between units. view.js: `BIG`, `sizeOf` match. Titans unchanged. Saves still v 20
- view.js: `vista` 0 standard, 1 battle, 2 metal; `veins` (glowing nodes), `crews` (lines from builders to sites), `yards` (big work in the system view), `skirm` (sparks), `beamK`, bigger `mushroom`. models.js: `rim` uniform = edge light by distance
- ui.js: `VIEWS`/`setView` (#views, key N), `cues` (sounds for idle and arrived). #mid stacks view bar, stall line and war plan
- menu.js: skirmish is always `start: 'same'`; `conf.mstart` is the host's choice, default 'apart'
- Tests: dev/photo/r24.py measures overlaps of all HUD parts at five window sizes; every line must end with "BAD" and nothing after it

## New in 23.0: Titan sizes, one marker table, nodes without markers
Alex asked for markers exactly as in the Field manual, no symbol for metal nodes, and Titans that are not all gigantic.
- sim.js: `PARTS.body[..].size` (walker 2.6, hull 2.3, tread 1.9, hover 1.25) and `F.helios.size` 1.5 are the only place for Titan scale; change `big`, `tall` and `FOOT` with them. Thunderhead is a raider: 3,200 health, speed 7.8, 1,490 metal
- view.js: `GLYPHS` + `roleOf`/`kindOf`/`shipOf`/`barOf`, list `things(w, all)`, drawn by `structures` (planet) and `chart` (small map). `glow` lights up free nodes while placing. `zone` has smooth edges
- ui.js: `cursor` (#cur, text at the pointer), `leadFor`/`keysFor` (#mode, line above the grid). The N key and node dots are gone
- Tests: dev/photo/m23.py, m23b.py (pictures), dev/pace3.js (match length, two versions side by side)

## New in 22.0: Titans in the open, no grid, larger worlds, small nodes, markers
Spec: "Open ground" tab of the design doc.
- sim.js: `foundry` is gone. `TB` = titan blueprints (buildings that `birth` turns into the unit), `isTB`, `mayHelp`, `titanCap`, `bcost`. Only the matching Advanced Fabricator starts one, only the same branch helps, never the Commander
- `npos(w, tile)` = place of a node, from the map number, never stored. `order`, `land`, `rally` take an exact point `p`
- `grand` sets planet sizes and orbits (shared home radius 87, moon 32). Unit and building sizes never depend on a planet
- The hidden patches ("tiles") still exist for land/sea, sight and paths. Nothing is drawn or placed by them, except patrol corners, pods and superweapon targets
- view.js: `zone`/`spots` (highlights), `GLYPHS`/`roleOf`/`kindOf`/`structures` (markers). Trees have no marker on purpose
- Saves are v 20; 21.0 saves do not load. Matches between computer players last 20 to 45 minutes on a shared planet; one of nine had no winner after 60
- Pictures: dev/photo/t22.py, t23.py. The full rule tests take about 5 to 8 minutes now
- Not tested: real graphics card, installer on a real PC, a multiplayer match played to the end between two homes

## New in 21.0: battle screen, landing zones, metal nodes
Alex sent seven screenshots of the look and layout he wants. Layout and behaviour follow them; frames, pictures and words are our own. Spec: "Battle interface" tab of the design doc.
- sim.js: `landingZones`, `spotsOf`, `zoneAt(T, tile, w)`, `drop(T, tile, w)`. `S.T[i].spots = [[planet, tile, radius]]`, first one is the generated start. `land` command takes `w`. 60 s to choose. Landing sets `t.home`. No random numbers in there, so old seeds give the same maps. Saves stay at v 19
- ui.js: `flowBar`, `sideBar` (top line), `orbitMap` (planet list), `cards`/`hotCards` (grid, number keys), `facts`/`tipDraw` (card), `dress` (picture and order icons for the selection), `nodes`/`paintNodes`, `landSys`/`paintLand`. `locked()` is gone: what cannot be built is not listed
- style.css: one block "the battle interface", `.fr` is the frame. Sizes change at 1500, 1300 and 1000 px wide and 820 px high
- Tests: dev/photo/nui.py (real clicks, 34 checks), nh.py (pictures), mp2.py in dev (two players landing on separate planets)
- An order strip on the right edge, as in one screenshot, was left out on purpose: orders sit with the selection

## New in 20.1: Commander opening orders and match rules

- `S.T[i].brief` = {fire, patrol}, cleaned by `Sim.brief`; used in `touch` and `patrol`. Menu page Commander, tab Orders, localStorage `ws-brief`. No stand-ground option: a Commander never steps toward targets anyway.
- A patrol of a Commander or Sub-commander has `pat.only` = 'fight' (default) or 'all' (`worker` with Tier 2 excluded). Button `patcmd`, command `patjob`.
- Match rules: `S.succ`, `S.flee` (`mayGo`, `GROUNDED`), `S.stores` (`STORES`). Guests get them as text (`ruleText`, lobby field `rules`).
- `command()` collects every team that lost its Commander before calling `fall`, so simultaneous losses are a draw (`S.over.side` -1).
- Save number stays 19; 20.0 saves load. Full spec: design doc tab "Commander". Clicks: `dev/photo/cord.py`.

## New in 20.0: Commander without powers, Commander design, fixed titans

His words: no special Commander abilities or ability keys; no per-Titan customization; menu customization is Commander design only, looks only, no effect on balance or sync.

- Gone from sim.js: `cast`, `POWER`, `u.leap`, `S.bub`, `cm.cds`, `cm.charge`, `drill`, the titan parts beam, flame, nanite, beacon, drill, core, light armour. models.js still holds drawing code for a few of those parts; nothing uses it.
- `TITANS` (4 fixed) replaces `S.T[i].titans`. `LOOKS`, `AILOOK`, `outfit(d)`; the look is stored in `S.T[i].look` and never read by rules or `hash`.
- Menu page `look` (was `shop`), kept in localStorage `ws-look`. models.js: `UNI.cmdr(q, look)`, `EMBLEM`, `FINISH`, `TRIM`, `LIGHTS`, `dress(looks)`, `worn(team)`.
- The Commander can reclaim now (`builder` instead of `isFab` in the `reclaim` command).
- Doctrines (Industry, Assault, Expedition) are still a small gameplay choice in the skirmish setup. He was told; no answer yet.
- Save number is 19. Pictures and clicks: `dev/photo/cm.py`, `cmenu.py`, `land.py`. Design doc tab "Commander".
- `ctl.py` "nobody wanders": units step up to about 10.5 from where they stood to fire. Same in 19.0, so the limit there is 11.

## New in 19.0: linked portals

His words: click one portal, then another, to link them; order units by clicking the portal and they walk through; no Titans; stays open indefinitely but uses a lot of energy; beam units down.

- `S.links` = [{a, b, o, k}]: two portal ids (Warp gate or a ship with `portal` in F), owner, charge 0 to 1. Rules in sim.js: `PORTAL`, `portalOf`, `linkOf`, `farEnd`, `link`, `unlink`, `portalsStep`, `enter`, `cross1`, `portalFor`. Commands: `link` {x, y}, `unlink` {x}, `enter` {ids, x, q}.
- Unlinked gates do nothing in war mode. `launch` uses a link if there is one, for everything but Titans. Computer players link on their own and drop a link after 75 unused seconds (`auto`).
- ui.js: `selPort`, `portAt`, `gateXY`, `linkUp`, `linkMode`, `portText`, `portRow`. Changing planet with an unlinked portal selected keeps link mode on.
- view.js: `gateway` (tunnel), `shaft` (beam), `pool` (ground light), `portals(dt)`, event `cross`, `gone` (units being pulled in), `e.dp` (units riding down). Do not name anything `ghosts`, it is taken.
- Save number is 18. Pictures and real mouse clicks: `dev/photo/link.py`, `dev/photo/clk.py`.

## New in 18.0: mechanical Daystar

- Look: he wants the Daystar mechanical and futuristic, "not like magic and smooth". The crescent from 17.2 is gone. Smooth is only right for Thunderhead.
- Design is original on purpose, not a copy of PA's Helios.
- Full rules are in the design doc tab "Titans". 

## New in 17.2: crescent Daystar

- He disliked the blocky Daystar. It is now a smooth crescent round a small star (`helios` in models.js), in the same style as Thunderhead. Smooth and futuristic is the style he likes for flying things.
- Offered, not answered: let the Daystar work as a moving Warp gate linked to a normal gate.
- Pictures: `dev/photo/day.py`. Save number stays 17.

## New in 17.1: sleek Thunderhead

- Alex wanted the air titan futuristic and sleek; he is happy with the other titans. It is now one smooth blended wing: `hover` in models.js builds it with `skin`, a surface over `key` cross-sections.
- Colours with a glow of .055 skip the armour panel lines, which keeps a surface smooth.
- Pictures: `dev/photo/jet.py`, `jet2.py`. Save number stays 17.
- Known: matches between computer players on Fathom often end after about 8 minutes. Offered to slow them down, he has not answered yet.

## New in 17.0: titans as war machines

- Alex wants titans in the spirit of Planetary Annihilation: heavy military machines. No spiders, faces, teeth, tusks or other gimmicks. They must still be original designs, not copies.
- Bodies are now walker, tread, hover, hull. The spider and Widowmaker are gone. Standard designs: Goliath, Thunderhead, Ironclad, Tidebreaker (`x00` to `x03`). The workshop holds four.
- Tidebreaker, Daystar and Doomspike are as in 16.0. He asked to keep the water titan.
- Save number is 17. Pictures: `dev/photo/ti.py`, `rel17.py`.
- Where the 16.0 section below names five bodies, the spider, Ironmaw or Widowmaker, this section wins.

## New in 16.0: titans

- Full rules, sizes, looks and effects are in the design doc tab "Titans".
- Five bodies, each with its own model function in `TITAN` (models.js): walker, tread, spider, hover, hull. `arms` and `module` draw any weapon or special at any mount. `TB` lists where shots leave.
- Standard designs: Goliath, Widowmaker, Thunderhead, Ironmaw, Tidebreaker. The workshop holds five. AI names must not repeat unit names (Stormcrow and Kraken are taken).
- `PARTS.body` carries branch, size, height, crush, wade and sea. `needs` checks the branch, `BRANCHOF.foundry` is `any`.
- `swing` turns titans slowly, `girth` counts range to the hull, crushing runs with the other titan specials, the fall is a shot with `by: 'titan'`.
- `weight` in view.js draws dust, wakes, downwash and current. `GLYPH` holds the icon shapes.
- The foundry floats, so water worlds have titans.
- Save number is 16. New tools in `dev/photo`: `ti.py` (every titan), `tf.py` (walk, fire, fall), `rel16.py` (pictures), `wp.py` (workshop in a plain page, the photo harness does not draw its preview).
- Pace: 6 land matches, median end 23 minutes, first titan at about 16 to 17.
- Not tested: a real graphics card, a real Windows PC, multiplayer between two homes.

## New in 15.0: water worlds and scale

- Full rules, sizes and edge cases are in the design doc tab "Water worlds and scale".
- World kind `deep`: no land at all. System `fathom`, and sometimes one in random systems. Nodules and vents also lie in other seas.
- `FLOATS` lists what may stand at sea, the rest needs solid ground. `wetAt`, `afloat`, `swims`, `wading`, `isDeep` are the helpers.
- The Commander and Sub-commander have `wade: 1`: they cross seas at 70% speed. Floating buildings and wading Commanders have layer 7, so torpedoes reach them.
- Ships cross only between two linked Warp gates that float. Ground units are refused on a deep world.
- Bigger `FOOT` values, `rim(b)` for weapon reach to large buildings, `TITAN` 2.6 in `view.js`. Sizes never depend on the planet.
- A builder the player commands leaves a finished factory when more jobs wait. It is limited to `hand(u)` on purpose: giving it to computer players cut matches from about 24 to 11 minutes.
- Save number is 15. New tools: `dev/deep3.js <system> N` (two computer players), `dev/photo/sea2.py` (sizes and pictures).
- Pace: `pace.js` 6 matches, median end 21 minutes on land (14.0: 24). Water matches with equal computer players: 9 to 20 minutes.
- Not tested: a real graphics card, a real Windows PC, multiplayer between two homes.

## New in 14.0: units obey

- Alex found the default AI too much. A player's unit now does nothing without an order. Full spec: design doc, tab "Unit control". Do not add automatic behaviour outside Patrol and Auto.
- `hand(u)`: a player's unit that is not on Auto. Every automatic behaviour asks it first. `addU` sets `auto: 0` for players.
- `allowed` is the leash (`GUARD` 8, `AMLEASH` 12), `keepPost` sends idle units back to `u.pa`, `escort` follows a friend. `settle` is an older, different function.
- Commands: `stance` (`fs`, `ms`), `escort`, `order` with `am` (advance), `patrol` with `q`.
- A direct order ends a patrol. With Shift (`q`) it goes on afterwards (`pat.back`).
- Orbital Fabricators of a player only work on `f.jl` and `f.jb`, or on patrol.
- Save number is 14. New tool: `dev/photo/ctl.py`.

## New in 13.0 and 13.1: stage 6, menus, controls and pace

- The full plan is in the design doc, roadmap tab, "Menus and controls in 13.0". All six stages are built.
- **Menus:** `Sim.builds(kind)` and `Sim.makes(team, factory)` are the only lists. `maker()` in `ui.js` reads the selection, `cards()` draws the list, `locked()` writes who builds the rest. `placeBy` refuses builders that cannot start the job.
- **Orbital layer:** `SKY` / `sky(k)`. Only `yard` for now. Such buildings are left out of `LB`, `cellB`, `W.occ` and paths. Ships and `SHOTUP` guns target them in `orbitWar`. In `view.js` use `wb(b, h)` for a point above any building.
- **Launchers at sea:** `wetAt`, `afloat`, `reaches`. Only fliers, ships, hover units and Orbital Fabricators can work there.
- **Commands added:** `spread`, `standing`, `unq`. `area` also takes assist, repair, help and capture. `train` and `ship` take a factory id. `place` takes `fs` (Orbital Fabricators).
- **Patrol:** `lane`/`laneTile` make the wide front, `heed` passes a factory's standing order (`b.so`) to new units.
- **Under construction:** `Models.rise` is a second material with a BUILD switch, used only while something is being built.
- **Pace, computer against computer on one planet:** first Advanced Fabricator 7.8 min, first titan 15.6, match 23.2 (17 to 28).
- Right-drag with units selected spreads them. The setting `rcam` gives it back to the camera.
- Save number is 13.
- New tools: `dev/photo/hud.py`, `drag.py` (every drag with a real mouse), `sz.py` (screen sizes), `dev/pace.js`.

## New in 12.4.0: stage 5, strikes and battle effects

- Alex said on 27 December that 12.3.1 "works great" on his PC. Stage 6 (HUD, control and pace) is next and is the first one that changes the rules on purpose.
- Only `view.js` and `models.js` changed.
- **Shows:** `stage(w, seconds, f(t, dt, onView, s), end)` runs an effect over time. `theatre` updates them all each frame. Each strike is its own function: `sunlance`, `glassfall`, `mushroom`, `hole`, `omen`, `freeze`.
- **Ground marks:** `stain(w, p, radius, type, life, amount)`, drawn by the `STAIN` shader on land and sea. Types: 1 glass, 2 frost, 3 crater, 4 swirl, 5 heating target, 6 burnt, 7 shock ring. At most 12 on a planet. `uDoom` cracks a whole planet.
- **System view signs:** `sign(kind, w, p, seconds)`, drawn in `signs`.
- **Beams:** `prof(t, m)` returns [radius, opacity], `at(t)` moves the foot of the beam.
- **`iB.w` per instance:** 1 is normal, below 1 dims the lamps, 2 to 3 is frost.
- `mood` tints the sunlight for a while. `rays` are the steady titan beams. `far` now blends tile colours for the system view.
- Cost: the same as 12.3.1 in quiet play. During and just after a strike a frame took up to about 45% longer in the software renderer. Marks fade within a minute.
- `dev/photo/st.py` and `st3.py` photograph every strike, `film2.py` films them, `ms2.py` times them.

## New in 12.3: stage 4, planets, orbit and zoom

- **Rules changed in one place:** `makeWorld` in `sim.js` gives the two widest craters of a `craters` moon a ring of mountain tiles with three gaps, in war mode only. It draws no random numbers. Test: "moon craters have walls with gaps".
- **Ground:** `GROUND` in `view.js`, one shader body per world. `E` is the height above the zero level. `fb2` is the cheap noise; use it for anything soft. `shadeV` works out cloud shadows per ground point, `haze3` is the distance haze, `HEM` the light from the ground.
- **Speed:** `duo` joins the full and simple model in one geometry. The camera draws one range of it, shadows always the simple one. Small units switch at distance 62 (`reach`), big ones at 90. It costs about 130 MB more memory.
- `View.info` does not count shadows. `dev/photo/tru.py` counts everything sent to the card, `ms.py` times frames (compare two versions, the numbers alone mean nothing).
- Heaviest view: 676k triangles, was 1,404k. Base at normal zoom: 807k, was 1,107k.
- **Orbit:** `ALT` is 22 and shields sit at 31 (since 15.0). `transfers` draws the routes in the system view. Icons gather in `over`.
- **From stage 3:** missile ripple and casings in `fire`, broken buildings through `x.bad`, slow turning parts are codes 14 and 15, orbital turrets aim.
- Not done: river lines (noise made fake loops), heat shimmer over lava, water reflections of explosions, aircraft shadows on their own.
- Always let `s13.py`, `mp.py`, `el.py` and `soak.py` finish before pushing. 12.3.0 went out too slow because two of them were cut off.

## New in 12.2.0: stage 3, moving parts

- Only `models.js` and `view.js` changed.
- **Parts move in the shader** (`mover` in `models.js`), so they cost no draw calls. Every vertex carries `aP` = pivot x, y, z and a code. Set it while building with `q.mv(code, x, y, z)`; it applies until the next `mv`.
  - 1 turns to aim, 2 the same plus recoil (set by `gun`), 3 and 3.5 legs, 5 and 5.5 spider legs, 6 rotor, 7.r wheel of radius r, 8 track cleat, 9 fan, 12 rises with charge, 13 door.
- **Per instance:** `iA` = aim, step, recoil, stride (door for buildings). `iB` = charge, damage, distance rolled. Units: `pose8`. Buildings: `state`. `wrap` shares the heavy geometry data between batches.
- **Lamps that light with charge:** colour `lamp(f, hex)` turns on when charge passes f.
- **Deaths:** `corpses` in `dying`. Titans and Commanders topple in 2 s, aircraft fall in 0.9 s. Drawing only: the rules remove them at once.
- `col()` returns a shared colour. Never change it in place.
- Not done: shell casings, titan missiles one by one, special broken looks per building, moving parts on orbital ships.
- Large base: 79 draw calls; 659k / 475k / 288k triangles on High / Medium / Low. Heaviest test battle: 987k on High.
- **Pose sheet:** `dev/photo/pose.py walk aim heat`. `film.py` makes a clip, `soak.py` plays a match while drawing.

## New in 12.1.0: stage 2, silhouettes

- Nearly every remaining unit, ship and building in `models.js` was rebuilt so it can be told apart in solid black. Rules, saves and sync are the same.
- **Shape tools** above `BLD`: `loft` (tapered body), `plate`, `wing`, `fin`, `jet`, `wheel`, `rotor`, `rack` (missile box), `crane` (every Fabricator has one), `boat` (sea hull), `mast` (lattice), `dish`.
- **Simple versions:** `Models.low(kind, k, t)` builds with `lod` on: plain hulls, few sides, small parts skipped, 21% of the triangles. `farOut` in `view.js` swaps to them past `C.dist` 90 and back at 84.
- Large base: 79 draw calls; 647k triangles on High, 466k on Medium, 280k on Low (limit 300k).
- **Outline sheet:** `dev/photo/sil.py out.jpg black|color`. `ba.py` makes an old/new comparison.

## New in 12.0.0: stage 1 of the graphics overhaul

- Alex said the graphics, models and scale were "pretty bad" and sent four concept pictures: gunmetal mechs with blue or red armour, dense detail, smoke and explosions. The full six-stage plan is the third tab of the design doc, "Visual overhaul roadmap".
- Only `models.js` and `view.js` changed. Rules, saves and sync are the same.
- **Models:** `hull` cuts every edge and marks the cuts (attribute `e`), which `Parts.add` paints as worn metal. The surface shader is in `patch` (plates, vents, bolts, chips, grime; grain when roughness is over .7).
- **Effects:** `blast(p, n, k, w)` is the one explosion, k is its size. Shots are the `tr` cone. `puffTex` breaks up fire and smoke.
- **Limit:** a Goliath is 12.2 high and ships fly at `ALT` = 12, so raise `ALT` before titans grow again.
- **Photo tool:** `dev/photo/` stages scenes in the real game (`lib.py`, `a.py` for every unit, `b.py` for battles and strikes, `v.py` for a quick check).

## New in 11.2.0

- **Allied building:** `b.al = {player: [rate, drain]}` on a site, set in `crew`, paid in `flow` from each ally's own store. `assist` accepts an ally's unfinished site. The lead must be the owner's.
- **Overflow:** `t.ovM`, `t.ovE`, `t.ovR` hold what did not fit this tick. The end of `flow` shares it with allies who have room. `t.inA` is what arrived.
- **Idle helpers:** the first always joins; the second to fourth need `covered` or `mayJoin`.
- **Upgrades:** `advFab` also counts Orbital Fabricators.
- **Wrecks:** `scorch(w, p, r)` burns them under `SKYFALL` strikes and nukes.
- **Titans:** drawn at 1.8, `big: 4.4`.
- **Interface:** `threats()` feeds the rings on the system view, `overfull(b)` the over-stacking hint, `effi` eases the shown efficiency.
- **Fixed:** the build-area cache was keyed by map seed and could serve the wrong planet. It is now a WeakMap on `W.type`.

## Already in 11.1.0

- **Stuck units:** `rescue` (standing where it cannot stand), `headway` (no progress: squeeze past buildings after 3 s, give up after 9), `giveUp`. A ship ordered inland finishes at the shore.
- **Streaming:** `b.ug` (0 to 1) is an upgrade or a missile in progress, run by `flow`. `b.am` = missile ready. Commands `upg`, `arm`, `nuke`.
- **Dropship pickup:** `launch` gives units `ord.lf` (ship id) and `ord.by` (time limit).
- **Gravity well:** building `well`, shot `by: 'well'`, `S.wells`, `pullIn`.
- **Speed:** `repath(w)` drops path maps for one planet only. Each side thinks on its own step (`i * 5`).
- **Interface:** `squads` (Ctrl+number), `alarm` (Z), `halted` (lost lead), builder counts and blocked shots in `paint`.
- **Duplicate names:** a second `function x` silently replaces the first. It broke the game twice. A test now catches it.

## Already in 11.0.0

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
| `test/rules.test.js` | 162 rule tests, all passing |

Useful names in `sim.js`: `flow` (economy), `crew` (builders at work), `BRANCHOF`, `FAB`, `canStart`, `starter` (Tier 2 access), `ai`, `warcmd`, `brains` (computer and automatic units), `pull` and `LEVELS` (difficulty), `unit()`, `orb()`, `bld()` (adding content).

### Rules that must not be broken

- `sim.js` may only use its own `rnd()`. Never `Math.random()` or the clock.
- Every player action goes through `Sim.exec(team, command)`. State `S` stays plain JSON.
- Breaking either desyncs multiplayer.
- If the shape of saved state changes, raise the save number `v` in `ui.js` (now 19, checked in several places).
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
| `tighten.py`, `stuck.js`, `spike.js` | 11.1 in a browser; units that want to move and do not; longest rule steps |
| `gfx.py <game folder> ...` | Draw calls, triangles and frame cost, to compare two versions |
| `orb.js` | How much computer players use orbit |
| `late.py high`, `iso.py high` | Late battle: draw calls, triangles, time for each part of the picture |
| `mm.py 1366x768 n` | Pictures of every menu |
| `v14.py`, `st.py` | Clicks through the battle interface; stall and priority panels |
| `mp.py`, `el.py` | Two-player sync; desktop app start, save and load. `el.py` leaves Electron running, so close it before the next run |

## Known state

- **Match length, computer against computer, 11.2:** 15 to 31 minutes on one planet (18.8, 15.5, 31.3), 29 to 33 on separate planets. All six finished.
- **First Advanced Fabricator:** minutes 4 to 9. The spec aims for 6 to 10.
- **Difficulty, scripted player attacking on a shared planet, 11.2:** against Normal it won 1 of 4 (6 minutes), lost at 17 and 18, one undecided at 40. Against Hard it lost all 4 in 10 to 16.
- **Rules speed:** average as before. In a big battle steps over 12 ms fell from about 60 to 100 a match to 2 to 6.
- **Drawing speed:** the same late battle draws 2.2 to 3.4 times faster than 8.1, measured without a real graphics card.

### Never tested

- The Windows installer and auto-update on a real PC by me
- A real graphics card
- Multiplayer between two homes
- Whether a person finds it fun

### Known gaps

- Outposts and launch fuel are still paid at once, not streamed.
- The computer rarely uses some things: Cloud rigs, Motherships, Starforge.
- A Dropship stays behind after its units leave. It does not travel with them.
- No storage buildings, sea mines or deep-space radar, which PA has.

### Decisions still open

- If a campaign is ever added: does losing a battle end the run, or only cost ground?
- Tuning: how often the first big fight decides the match, now that wreckage can be reclaimed.

## Good first steps

1. Ask Alex how the manual control, menus and drags feel on his PC. The roadmap is finished, so agree on a new list with him.
2. Fix that before adding any more content. The game has plenty of units already; feel is what he keeps pointing at.
