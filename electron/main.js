const { app, BrowserWindow, Menu, ipcMain, shell, session } = require('electron');
const fs = require('fs'), path = require('path');

let win = null, updater = null, lastState = { state: 'idle' };
const logFile = () => path.join(app.getPath('userData'), 'worldsmith.log');
function log(...a) { const line = `${new Date().toISOString()} ${a.map(x => x && x.stack || String(x)).join(' ')}\n`; try { if (fs.existsSync(logFile()) && fs.statSync(logFile()).size > 1e6) fs.truncateSync(logFile()); fs.appendFileSync(logFile(), line); } catch {} if (!app.isPackaged || process.env.WS_TEST) process.stdout.write(line); }
process.on('uncaughtException', e => log('uncaught', e));

app.commandLine.appendSwitch('force_high_performance_gpu'); app.commandLine.appendSwitch('ignore-gpu-blocklist'); // always use the graphics card, even with an old driver
if (process.env.WS_USERDATA) app.setPath('userData', process.env.WS_USERDATA);
if (!process.env.WS_USERDATA && !app.requestSingleInstanceLock()) app.quit();
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });

function send(state) { lastState = state; if (win && !win.isDestroyed()) win.webContents.send('update', state); }
function setupUpdates() {
  if (!app.isPackaged && !process.env.WS_UPDATE_URL) return log('updates are off in development');
  updater = require('electron-updater').autoUpdater; updater.autoDownload = true; updater.autoInstallOnAppQuit = true; updater.logger = { info: m => log(m), warn: m => log('warn', m), error: m => log('error', m), debug() {} };
  if (process.env.WS_UPDATE_URL) { updater.forceDevUpdateConfig = true; updater.setFeedURL({ provider: 'generic', url: process.env.WS_UPDATE_URL }); }
  updater.on('checking-for-update', () => send({ state: 'checking' })); updater.on('update-not-available', () => send({ state: 'none' })); updater.on('update-available', i => send({ state: 'loading', version: i.version }));
  updater.on('download-progress', p => send({ state: 'loading', percent: p.percent })); updater.on('update-downloaded', i => send({ state: 'ready', version: i.version })); updater.on('error', e => { log('update', e); send({ state: 'error' }); });
  const check = () => updater.checkForUpdates().catch(e => log('update', e)); check(); setInterval(check, 4 * 3600 * 1000);
}

function create() {
  Menu.setApplicationMenu(null); session.defaultSession.setPermissionRequestHandler((_, p, ok) => ok(p === 'clipboard-sanitized-write' || p === 'fullscreen'));
  win = new BrowserWindow({ width: 1440, height: 860, minWidth: 900, minHeight: 600, backgroundColor: '#0b2a33', title: 'Worldsmith', icon: path.join(__dirname, '..', 'build', 'icon.png'), show: false,
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, sandbox: true, nodeIntegration: false, backgroundThrottling: false, additionalArguments: [`--ws-version=${app.getVersion()}`] } });
  win.once('ready-to-show', () => { win.maximize(); win.show(); });
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' })); win.webContents.on('will-navigate', e => e.preventDefault());
  win.webContents.on('before-input-event', (e, k) => { if (k.type !== 'keyDown') return; if (k.key === 'F11') win.setFullScreen(!win.isFullScreen()); if (k.key === 'F12' && !app.isPackaged) win.webContents.toggleDevTools(); });
  win.webContents.on('console-message', (e, level, msg) => { const l = e.level ?? level, m = e.message ?? msg; if (l === 'error' || l === 3) log('page', m); }); win.webContents.on('render-process-gone', (_, d) => log('renderer', d.reason));
  for (const [ev, v] of [['enter-full-screen', true], ['leave-full-screen', false]]) win.on(ev, () => win.webContents.send('full', v));
  win.on('closed', () => { win = null; }); win.loadFile(path.join(__dirname, '..', 'game', 'index.html'));
}
ipcMain.on('quit', () => app.quit()); ipcMain.on('full', (_, v) => win && win.setFullScreen(!!v)); ipcMain.on('zoom', (_, v) => win && win.webContents.setZoomFactor(Math.max(.6, Math.min(1.6, +v || 1)))); ipcMain.on('logs', () => shell.openPath(app.getPath('userData')));
ipcMain.on('update-state', () => send(lastState)); ipcMain.on('check', () => updater ? lastState.state === 'ready' ? send(lastState) : updater.checkForUpdates().catch(() => {}) : send({ state: 'none' })); ipcMain.on('install', () => updater && updater.quitAndInstall(false, true));
app.whenReady().then(() => { create(); setupUpdates(); if (process.env.WS_TEST && !app.isPackaged) require(path.resolve(process.env.WS_TEST))(win, app, log); });
app.on('window-all-closed', () => app.quit());
