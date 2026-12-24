# Worldsmith

A 3D strategy game on small round planets. Every match can generate a new star system, and there are three ways to win: war, science or peace. Grow a population, place districts where they work best, run colonies with their own stock and trade routes, fight with hundreds of units while fleets clash in orbit, capture regions, make and break alliances, and drop a moon on whoever is left.

![Worldsmith](build/screenshot.jpg)

## Download

Open the **[latest release](../../releases/latest)** and get:

- **Windows:** `Worldsmith-Setup-x.y.z.exe`
- **Linux:** `Worldsmith-x.y.z.AppImage` (make it executable, then run it)

Windows may show "Windows protected your PC" because the game is not signed. Click **More info**, then **Run anyway**. After that the game updates itself.

## Multiplayer

1. Everyone needs the same version. It is shown in the main menu.
2. The host opens **Multiplayer > Host**, clicks **Create invite code** and sends the code to one friend.
3. The friend opens **Multiplayer > Join**, pastes it, clicks **Create reply code** and sends that back.
4. The host pastes the reply code and clicks **Connect**. Repeat for each friend, up to three.

An invite code contains your internet address, so only send it to people you trust.

**It will not connect?** Some routers and most phone hotspots block direct connections. Install [Tailscale](https://tailscale.com) or a similar private network tool on both computers, join the same network, and make new codes.

## For developers

You need [Node.js](https://nodejs.org) 22 or newer.

```
npm install
npm start          run the game
npm test           check the rules
npm run balance    let the computer players fight and report who wins (slow)
npm run build      make an installer in dist/
```

| Where | What |
|---|---|
| `game/sim.js` | All rules: planets, buildings, units, technology, computer players |
| `game/net.js` | Multiplayer |
| `game/view.js`, `game/models.js` | 3D graphics |
| `game/ui.js`, `game/menu.js`, `game/style.css` | Controls, menus and looks |
| `electron/` | The desktop window and automatic updates |
| `test/` | Tests |

Two rules keep multiplayer working. `sim.js` must only use its own `rnd()`, never `Math.random()` or the clock. And every player action must go through `Sim.exec`.

Releasing a new version is explained in [SETUP.md](SETUP.md).
