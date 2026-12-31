# Worldsmith

A 3D real-time strategy game about total war between planets. Drop from orbit with nothing but a Commander, build up with Fabricators, protect that Commander, because losing it ends your war, and lead hundreds of units that can think for themselves on patrols you draw, on land, at sea, in the air and in orbit. Every world has its own ground, ore and weather, and moves on a real orbit, so distance matters until you link your planets with warp gates. Capture cities, design your own Commander, raise planetary shields, launch ships into orbit and fly them where you want, and end it with nukes, the Sunlance or a falling moon. Play against the computer or up to three friends.

![Worldsmith](build/screenshot.jpg)

## Download

Open the **[latest release](../../releases/latest)** and get:

- **Windows:** `Worldsmith-Setup-x.y.z.exe`
- **Linux:** `Worldsmith-x.y.z.AppImage` (make it executable, then run it)

Windows may show "Windows protected your PC" because the game is not signed. Click **More info**, then **Run anyway**. After that the game updates itself.

## Multiplayer

1. Everyone needs the same version. It is shown in the main menu.
2. The host opens **Multiplayer > Host** and sends the short room code, for example `ABCD-EF23`, to everyone. One code works for all.
3. Friends open **Multiplayer > Join** and type it in.

**Somebody dropped out?** The match waits half a minute, then the computer plays for them. Their game tries to get back in by itself. They can also press **Rejoin** on the Multiplayer page, today or days later. The host finds the code again under **Escape > Players**, and can give a side the computer plays to somebody new.

**The host has to leave?** The match is saved on the host's computer. **Multiplayer > Host again** opens it under the same room code, and everyone gets their own side back.

The room code works through free public message services (EMQX, HiveMQ and Mosquitto). They only pass on the connection details, encrypted with the code. The match itself runs directly between your computers. If the services are down or blocked, open **Use a long invite code** in the lobby and swap two codes in any chat app instead. A long code contains your internet address, so only send it to people you trust.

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
| `game/sim.js` | All rules: planets, buildings, units, orders and patrols, sight, balance table, titans, computer players. The end of the file holds the replay recorder |
| `game/net.js` | Multiplayer |
| `game/campaign.js` | Conquest: the galaxy, its rivals and the technology |
| `game/saga.js` | Campaign: the system that remembers, its turns and its rivals |
| `game/view.js`, `game/models.js` | 3D graphics |
| `game/ui.js`, `game/menu.js`, `game/style.css` | Controls, menus and looks |
| `electron/` | The desktop window and automatic updates |
| `test/` | Tests |

Two rules keep multiplayer working. `sim.js` must only use its own `rnd()`, never `Math.random()` or the clock. And every player action must go through `Sim.exec`.

Releasing a new version is explained in [SETUP.md](SETUP.md).
