// The only bridge between the game page and the computer. Nothing else is exposed.
const { contextBridge, ipcRenderer } = require('electron');
const version = (process.argv.find(a => a.startsWith('--ws-version=')) || '').split('=')[1] || '';
contextBridge.exposeInMainWorld('desktop', {
  version, quit: () => ipcRenderer.send('quit'), fullscreen: v => ipcRenderer.send('full', !!v), zoom: v => ipcRenderer.send('zoom', +v), logs: () => ipcRenderer.send('logs'), check: () => ipcRenderer.send('check'), install: () => ipcRenderer.send('install'),
  onUpdate: f => { ipcRenderer.on('update', (_, s) => f(s)); ipcRenderer.send('update-state'); }, onFull: f => ipcRenderer.on('full', (_, v) => f(v))
});
