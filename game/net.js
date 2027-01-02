/* Multiplayer. Players connect directly to the host (WebRTC). The host sends every player the same numbered list of
   commands, and each computer runs the same simulation. A regular fingerprint check repairs any player that drifts.
   A room code brings players together: their connection details travel, encrypted with the code, over free public message relays. The match itself never does.
   The same room stays open during the match, so whoever drops out can come back into their old seat and is sent the match as it stands. */
const Net = (() => {
  const ICE = [{ urls: ['stun:stun.l.google.com:19302', 'stun:stun.cloudflare.com:3478'] }], STEP = .05;
  let role = 'solo', me = 0, links = [], queue = [], turns = [], acc = 0, marks = new Map(), lost = 0, on = {}, up = null, heard = 0, held = false, running = false, seats = [], room = null, knock = null;
  const available = typeof RTCPeerConnection !== 'undefined' && (!!self.desktop || location.protocol === 'file:' || /^(localhost|127\.0\.0\.1)$/.test(location.hostname));
  // ---- invite codes: the connection details, squeezed into text you can paste in a chat
  const b64 = u => { let s = ''; for (const b of u) s += String.fromCharCode(b); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }, un64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const pipe = async (u, t) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(t)).arrayBuffer());
  const pack = async o => 'WS-' + b64(await pipe(new TextEncoder().encode(JSON.stringify(o)), new CompressionStream('deflate-raw')));
  async function unpack(s, type) { let o; try { s = String(s).replace(/\s+/g, ''); if (!s.startsWith('WS-') || s.length > 20000) throw 0; o = JSON.parse(new TextDecoder().decode(await pipe(un64(s.slice(3)), new DecompressionStream('deflate-raw')))); } catch { throw new Error('That code is not complete. Copy all of it and try again.'); } if (o.t !== type) throw new Error(type === 'offer' ? 'That is a reply code. You need the invite code from the host.' : 'That is an invite code. You need the reply code from your friend.'); return o; }
  const id = () => { let p = ''; try { p = localStorage.getItem('ws-pid') || ''; if (!/^[0-9a-f]{24}$/.test(p)) localStorage.setItem('ws-pid', p = rnd(12)); } catch { p = id.p ||= rnd(12); } return p; }, rnd = n => [...crypto.getRandomValues(new Uint8Array(n))].map(b => b.toString(16).padStart(2, '0')).join('');
  // ---- room codes. Eight letters and digits that cannot be mistaken for each other
  const AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', newCode = () => [...crypto.getRandomValues(new Uint8Array(8))].map(b => AB[b & 31]).join('').replace(/(.{4})/, '$1-'), clean = s => { s = String(s).toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/[O0]/g, 'Q').replace(/[I1]/g, 'L'); return s.length === 8 && [...s].every(c => AB.includes(c)) ? s.slice(0, 4) + '-' + s.slice(4) : ''; };
  const RELAYS = ['wss://broker.emqx.io:8084/mqtt', 'wss://broker.hivemq.com:8884/mqtt', 'wss://test.mosquitto.org:8081/mqtt'], relays = () => { try { const l = localStorage.getItem('ws-relay'); if (l) return l.split(/[ ,]+/).filter(u => /^wss?:/.test(u)); } catch { } return RELAYS; };
  const enc = s => new TextEncoder().encode(s), dec = u => new TextDecoder().decode(u);
  // the topic and the key both come from the code, so a relay sees neither the code nor what is said
  async function secret(code) { const k = await crypto.subtle.importKey('raw', enc(code), 'PBKDF2', false, ['deriveBits']), b = new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: enc('worldsmith-room-1'), iterations: 150000 }, k, 384)); return { topic: 'wsmith/' + [...b.slice(0, 16)].map(x => x.toString(16).padStart(2, '0')).join(''), key: await crypto.subtle.importKey('raw', b.slice(16), 'AES-GCM', false, ['encrypt', 'decrypt']) }; }
  // the little of MQTT 3.1.1 that is needed: connect, subscribe, publish, stay alive. All relays are used at once, and whichever answers will do
  function relay(sec, sub, got, state) {
    const socks = new Map(), seen = new Set(); let over = false; const str = s => { const b = enc(s); return [b.length >> 8, b.length & 255, ...b]; }, pkt = (h, body) => { const n = []; let l = body.length; do { let b = l & 127; l >>= 7; if (l) b |= 128; n.push(b); } while (l); return new Uint8Array([h, ...n, ...body]); }, up = () => [...socks.values()].filter(s => s.ok), tell = () => state && state(up().length > 0);
    const dial = (url, wait) => { if (over) return; let ws; try { ws = new WebSocket(url, 'mqtt'); } catch { return; } ws.binaryType = 'arraybuffer'; const s = { ws, ok: false, buf: new Uint8Array(0) }; socks.set(url, s);
      ws.onopen = () => ws.send(pkt(0x10, [...str('MQTT'), 4, 2, 0, 50, ...str('ws' + rnd(8))])); const end = () => { if (socks.get(url) !== s) return; clearInterval(s.beat); socks.delete(url); tell(); if (!over) setTimeout(() => dial(url, Math.min(30000, wait * 2)), wait); }; ws.onclose = end; ws.onerror = () => { try { ws.close(); } catch { } };
      ws.onmessage = async e => { const a = new Uint8Array(e.data), b = new Uint8Array(s.buf.length + a.length); if (b.length > 2e5) return ws.close(); b.set(s.buf); b.set(a, s.buf.length); let i = 0; while (b.length - i >= 2) { let l = 0, m = 1, j = i + 1, c; do { if (j >= b.length) { l = -1; break; } c = b[j++]; l += (c & 127) * m; m *= 128; } while (c & 128); if (l < 0 || b.length < j + l) break; const h = b[i] >> 4, q = b.slice(j, j + l); i = j + l;
        if (h === 2) { if (q[1]) return ws.close(); ws.send(pkt(0x82, [0, 1, ...str(sub), 0])); s.beat = setInterval(() => ws.readyState === 1 && ws.send(new Uint8Array([0xC0, 0])), 25000); } else if (h === 9) { s.ok = true; wait = 2000; tell(); s.first && s.first(); } else if (h === 3) { const t = (q[0] << 8) + q[1], p = q.slice(2 + t); open(p); } } s.buf = b.slice(i); }; };
    const open = async p => { let o; try { o = JSON.parse(dec(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: p.slice(0, 12) }, sec.key, p.slice(12)))); } catch { return; } if (over || !o || seen.has(o.i)) return; seen.add(o.i); if (seen.size > 500) seen.delete(seen.values().next().value); got(o); };
    relays().forEach(u => dial(u, 2000));
    return { async send(to, o) { const iv = crypto.getRandomValues(new Uint8Array(12)), c = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, sec.key, enc(JSON.stringify({ ...o, i: rnd(6), at: Date.now() })))), m = pkt(0x30, [...str(to), ...iv, ...c]); for (const s of up()) try { s.ws.send(m); } catch { } }, get ok() { return up().length > 0; }, close() { over = true; for (const s of socks.values()) { clearInterval(s.beat); try { s.ws.close(); } catch { } } socks.clear(); } };
  }
  const gathered = pc => new Promise(ok => { if (pc.iceGatheringState === 'complete') return ok(); const t = setTimeout(ok, 5000); pc.addEventListener('icegatheringstatechange', () => { if (pc.iceGatheringState === 'complete') { clearTimeout(t); ok(); } }); });

  function wire(link, big) { // splits big messages, because data channels limit their size. Order is kept, also while something large is being packed
    const ch = link.ch; let part = '', out = [], busy = false, inn = [], open = false; const raw = s => { if (ch.readyState !== 'open') return; try { if (s.length < 15000) return ch.send('=' + s); for (let i = 0; i < s.length; i += 15000) ch.send((i + 15000 >= s.length ? '!' : '+') + s.slice(i, i + 15000)); } catch { link.close(); } };
    const pump = async () => { if (busy) return; busy = true; while (out.length) { let x = out.shift(); if (typeof x !== 'string') try { x = await x; } catch { continue; } raw(x); } busy = false; };
    link.send = o => { if (ch.readyState !== 'open') return; const s = JSON.stringify(o); if (!busy && !out.length) return raw(s); out.push(s); pump(); }; link.big = o => { if (ch.readyState !== 'open') return; out.push(pipe(enc(JSON.stringify(o)), new CompressionStream('deflate-raw')).then(u => JSON.stringify({ k: 'z', d: b64(u) }))); pump(); };
    const take = async () => { if (open) return; open = true; while (inn.length) { let o = inn.shift(); if (o.k === 'z') try { o = JSON.parse(dec(await pipe(un64(o.d), new DecompressionStream('deflate-raw')))); } catch { continue; } if (link.got) link.got(o); } open = false; };
    ch.onmessage = e => { const d = String(e.data), h = d[0]; let s = d.slice(1); if (h !== '=') { part += s; if (part.length > (big ? 4e7 : 2e5)) return link.close(); if (h === '+') return; s = part; part = ''; } let o; try { o = JSON.parse(s); } catch { return; } if (!o || typeof o !== 'object' || o.k === 'z' && !big) return; if (open || inn.length || o.k === 'z') { inn.push(o); take(); } else if (link.got) link.got(o); };
    const end = () => { if (!link.dead) { link.dead = true; link.gone && link.gone(); } }; ch.onclose = end; let gone; link.pc.onconnectionstatechange = () => { const c = link.pc.connectionState; clearTimeout(gone); if (/failed|closed/.test(c)) end(); else if (c === 'disconnected') gone = setTimeout(end, 8000); }; link.close = () => { try { ch.close(); link.pc.close(); } catch {} end(); };
  }
  // ---- host
  function host(h, code) { reset(); role = 'host'; on = h; openRoom(code || newCode()); }
  async function peer() {
    const pc = new RTCPeerConnection({ iceServers: ICE }), link = { pc, ch: pc.createDataChannel('game', { ordered: true }), name: '', team: -1, ready: false }; wire(link); links.push(link);
    link.ch.onopen = () => {}; link.got = m => fromGuest(link, m); link.gone = () => { links = links.filter(l => l !== link); if (link.playing && link.team > 0 && running && role === 'host') { const s = seats[link.team]; if (s) s.here = false; if (link.bye || !on.dropped) give(link.team); else on.dropped(link.team, link.name); } on.left && on.left(link); };
    await pc.setLocalDescription(await pc.createOffer()); await gathered(pc);
    return { link, sdp: pc.localDescription.sdp, async take(sdp) { if (pc.signalingState !== 'have-local-offer') throw new Error('This invite was already used. Make a new one.'); await pc.setRemoteDescription({ type: 'answer', sdp }); } };
  }
  async function invite() { const p = await peer(); return { code: await pack({ t: 'offer', sdp: p.sdp }), link: p.link, async accept(code) { await p.take((await unpack(code, 'answer')).sdp); } }; }
  // the room answers everyone who knocks with an offer of their own
  async function openRoom(code) {
    const me1 = room = { code, ok: false, close() { } }, pend = new Map(); let sec; try { sec = await secret(code); } catch { return; } if (room !== me1) return;
    const r = relay(sec, sec.topic + '/h', async m => { if (role !== 'host' || typeof m.g !== 'string' || !/^[0-9a-f]{16}$/.test(m.g)) return; const to = sec.topic + '/' + m.g, p = pend.get(m.g);
      if (m.k === 'knock') { if (m.v !== on.version) return r.send(to, { k: 'no', why: verText(m.v) }); if (p) { if (p.sdp) r.send(to, { k: 'offer', sdp: p.sdp }); return; } if (pend.size >= 6) return; const q = {}; pend.set(m.g, q); setTimeout(() => { pend.delete(m.g); if (q.link && !q.link.ready) q.link.close(); }, 40000); try { Object.assign(q, await peer()); r.send(to, { k: 'offer', sdp: q.sdp }); } catch { pend.delete(m.g); } }
      else if (m.k === 'ans' && p && p.take && !p.used) { p.used = true; try { await p.take(String(m.sdp)); } catch { pend.delete(m.g); } } }, ok => { me1.ok = ok; on.room && on.room(me1); });
    me1.close = () => r.close();
  }
  const verText = v => `The host has version ${on.version} and you have ${String(v).slice(0, 12)}. Both of you need the same version.`;
  // the computer takes a seat over. The seat keeps its owner, who can come back at any time
  function give(T) { if (Sim.S && Sim.S.T[T] && Sim.S.T[T].human) queue.push([T, { a: 'leave' }]); }
  // somebody sits down in a running match: everyone learns it in the same step, then the newcomer gets the match as it stands
  function admit(l, T) {
    const t = Sim.S && Sim.S.T[T]; if (!l || l.dead || !running || T < 1 || !t || t.dead) return false; for (const o of links) if (o !== l && o.team === T) { o.team = -1; o.playing = false; o.close(); }
    const c = queue.splice(0).filter(q => !(q[0] === T && q[1].a === 'leave')); if (!t.human) c.push([T, { a: 'back', name: l.name }]); if (c.length) { all({ k: 't', c, x: 1 }, l); run(c); } seats[T] = { pid: l.pid, name: l.name, here: true }; l.want = false; l.team = T; l.playing = true; l.big({ k: 'resume', s: Sim.S, you: T, fog: on.fog ? on.fog() : true, room: room && room.code, held }); on.back && on.back(T, l.name); return true;
  }
  const deny = l => { l.send({ k: 'no', why: 'The host did not let you in.' }); setTimeout(() => l.close(), 600); };
  function fromGuest(l, m) {
    if (m.k === 'hi') { if (m.v !== on.version) { l.send({ k: 'no', why: `The host has version ${on.version} and you have ${String(m.v).slice(0, 12)}. Both of you need the same version.` }); return setTimeout(() => l.close(), 600); } if (l.ready) return; l.pid = /^[0-9a-f]{24}$/.test(m.pid) ? m.pid : ''; l.name = String(m.name || 'Friend').slice(0, 18); l.doc = Sim.DOCTRINES[m.doc] ? m.doc : 'industry'; l.look = Sim.outfit(m.look); l.col = Number.isInteger(m.col) ? m.col : undefined; l.brief = Sim.brief(m.brief); l.ready = true; if (!running) return void (on.joined && on.joined(l)); const T = l.pid ? seats.findIndex((s, i) => i && s && s.pid === l.pid) : -1; if (T > 0 && Sim.S && !Sim.S.T[T].dead) admit(l, T); else if (T > 0) { l.send({ k: 'no', why: 'Your side has already been defeated in this match.' }); setTimeout(() => l.close(), 600); } else { l.want = true; l.send({ k: 'wait' }); on.wants && on.wants(l); } }
    else if (m.k === 'bye') { l.bye = true; l.close(); }
    else if (m.k === 'w' && l.ready && !l.playing && m.o && typeof m.o === 'object') on.war && on.war(l, m.o); // a move on the campaign map
    else if (m.k === 'c' && l.playing && m.c && m.c.a !== 'back') { if (l.n === undefined || S() !== l.s) { l.s = S(); l.n = 0; } if (l.n++ < 60) queue.push([l.team, m.c]); }
    else if (m.k === 'h' && l.playing) { const h = marks.get(m.n); if (h !== undefined && h !== m.h) { lost++; l.big({ k: 's', s: Sim.S }); } }
    else if (m.k === 'ping') { if (performance.now() - (l.pt || 0) < 300) return; l.pt = performance.now(); const o = { k: 'ping', from: l.team, w: m.w | 0, p: m.p }; all(o); on.ping && on.ping(o.from, o.w, o.p); }
    else if (m.k === 'say') { const t = String(m.t || '').slice(0, 160); all({ k: 'say', from: l.team, t }); on.chat && on.chat(l.team, t); }
  }
  const S = () => Sim.S ? Math.floor(Sim.S.t) : 0, all = (o, but) => { for (const l of links) if (l.ready && (l.playing || !running) && l !== but) l.send(o); };
  function begin(cfg, order) { queue = []; marks.clear(); acc = 0; me = 0; held = false; running = true; seats = order.map((l, i) => i ? l ? { pid: l.pid, name: l.name, here: true } : null : { pid: id(), name: on.name, here: true }); links = links.filter(l => { if (order.includes(l)) return true; l.close(); return false; }); links.forEach(l => { l.team = order.indexOf(l); l.playing = true; l.send({ k: 'go', cfg, you: l.team, room: room && room.code }); }); }
  // go on with a match that was saved: the seats are known, and their owners knock at the same room
  function restore(o) { running = true; queue = []; marks.clear(); acc = 0; me = 0; held = true; seats = o.seats.map((s, i) => s && { pid: s.pid, name: s.name, here: !i }); }
  // ---- guest
  const hello = () => ({ k: 'hi', name: on.name, doc: on.doc, look: on.look, col: on.col, brief: on.brief, v: on.version, pid: id() });
  async function answer(sdp, failed) {
    const pc = new RTCPeerConnection({ iceServers: ICE }), u = up = { pc }; pc.ondatachannel = e => { u.ch = e.channel; wire(u, true); u.got = m => up === u && fromHost(m); u.gone = () => { if (up === u && role === 'guest') on.hostGone && on.hostGone(!!u.bye); }; const hi = () => { hush(); heard = performance.now(); u.send(hello()); }; u.ch.readyState === 'open' ? hi() : u.ch.onopen = hi; }; pc.addEventListener('connectionstatechange', () => { if (pc.connectionState === 'failed' && !u.ch) failed(); });
    await pc.setRemoteDescription({ type: 'offer', sdp }); await pc.setLocalDescription(await pc.createAnswer()); await gathered(pc); return pc.localDescription.sdp;
  }
  async function join(code, h) { const o = await unpack(code, 'offer'); reset(); role = 'guest'; on = h; return pack({ t: 'answer', sdp: await answer(o.sdp, () => on.failed && on.failed()) }); }
  const hush = () => { if (knock) { clearInterval(knock.beat); if (knock.r) knock.r.close(); knock = null; } };
  // knock at a room until somebody opens. The match on this side stays as it is, so this also brings back a lost connection
  async function enterRoom(code, h) {
    code = clean(code); if (!code) throw new Error('A room code has eight letters and digits, like ABCD-EF23.'); if (h) { reset(); role = 'guest'; on = h; } hush(); if (up && up.pc) { const u = up; up = null; try { u.pc.close(); } catch { } }
    const k = knock = { code }; let sec = await secret(code); if (knock !== k) return; let g = rnd(8), busy = 0; const say = s => { if (knock === k && k.s !== s) { k.s = s; on.knock && on.knock(s); } };
    const start = () => { k.r = relay(sec, sec.topic + '/' + g, async m => { if (knock !== k) return; if (m.k === 'no') { hush(); return on.refused && on.refused(String(m.why).slice(0, 200)); } if (m.k !== 'offer' || busy) return; busy = performance.now(); say('found'); try { const a = await answer(String(m.sdp), () => { }); if (knock === k) k.r.send(sec.topic + '/h', { k: 'ans', g, sdp: a }); } catch { busy = 0; } }, ok => { if (ok && !busy) { say('knocking'); tap(); } else if (!ok && !busy) say('offline'); }); }, tap = () => k.r && k.r.send(sec.topic + '/h', { k: 'knock', g, v: on.version });
    say('dialling'); start(); let n = 0; k.beat = setInterval(() => { if (knock !== k) return; if (busy) { if (performance.now() - busy > 20000) { busy = 0; g = rnd(8); k.r.close(); if (++n > 1) say('blocked'); start(); } } else tap(); }, 3000);
  }
  let code1 = '';
  function fromHost(m) { heard = performance.now(); if (m.k === 't' || m.k === 's') { if (turns.length < 40000) turns.push(m); } else if (m.k === 'resume') { turns = []; acc = 0; me = m.you | 0; held = !!m.held; code1 = m.room || code1; on.resume && on.resume(m); } else if (m.k === 'bye') { if (up) up.bye = true; } else if (m.k === 'wait') on.knock && on.knock('asking'); else if (m.k === 'go') { code1 = m.room || code1; turns = []; acc = 0; me = m.you | 0; held = false; on.start && on.start(m.cfg, me); } else if (m.k === 'p') { held = !!m.v; on.held && on.held(held); } else if (m.k === 'war') on.war && on.war(m); else if (m.k === 'lobby') on.lobby && on.lobby(m); else if (m.k === 'no') on.refused && on.refused(String(m.why).slice(0, 200)); else if (m.k === 'ping') on.ping && on.ping(m.from | 0, m.w | 0, m.p); else if (m.k === 'say') on.chat && on.chat(m.from | 0, String(m.t).slice(0, 160)); }

  // ---- running the match
  const run = list => { for (const [T, c] of list || []) { const e = Sim.exec(T, c); if (e && T === me && on.err) on.err(e); } };
  function send(c) { if (role === 'solo') { const e = Sim.exec(me, c); if (e && on.err) on.err(e); return e; } if (role === 'host') queue.push([0, c]); else up && up.send && up.send({ k: 'c', c }); }
  function update(dt, speed, paused) {
    if (role === 'solo') { if (paused) return; acc += dt * speed; let n = 0; while (acc >= STEP && n++ < 8) { Sim.step(STEP); acc -= STEP; } if (n > 8) acc = 0; return; }
    if (role === 'host') { if (paused) { if (queue.length) { const c = queue.splice(0); all({ k: 't', c, x: 1 }); run(c); } return; } acc += dt * speed; let n = 0; while (acc >= STEP && n++ < 8) { const c = queue.splice(0); all(c.length ? { k: 't', c } : { k: 't' }); run(c); Sim.step(STEP); acc -= STEP; if (Sim.S.n % 100 === 0) { marks.set(Sim.S.n, Sim.hash()); if (marks.size > 60) marks.delete(marks.keys().next().value); } } if (n > 8) acc = 0; return; }
    // guests play turns as they arrive, a little faster when they have fallen behind
    if (!held && !turns.length && performance.now() - heard > 12000 && up && up.ch && !up.dead && up.gone) { up.dead = true; up.gone(); return; }
    const b = turns.length; acc = Math.min(acc + dt * speed * (b > 60 ? 8 : b > 12 ? 2 : b > 5 ? 1.15 : 1), .5); while (acc >= STEP && turns.length) { const t = turns.shift(); if (t.k === 's') { Sim.load(t.s); on.resync && on.resync(); continue; } run(t.c); if (t.x) continue; Sim.step(STEP); acc -= STEP; if (Sim.S.n % 100 === 0) up.send({ k: 'h', n: Sim.S.n, h: Sim.hash() }); } if (!turns.length) acc = Math.min(acc, STEP);
  }
  // a battle of a campaign is over: everybody stays connected and goes back to the map
  function rest() { running = false; queue = []; turns = []; acc = 0; held = false; seats = []; marks.clear(); for (const l of links) { l.playing = false; l.want = false; l.team = -1; } }
  // say goodbye first, so that nobody waits for you
  function bye() { if (role === 'host') all({ k: 'bye' }); else if (up && up.send) up.send({ k: 'bye' }); }
  function solo(team = 0) { bye(); const l = links, u = up; hush(); if (room) room.close(); room = null; running = false; seats = []; role = 'solo'; me = team; links = []; up = null; queue = []; turns = []; acc = 0; l.forEach(x => { x.gone = null; }); setTimeout(() => { l.forEach(x => x.close && x.close()); if (u) { u.gone = null; u.close ? u.close() : u.pc.close(); } }, 120); if (u) u.gone = null; }
  const reset = () => { solo(0); lost = 0; marks.clear(); heard = performance.now(); };
  return { rest, war: o => up && up.send && up.send({ k: 'w', o }), available, host, invite, join, enterRoom, admit, deny, give, restore, bye, clean, hush, get seats() { return seats; }, get room() { return room; }, get lastRoom() { return code1; }, get wanting() { return links.filter(l => l.want && !l.dead); }, get running() { return running; }, begin, send, update, solo, pause(v) { held = v; all({ k: 'p', v }); }, lobby: o => links.forEach(l => l.ready && l.send({ k: 'lobby', ...o, you: l.name })), ping(w, p) { if (role === 'guest') up && up.send && up.send({ k: 'ping', w, p }); else { if (role === 'host') all({ k: 'ping', from: 0, w, p }); on.ping && on.ping(me, w, p); } }, chat(t) { t = t.slice(0, 160); if (role === 'host') { all({ k: 'say', from: 0, t }); on.chat && on.chat(0, t); } else if (up && up.send) up.send({ k: 'say', t }); }, set on(h) { on = { ...on, ...h }; }, get role() { return role; }, get me() { return me; }, set me(v) { me = v; }, get links() { return links; }, get held() { return held; }, get silent() { return role === 'guest' && !held && performance.now() - heard > 3000; }, get repairs() { return lost; } };
})();
