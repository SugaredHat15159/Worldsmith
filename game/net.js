/* Multiplayer. Players connect directly to the host (WebRTC). The host sends every player the same numbered list of
   commands, and each computer runs the same simulation. A regular fingerprint check repairs any player that drifts. */
const Net = (() => {
  const ICE = [{ urls: ['stun:stun.l.google.com:19302', 'stun:stun.cloudflare.com:3478'] }], STEP = .05;
  let role = 'solo', me = 0, links = [], queue = [], turns = [], acc = 0, marks = new Map(), lost = 0, on = {}, up = null, heard = 0, held = false;
  const available = typeof RTCPeerConnection !== 'undefined' && (!!self.desktop || location.protocol === 'file:' || /^(localhost|127\.0\.0\.1)$/.test(location.hostname));
  // ---- invite codes: the connection details, squeezed into text you can paste in a chat
  const b64 = u => { let s = ''; for (const b of u) s += String.fromCharCode(b); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }, un64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const pipe = async (u, t) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(t)).arrayBuffer());
  const pack = async o => 'WS-' + b64(await pipe(new TextEncoder().encode(JSON.stringify(o)), new CompressionStream('deflate-raw')));
  async function unpack(s, type) { let o; try { s = String(s).replace(/\s+/g, ''); if (!s.startsWith('WS-') || s.length > 20000) throw 0; o = JSON.parse(new TextDecoder().decode(await pipe(un64(s.slice(3)), new DecompressionStream('deflate-raw')))); } catch { throw new Error('That code is not complete. Copy all of it and try again.'); } if (o.t !== type) throw new Error(type === 'offer' ? 'That is a reply code. You need the invite code from the host.' : 'That is an invite code. You need the reply code from your friend.'); return o; }
  const gathered = pc => new Promise(ok => { if (pc.iceGatheringState === 'complete') return ok(); const t = setTimeout(ok, 5000); pc.addEventListener('icegatheringstatechange', () => { if (pc.iceGatheringState === 'complete') { clearTimeout(t); ok(); } }); });

  function wire(link) { // splits big messages, because data channels limit their size
    const ch = link.ch; let part = ''; link.send = o => { if (ch.readyState !== 'open') return; const s = JSON.stringify(o); if (s.length < 15000) return ch.send('=' + s); for (let i = 0; i < s.length; i += 15000) ch.send((i + 15000 >= s.length ? '!' : '+') + s.slice(i, i + 15000)); };
    ch.onmessage = e => { const d = String(e.data), h = d[0]; let s = d.slice(1); if (h !== '=') { part += s; if (part.length > 8e6) return link.close(); if (h === '+') return; s = part; part = ''; } let o; try { o = JSON.parse(s); } catch { return; } link.got && link.got(o); };
    const end = () => { if (!link.dead) { link.dead = true; link.gone && link.gone(); } }; ch.onclose = end; let gone; link.pc.onconnectionstatechange = () => { const c = link.pc.connectionState; clearTimeout(gone); if (/failed|closed/.test(c)) end(); else if (c === 'disconnected') gone = setTimeout(end, 8000); }; link.close = () => { try { ch.close(); link.pc.close(); } catch {} end(); };
  }
  // ---- host
  function host(h) { reset(); role = 'host'; on = h; }
  async function invite() {
    const pc = new RTCPeerConnection({ iceServers: ICE }), link = { pc, ch: pc.createDataChannel('game', { ordered: true }), name: '', team: -1, ready: false }; wire(link); links.push(link);
    link.ch.onopen = () => {}; link.got = m => fromGuest(link, m); link.gone = () => { links = links.filter(l => l !== link); if (link.team > 0 && Sim.S && role === 'host' && link.playing) queue.push([link.team, { a: 'leave' }]); on.left && on.left(link); };
    await pc.setLocalDescription(await pc.createOffer()); await gathered(pc);
    return { code: await pack({ t: 'offer', sdp: pc.localDescription.sdp }), link, async accept(code) { const o = await unpack(code, 'answer'); if (pc.signalingState !== 'have-local-offer') throw new Error('This invite was already used. Make a new one.'); await pc.setRemoteDescription({ type: 'answer', sdp: o.sdp }); } };
  }
  function fromGuest(l, m) {
    if (m.k === 'hi') { if (m.v !== on.version) { l.send({ k: 'no', why: `The host has version ${on.version} and you have ${String(m.v).slice(0, 12)}. Both of you need the same version.` }); return setTimeout(() => l.close(), 600); } l.name = String(m.name || 'Friend').slice(0, 18); l.doc = Sim.DOCTRINES[m.doc] ? m.doc : 'industry'; l.look = Sim.outfit(m.look); l.col = Number.isInteger(m.col) ? m.col : undefined; l.brief = Sim.brief(m.brief); l.ready = true; on.joined && on.joined(l); }
    else if (m.k === 'c' && l.playing) { if (l.n === undefined || S() !== l.s) { l.s = S(); l.n = 0; } if (l.n++ < 60) queue.push([l.team, m.c]); }
    else if (m.k === 'h' && l.playing) { const h = marks.get(m.n); if (h !== undefined && h !== m.h) { lost++; l.send({ k: 's', s: Sim.S }); } }
    else if (m.k === 'ping') { if (performance.now() - (l.pt || 0) < 300) return; l.pt = performance.now(); const o = { k: 'ping', from: l.team, w: m.w | 0, p: m.p }; all(o); on.ping && on.ping(o.from, o.w, o.p); }
    else if (m.k === 'say') { const t = String(m.t || '').slice(0, 160); all({ k: 'say', from: l.team, t }); on.chat && on.chat(l.team, t); }
  }
  const S = () => Sim.S ? Math.floor(Sim.S.t) : 0, all = (o, but) => { for (const l of links) if (l.ready && l !== but) l.send(o); };
  function begin(cfg, order) { queue = []; marks.clear(); acc = 0; me = 0; held = false; links = links.filter(l => { if (order.includes(l)) return true; l.close(); return false; }); links.forEach(l => { l.team = order.indexOf(l); l.playing = true; l.send({ k: 'go', cfg, you: l.team }); }); }
  // ---- guest
  async function join(code, h) {
    const o = await unpack(code, 'offer'); reset(); role = 'guest'; on = h; const pc = new RTCPeerConnection({ iceServers: ICE }); up = { pc };
    pc.ondatachannel = e => { up.ch = e.channel; wire(up); up.got = fromHost; up.gone = () => { const was = role; if (was === 'guest') on.hostGone && on.hostGone(); }; const hi = () => up.send({ k: 'hi', name: on.name, doc: on.doc, look: on.look, col: on.col, brief: on.brief, v: on.version }); up.ch.readyState === 'open' ? hi() : up.ch.onopen = hi; }; pc.addEventListener('connectionstatechange', () => { if (pc.connectionState === 'failed' && !up.ch) on.failed && on.failed(); });
    await pc.setRemoteDescription({ type: 'offer', sdp: o.sdp }); await pc.setLocalDescription(await pc.createAnswer()); await gathered(pc); return pack({ t: 'answer', sdp: pc.localDescription.sdp });
  }
  function fromHost(m) { heard = performance.now(); if (m.k === 't' || m.k === 's') { if (turns.length < 40000) turns.push(m); } else if (m.k === 'go') { turns = []; acc = 0; me = m.you | 0; held = false; on.start && on.start(m.cfg, me); } else if (m.k === 'p') { held = !!m.v; on.held && on.held(held); } else if (m.k === 'lobby') on.lobby && on.lobby(m); else if (m.k === 'no') on.refused && on.refused(String(m.why).slice(0, 200)); else if (m.k === 'ping') on.ping && on.ping(m.from | 0, m.w | 0, m.p); else if (m.k === 'say') on.chat && on.chat(m.from | 0, String(m.t).slice(0, 160)); }

  // ---- running the match
  const run = list => { for (const [T, c] of list || []) { const e = Sim.exec(T, c); if (e && T === me && on.err) on.err(e); } };
  function send(c) { if (role === 'solo') { const e = Sim.exec(me, c); if (e && on.err) on.err(e); return e; } if (role === 'host') queue.push([0, c]); else up && up.send && up.send({ k: 'c', c }); }
  function update(dt, speed, paused) {
    if (role === 'solo') { if (paused) return; acc += dt * speed; let n = 0; while (acc >= STEP && n++ < 8) { Sim.step(STEP); acc -= STEP; } if (n > 8) acc = 0; return; }
    if (role === 'host') { if (paused) { if (queue.length) { const c = queue.splice(0); all({ k: 't', c, x: 1 }); run(c); } return; } acc += dt * speed; let n = 0; while (acc >= STEP && n++ < 8) { const c = queue.splice(0); all(c.length ? { k: 't', c } : { k: 't' }); run(c); Sim.step(STEP); acc -= STEP; if (Sim.S.n % 100 === 0) { marks.set(Sim.S.n, Sim.hash()); if (marks.size > 60) marks.delete(marks.keys().next().value); } } if (n > 8) acc = 0; return; }
    // guests play turns as they arrive, a little faster when they have fallen behind
    if (!held && !turns.length && performance.now() - heard > 15000 && up && !up.dead && up.gone) { up.dead = true; up.gone(); return; }
    const b = turns.length; acc = Math.min(acc + dt * speed * (b > 60 ? 8 : b > 12 ? 2 : b > 5 ? 1.15 : 1), .5); while (acc >= STEP && turns.length) { const t = turns.shift(); if (t.k === 's') { Sim.load(t.s); on.resync && on.resync(); continue; } run(t.c); if (t.x) continue; Sim.step(STEP); acc -= STEP; if (Sim.S.n % 100 === 0) up.send({ k: 'h', n: Sim.S.n, h: Sim.hash() }); } if (!turns.length) acc = Math.min(acc, STEP);
  }
  function solo(team = 0) { const l = links, u = up; role = 'solo'; me = team; links = []; up = null; queue = []; turns = []; acc = 0; l.forEach(x => x.close && x.close()); if (u) { u.gone = null; u.close ? u.close() : u.pc.close(); } }
  const reset = () => { solo(0); lost = 0; marks.clear(); heard = performance.now(); };
  return { available, host, invite, join, begin, send, update, solo, pause(v) { held = v; all({ k: 'p', v }); }, lobby: o => links.forEach(l => l.ready && l.send({ k: 'lobby', ...o, you: l.name })), ping(w, p) { if (role === 'guest') up && up.send && up.send({ k: 'ping', w, p }); else { if (role === 'host') all({ k: 'ping', from: 0, w, p }); on.ping && on.ping(me, w, p); } }, chat(t) { t = t.slice(0, 160); if (role === 'host') { all({ k: 'say', from: 0, t }); on.chat && on.chat(0, t); } else if (up && up.send) up.send({ k: 'say', t }); }, set on(h) { on = { ...on, ...h }; }, get role() { return role; }, get me() { return me; }, set me(v) { me = v; }, get links() { return links; }, get held() { return held; }, get silent() { return role === 'guest' && !held && performance.now() - heard > 3000; }, get repairs() { return lost; } };
})();
