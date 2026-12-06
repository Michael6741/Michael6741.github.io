// Agent network "command core": every agent, the Twin Trend bot and the two coins, drawn as a live HUD.
// Real data only: node colours are each agent's current position from data/agents.json, the bars around
// the ring are each agent's real last-365-day return, lines are real team memberships and holdings,
// pulses are real live Coinbase price ticks reaching the agents and each agent's current vote reaching
// the bot. Decoration (not data): the radar sweep, rotating rings, the core's broadcast waves, the
// "thinking" dots orbiting each agent and the chatter between agents of the same family.
(() => {
 const host = document.getElementById('netCv'); if (!host) return;
 const cv = host.querySelector('canvas'), tip = document.getElementById('netTip');
 const logEl = document.getElementById('netLog'), side = document.getElementById('netSide'), clock = document.getElementById('netClock'), rateEl = document.getElementById('netRate');
 const C = {hot: '#21e6ff', mag: '#ff2bd6', good: '#2bff88', bad: '#ff3d6e', amber: '#ffb627', mut: '#6d8ba0', rule: '#143046', ink: '#d9f6ff', bg: '#03060b'};
 host.classList.add('waiting'); host.dataset.wait = 'Booting agent network…';
 const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
 let D = null, waves = [], links = [], streams = [], nodes = [], byName = {}, fams = [], bot, coins = {}, packets = [], bursts = [], calls = [], W = 0, H = 0, R = 0, cx = 0, cy = 0, hover = null, rr = 0, sent = [];
 const lastPx = {BTC: 0, ETH: 0}, hist = {BTC: [], ETH: []}, lastLog = {BTC: 0, ETH: 0};
 const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const pc = v => v == null || !isFinite(v) ? 'n/a' : (v >= 0 ? '+' : '−') + Math.abs(v * 100).toFixed(1) + '%';
 const usd = v => '$' + v.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
 const FAM = ['Trend', 'Mean reversion', 'Volatility', 'Calendar', 'On-chain', 'Cross-asset', 'New data', 'Simulation-tested', 'Candidate', 'Team'];
 const SHORT = {'Mean reversion': 'MEAN REV', 'Simulation-tested': 'SIM-TESTED', 'Cross-asset': 'X-ASSET'};
 const col = a => !a.online ? C.mut : a.signal === 'in' ? C.good : C.amber;
 const holds = a => Object.entries(a.target || {}).filter(([, w]) => w > 0.001);
 const posTxt = a => !a.online ? 'OFFLINE' : a.signal === 'in' ? 'LONG ' + (holds(a).map(([k, w]) => Math.round(w * 100) + '% ' + k).join(' + ') || '') : 'CASH';
 const hhmmss = () => new Date().toISOString().slice(11, 19);

 // ---------- event log (the terminal on the right) ----------
 function log(tag, html, cls){
  if (!logEl) return;
  const row = document.createElement('div'); row.className = 'nl ' + (cls || '');
  row.innerHTML = `<span class="t">${hhmmss()}</span><span class="g">${tag}</span><span class="m">${html}</span>`;
  logEl.prepend(row); while (logEl.children.length > 30) logEl.lastChild.remove();
 }

 function layout(){
  const r = devicePixelRatio || 1; W = host.clientWidth; H = host.clientHeight;
  cv.width = W * r; cv.height = H * r; cv.getContext('2d').setTransform(r, 0, 0, r, 0, 0);
  if (!D) return;
  const small = W < 560; cx = W / 2; cy = H / 2;
  R = Math.max(90, Math.min(H / 2 - (small ? 34 : 58), W * (small ? 0.33 : 0.27)));
  bot = {name: 'Twin Trend', x: cx, y: cy, r: small ? 20 : 26, kind: 'bot', flash: 0};
  const cxo = Math.min(W / 2 - (small ? 24 : 46), R + (small ? 40 : 120));
  coins.BTC = {name: 'BTC', x: cx - cxo, y: small ? cy - R - 6 : cy, r: small ? 15 : 22, kind: 'coin', flash: 0, up: true};
  coins.ETH = {name: 'ETH', x: cx + cxo, y: small ? cy - R - 6 : cy, r: small ? 15 : 22, kind: 'coin', flash: 0, up: true};
  if (small) { coins.BTC.x = 22; coins.ETH.x = W - 22; coins.BTC.y = coins.ETH.y = 22; }
  const list = Object.entries(D.agents).sort((a, b) => FAM.indexOf(a[1].family) - FAM.indexOf(b[1].family));
  const outer = list.filter(([, a]) => a.family !== 'Team'), inner = list.filter(([, a]) => a.family === 'Team');
  const famNames = [...new Set(outer.map(([, a]) => a.family))], gap = 0.09;
  const step = (Math.PI * 2 - gap * famNames.length) / Math.max(1, outer.length);
  const old = byName; nodes = []; byName = {}; fams = [];
  let t = -Math.PI / 2 + gap / 2;
  for (const f of famNames) { const t0 = t;
   for (const [n, a] of outer.filter(([, a]) => a.family === f)) { const o = {name: n, a, t: t + step / 2, ring: R, x: cx + Math.cos(t + step / 2) * R, y: cy + Math.sin(t + step / 2) * R, r: small ? 4 : 5.5, kind: 'agent', flash: old[n]?.flash || 0, ping: 0};
    nodes.push(o); byName[n] = o; t += step; }
   fams.push({name: f, t0, t1: t}); t += gap; }
  inner.forEach(([n, a], i) => { const tt = -Math.PI / 4 + i / inner.length * Math.PI * 2, rr2 = R * 0.5;
   const o = {name: n, a, t: tt, ring: rr2, x: cx + Math.cos(tt) * rr2, y: cy + Math.sin(tt) * rr2, r: small ? 5 : 6.5, kind: 'agent', flash: old[n]?.flash || 0, ping: 0};
   nodes.push(o); byName[n] = o; });
 }

 function packet(from, to, color, dur, curve){
  if (reduce || packets.length > 200) return;
  packets.push({from, to, color, t0: performance.now(), dur: dur || 900 + Math.random() * 500, curve}); sent.push(performance.now());
 }
 const ctrl = (a, b) => ({x: (a.x + b.x) / 2 + (cx - (a.x + b.x) / 2) * .55, y: (a.y + b.y) / 2 + (cy - (a.y + b.y) / 2) * .55});
 const qpt = (a, c, b, u) => ({x: (1 - u) * (1 - u) * a.x + 2 * (1 - u) * u * c.x + u * u * b.x, y: (1 - u) * (1 - u) * a.y + 2 * (1 - u) * u * c.y + u * u * b.y});

 // real live ticks: the coin flashes, its price history grows and the tick fans out to the agents
 addEventListener('tt-price', () => {
  if (!D || !window.TT) return;
  for (const k of ['BTC', 'ETH']) { const p = TT.price(k); if (!p || p === lastPx[k]) continue;
   const up = p > lastPx[k], first = !lastPx[k], prev = lastPx[k]; lastPx[k] = p; hist[k].push(p); if (hist[k].length > 90) hist[k].shift();
   const c = coins[k]; if (!c) continue; c.flash = 1; c.up = up;
   if (first) { log('FEED', `${k} uplink open · ${usd(p)}`, 'hot'); continue; }
   for (let i = 0; i < 3; i++) { const n = nodes[(rr++) % nodes.length]; packet(c, n, up ? C.good : C.bad, 0, true); }
   nodes.filter(n => holds(n.a).some(([h]) => h === k)).slice(0, 4).forEach(n => packet(c, n, C.hot, 700, true));
   if (performance.now() - lastLog[k] > 6000) { lastLog[k] = performance.now();
    log('TICK', `${k} ${usd(p)} <b class="${up ? 'up' : 'dn'}">${up ? '▲' : '▼'} ${Math.abs(p - prev).toFixed(2)}</b>`); }
  }
 });
 // each agent's current vote travels to the bot; every few votes one is shown as a callout and logged
 let vn = 0;
 setInterval(() => { if (!D || !nodes.length) return; const n = nodes[Math.floor(Math.random() * nodes.length)];
  if (!n.a.online) return; packet(n, bot, col(n.a), 1300);
  if (++vn % 6 === 0) { calls.push({n, t0: performance.now()}); if (calls.length > 3) calls.shift();
   log('VOTE', `${esc(n.name)} → BOT · <b style="color:${col(n.a)}">${posTxt(n.a)}</b>`); } }, 260);
 setInterval(() => { if (!D) return;
  for (const t of nodes.filter(n => n.a.team?.members)) { const m = Object.entries(t.a.team.members); const [name] = m[Math.floor(Math.random() * m.length)];
   if (byName[name]) packet(byName[name], t, C.mag, 1100); } }, 700);
 setInterval(() => { if (!D) return; nodes.filter(n => n.a.traded_now).forEach(n => bursts.push({x: n.x, y: n.y, t0: performance.now(), color: col(n.a)})); }, 2200);
 // chatter: streams of particles flow between agents, mostly within a family, plus team members to their
 // team agent and agents to the bot (illustrative), with a brief handshake line when a stream opens
 const pickPair = () => { const a = nodes[Math.floor(Math.random() * nodes.length)], r = Math.random();
  if (r < .15) return [a, bot];
  if (r < .3 && a.a.team?.members) { const m = Object.keys(a.a.team.members), o = byName[m[Math.floor(Math.random() * m.length)]]; if (o) return [o, a]; }
  const peers = nodes.filter(n => n !== a && n.a.family === a.a.family), b = peers.length && r < .8 ? peers[Math.floor(Math.random() * peers.length)] : nodes[Math.floor(Math.random() * nodes.length)];
  return b === a ? null : [a, b]; };
 setInterval(() => { if (!D || reduce || nodes.length < 2) return; streams = streams.filter(st => performance.now() - st.t0 < st.life);
  while (streams.length < (W < 560 ? 12 : 20)) { const pr = pickPair(); if (!pr) continue; const [a, b] = pr, now = performance.now();
   streams.push({a, b, t0: now - Math.random() * 300, life: 2200 + Math.random() * 2600, period: 900 + Math.random() * 700, n: 5 + Math.floor(Math.random() * 5), color: b === bot ? col(a.a) : b.a?.family === 'Team' ? C.mag : Math.random() < .6 ? C.hot : C.mag, wob: 2 + Math.random() * 4, ph: Math.random() * 6});
   links.push({a, b, t0: now}); if (links.length > 20) links.shift(); sent.push(now); } }, 120);
 // the core broadcasts a "send me your votes" wave; agents light up as it reaches them
 let bc = 0;
 setInterval(() => { if (!D || reduce) return; waves.push({t0: performance.now(), hit: new Set()}); if (++bc % 4 === 1) log('BCAST', 'core → all agents · request votes', 'hot'); }, 3200);
 setInterval(() => { if (clock) clock.textContent = hhmmss() + ' UTC';
  const now = performance.now(); sent = sent.filter(s => now - s < 1000); if (rateEl) rateEl.textContent = String(sent.length).padStart(3, '0'); }, 250);

 function hex(g, x, y, r, rot){ g.beginPath(); for (let i = 0; i < 6; i++) { const a = rot + i * Math.PI / 3; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * r, y + Math.sin(a) * r); } g.closePath(); }

 function draw(now){
  const g = cv.getContext('2d'); g.clearRect(0, 0, W, H);
  if (!D) { requestAnimationFrame(draw); return; }
  const small = W < 560, sw = reduce ? -Math.PI / 2 : (now / 5000 % 1) * Math.PI * 2 - Math.PI / 2;
  // polar grid: rings, degree ticks and crosshair
  g.lineWidth = 1;
  for (const f of [.25, .5, .75, 1, 1.18]) { g.strokeStyle = f === 1 ? 'rgba(33,230,255,.16)' : 'rgba(33,230,255,.07)'; g.setLineDash(f === 1 ? [] : [2, 5]); g.beginPath(); g.arc(cx, cy, R * f, 0, 7); g.stroke(); }
  g.setLineDash([]);
  g.strokeStyle = 'rgba(33,230,255,.06)'; g.beginPath(); g.moveTo(cx - R * 1.25, cy); g.lineTo(cx + R * 1.25, cy); g.moveTo(cx, cy - R * 1.25); g.lineTo(cx, cy + R * 1.25); g.stroke();
  for (let i = 0; i < 72; i++) { const a = i / 72 * Math.PI * 2, l = i % 6 ? 3 : 7, r0 = R * 1.18;
   g.strokeStyle = i % 6 ? 'rgba(33,230,255,.12)' : 'rgba(33,230,255,.3)'; g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * (r0 + l), cy + Math.sin(a) * (r0 + l)); g.stroke(); }
  // radar sweep (decoration) with a fading trail
  if (g.createConicGradient) { const tr = 0.9, cg = g.createConicGradient(sw - tr, cx, cy); cg.addColorStop(0, 'rgba(33,230,255,0)'); cg.addColorStop(tr / (Math.PI * 2), 'rgba(33,230,255,.16)'); cg.addColorStop(tr / (Math.PI * 2) + .001, 'rgba(33,230,255,0)');
   g.fillStyle = cg; g.beginPath(); g.arc(cx, cy, R * 1.18, 0, 7); g.fill(); }
  g.strokeStyle = 'rgba(33,230,255,.55)'; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(sw) * R * 1.18, cy + Math.sin(sw) * R * 1.18); g.stroke();
  // family sectors: arc + label just outside the ring
  g.font = `600 ${small ? 8 : 9}px "JetBrains Mono", monospace`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const f of fams) { g.strokeStyle = 'rgba(255,43,214,.45)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, R - 12, f.t0, f.t1); g.stroke(); g.lineWidth = 1;
   if (!small) { const m = (f.t0 + f.t1) / 2, lr = R * 1.18 + 17; g.fillStyle = 'rgba(150,180,200,.6)'; g.fillText((SHORT[f.name] || f.name).toUpperCase(), cx + Math.cos(m) * lr * (Math.abs(Math.cos(m)) > .3 ? 1.05 : 1), cy + Math.sin(m) * lr); } }
  // spokes to the bot, holding curves to the coins, team links
  for (const n of nodes) {
   g.strokeStyle = 'rgba(33,230,255,.06)'; g.beginPath(); g.moveTo(n.x, n.y); g.lineTo(bot.x, bot.y); g.stroke();
   for (const [k, w] of holds(n.a)) { const c = coins[k], q = ctrl(n, c); g.strokeStyle = `rgba(43,255,136,${.12 + .4 * Math.min(1, w)})`; g.lineWidth = .6 + 1.4 * Math.min(1, w); g.setLineDash([4, 4]); g.lineDashOffset = reduce ? 0 : -now / 60; g.beginPath(); g.moveTo(n.x, n.y); g.quadraticCurveTo(q.x, q.y, c.x, c.y); g.stroke(); g.setLineDash([]); g.lineWidth = 1; }
   if (n.a.team?.members) for (const [m, w] of Object.entries(n.a.team.members)) { const o = byName[m]; if (!o) continue; g.strokeStyle = `rgba(255,43,214,${.1 + .4 * Math.min(1, +w || .3)})`; g.lineWidth = .5 + 1.5 * Math.min(1, +w || .3); g.beginPath(); g.moveTo(o.x, o.y); g.lineTo(n.x, n.y); g.stroke(); g.lineWidth = 1; } }
  for (const [k, w] of Object.entries(D.bot.target || {})) if (w > 0.001) { const c = coins[k]; g.strokeStyle = C.hot; g.lineWidth = 2.5; g.shadowColor = C.hot; g.shadowBlur = 10; g.beginPath(); g.moveTo(bot.x, bot.y); g.lineTo(c.x, c.y); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1; }
  // return bars around the ring: each agent's real last-365-day return
  for (const n of nodes) { if (n.ring !== R) continue; const v = n.a.last365?.return; if (v == null || !isFinite(v)) continue;
   const len = Math.min(small ? 14 : 26, 3 + Math.abs(v) * (small ? 16 : 30)), r0 = R + 9;
   g.strokeStyle = v >= 0 ? 'rgba(43,255,136,.75)' : 'rgba(255,61,110,.65)'; g.lineWidth = small ? 3 : 4;
   g.beginPath(); g.moveTo(cx + Math.cos(n.t) * r0, cy + Math.sin(n.t) * r0); g.lineTo(cx + Math.cos(n.t) * (r0 + len), cy + Math.sin(n.t) * (r0 + len)); g.stroke(); g.lineWidth = 1; }
  // packets (live ticks and votes)
  packets = packets.filter(p => { const u = (now - p.t0) / p.dur; if (u >= 1) { p.to.flash = Math.max(p.to.flash, .7); return false; }
   const e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, q = p.curve ? ctrl(p.from, p.to) : null;
   const at = s => q ? qpt(p.from, q, p.to, s) : {x: p.from.x + (p.to.x - p.from.x) * s, y: p.from.y + (p.to.y - p.from.y) * s};
   const h = at(e), b = at(Math.max(0, e - .1)); const gr = g.createLinearGradient(b.x, b.y, h.x, h.y); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, p.color);
   g.strokeStyle = gr; g.lineWidth = 2; g.beginPath(); g.moveTo(b.x, b.y); g.lineTo(h.x, h.y); g.stroke(); g.lineWidth = 1;
   g.fillStyle = p.color; g.fillRect(h.x - 1.5, h.y - 1.5, 3, 3); return true; });
  links = links.filter(l => { const u = (now - l.t0) / 900; if (u >= 1) return false; const q = ctrl(l.a, l.b);
   g.strokeStyle = `rgba(33,230,255,${.35 * (1 - u)})`; g.setLineDash([2, 3]); g.lineDashOffset = -now / 30; g.beginPath(); g.moveTo(l.a.x, l.a.y); g.quadraticCurveTo(q.x, q.y, l.b.x, l.b.y); g.stroke(); g.setLineDash([]); return true; });
  waves = waves.filter(w => { const u = (now - w.t0) / 1500; if (u >= 1) return false; const wr = bot.r + (R * 1.2 - bot.r) * u;
   g.strokeStyle = `rgba(33,230,255,${.5 * (1 - u)})`; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, wr, 0, 7); g.stroke(); g.lineWidth = 1;
   for (const n of nodes) if (!w.hit.has(n) && Math.hypot(n.x - cx, n.y - cy) <= wr) { w.hit.add(n); n.flash = Math.max(n.flash, .8); if (n.a.online && Math.random() < .3) setTimeout(() => packet(n, bot, col(n.a), 900), 100 + Math.random() * 500); }
   return true; });
  g.globalCompositeOperation = 'lighter';
  for (const st of streams) { const age = now - st.t0; if (age < 0 || age > st.life) continue; const fade = Math.min(1, age / 300, (st.life - age) / 400), q = ctrl(st.a, st.b);
   const dx = st.b.x - st.a.x, dy = st.b.y - st.a.y, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
   for (let i = 0; i < st.n; i++) { const u = (age / st.period + i / st.n) % 1, p = qpt(st.a, q, st.b, u), w = Math.sin(u * Math.PI) * Math.sin(now / 180 + i * 1.7 + st.ph) * st.wob;
    const x = p.x + nx * w, y = p.y + ny * w, t = qpt(st.a, q, st.b, Math.max(0, u - .035)), a = fade * Math.sin(u * Math.PI);
    g.globalAlpha = a * .5; g.strokeStyle = st.color; g.lineWidth = 1.2; g.beginPath(); g.moveTo(t.x + nx * w, t.y + ny * w); g.lineTo(x, y); g.stroke();
    g.globalAlpha = a; g.fillStyle = st.color; g.beginPath(); g.arc(x, y, 1.3 + (i % 3) * .45, 0, 7); g.fill();
    g.globalAlpha = a * .25; g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); }
   if (age % st.period < 40) st.b.flash = Math.max(st.b.flash || 0, .4); }
  g.globalAlpha = 1; g.lineWidth = 1; g.globalCompositeOperation = 'source-over';
  bursts = bursts.filter(b => { const u = (now - b.t0) / 1400; if (u >= 1) return false; g.strokeStyle = b.color; g.globalAlpha = 1 - u; hex(g, b.x, b.y, 6 + 26 * u, 0); g.stroke(); g.globalAlpha = 1; return true; });
  // agents: diamonds pointing at the core; the sweep pings them as it passes
  for (const n of nodes) { const c = col(n.a); n.flash *= .93;
   let d = Math.abs(((sw - Math.atan2(n.y - cy, n.x - cx)) % (Math.PI * 2) + Math.PI * 3) % (Math.PI * 2) - Math.PI); if (!reduce && d < .05) n.ping = 1; n.ping *= .95;
   const fl = Math.max(n.flash, n.ping * .8), s = n.r + 2 * fl;
   g.save(); g.translate(n.x, n.y); g.rotate(n.t + Math.PI / 4);
   g.shadowColor = c; g.shadowBlur = 6 + 14 * fl;
   if (n.a.signal === 'in' && n.a.online) { g.fillStyle = c; g.fillRect(-s, -s, s * 2, s * 2); }
   else { g.fillStyle = C.bg; g.fillRect(-s, -s, s * 2, s * 2); g.strokeStyle = c; g.lineWidth = 1.5; g.strokeRect(-s, -s, s * 2, s * 2); }
   g.restore(); g.shadowBlur = 0; g.lineWidth = 1;
   if (!reduce && n.a.online) { const sp = now / (500 + (n.name.length % 7) * 90) + n.t * 3, orr = n.r + 5; g.fillStyle = c; g.globalAlpha = .8; g.fillRect(n.x + Math.cos(sp) * orr - 1, n.y + Math.sin(sp) * orr - 1, 2, 2); g.globalAlpha = 1; }
   if (n.a.family === 'Team') { g.strokeStyle = C.mag; hex(g, n.x, n.y, n.r + 6, now / 2000); g.stroke(); }
   if (hover === n) { g.strokeStyle = C.ink; g.setLineDash([3, 3]); g.beginPath(); g.arc(n.x, n.y, n.r + 9, 0, 7); g.stroke(); g.setLineDash([]); } }
  // callouts: the latest votes as HUD tags
  g.font = `${small ? 9 : 10.5}px "JetBrains Mono", monospace`; g.textBaseline = 'middle';
  calls = calls.filter(k => { const u = (now - k.t0) / 2600; if (u >= 1) return false; drawTag(g, k.n, u < .1 ? u * 10 : u > .8 ? (1 - u) * 5 : 1); return true; });
  if (hover && hover.kind === 'agent' && !calls.some(k => k.n === hover)) drawTag(g, hover, 1);
  // coins: hexes with live price and a sparkline of this session's ticks
  for (const k of ['BTC', 'ETH']) { const c = coins[k], fl = c.flash; c.flash *= .9;
   const cc = fl > .05 ? (c.up ? C.good : C.bad) : C.ink;
   g.strokeStyle = 'rgba(217,246,255,.25)'; hex(g, c.x, c.y, c.r + 7, reduce ? 0 : -now / 3000); g.setLineDash([3, 4]); g.stroke(); g.setLineDash([]);
   g.strokeStyle = cc; g.lineWidth = 1.5; g.shadowColor = cc; g.shadowBlur = 8 + 18 * fl; g.fillStyle = C.bg;
   hex(g, c.x, c.y, c.r + 3 * fl, Math.PI / 6); g.fill(); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1;
   g.fillStyle = C.ink; g.textAlign = 'center'; g.font = `700 ${small ? 9 : 11}px "JetBrains Mono", monospace`; g.fillText(k, c.x, c.y);
   if (!small && lastPx[k]) { const py = c.y + c.r + 16; g.fillStyle = cc; g.font = '11px "JetBrains Mono", monospace'; g.fillText(usd(lastPx[k]), c.x, py);
    const hs = hist[k]; if (hs.length > 2) { const lo = Math.min(...hs), hi = Math.max(...hs), w = 70, x0 = c.x - w / 2, y0 = py + 10;
     g.strokeStyle = 'rgba(33,230,255,.7)'; g.beginPath(); hs.forEach((v, i) => g[i ? 'lineTo' : 'moveTo'](x0 + i / (hs.length - 1) * w, y0 + 16 - (hi > lo ? (v - lo) / (hi - lo) : .5) * 16)); g.stroke(); } } }
  // the bot: hex core inside counter-rotating segmented rings
  { const fl = bot.flash; bot.flash *= .95, sp = reduce ? 0 : now;
   const ring = (r, dash, speed, color, w) => { g.strokeStyle = color; g.lineWidth = w; g.setLineDash(dash); g.lineDashOffset = sp * speed; g.beginPath(); g.arc(bot.x, bot.y, r, 0, 7); g.stroke(); g.setLineDash([]); g.lineWidth = 1; };
   ring(bot.r + 8, [14, 6], .02, 'rgba(33,230,255,.6)', 2); ring(bot.r + 15, [2, 4], -.015, 'rgba(33,230,255,.35)', 1); ring(bot.r + 22, [40, 30, 6, 30], .01, 'rgba(255,43,214,.5)', 2);
   g.fillStyle = C.bg; g.strokeStyle = C.hot; g.lineWidth = 2; g.shadowColor = C.hot; g.shadowBlur = 18 + 20 * fl;
   hex(g, bot.x, bot.y, bot.r, Math.PI / 6); g.fill(); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1;
   g.fillStyle = C.hot; g.textAlign = 'center'; g.font = `700 ${small ? 8 : 10}px "JetBrains Mono", monospace`; g.fillText('BOT', bot.x, bot.y - (small ? 0 : 5));
   if (!small) { const bt = Object.entries(D.bot.target || {}).filter(([, w]) => w > .001); g.fillStyle = bt.length ? C.good : C.amber; g.font = '600 8px "JetBrains Mono", monospace';
    g.fillText(bt.length ? bt.map(([k, w]) => Math.round(w * 100) + k).join('+') : 'CASH', bot.x, bot.y + 7); } }
  requestAnimationFrame(draw);
 }
 function drawTag(g, n, a){
  const txt = (n.name.length > 24 ? n.name.slice(0, 23) + '…' : n.name).toUpperCase(), st = posTxt(n.a), c = col(n.a);
  const out = n.ring === R ? 1 : -1, ex = n.x + Math.cos(n.t) * 30 * out, right = ex >= cx, ey = n.y + Math.sin(n.t) * 22 * out;
  const tw = Math.max(g.measureText(txt).width, g.measureText(st).width) + 14, bx = Math.min(Math.max(4, right ? ex : ex - tw), W - tw - 4), by = Math.min(Math.max(4, ey - 15), H - 34);
  g.globalAlpha = a; g.strokeStyle = c; g.beginPath(); g.moveTo(n.x, n.y); g.lineTo(ex, ey); g.lineTo(right ? bx : bx + tw, ey); g.stroke();
  g.fillStyle = 'rgba(3,6,11,.9)'; g.fillRect(bx, by, tw, 30); g.strokeRect(bx, by, tw, 30); g.fillStyle = c; g.fillRect(bx, by, 3, 30);
  g.textAlign = 'left'; g.fillStyle = C.ink; g.fillText(txt, bx + 8, by + 9); g.fillStyle = c; g.fillText(st, bx + 8, by + 21); g.globalAlpha = 1;
 }

 function stats(){
  const A = Object.values(D.agents), on = A.filter(a => a.online), long = on.filter(a => a.signal === 'in').length;
  const tv = D.agents['Team vote'], bt = Object.entries(D.bot.target || {}).filter(([, w]) => w > .001).map(([k, w]) => Math.round(w * 100) + '% ' + k).join(' + ') || '100% cash';
  const traded = A.filter(a => a.traded_now).length, pct = on.length ? long / on.length : 0;
  const cells = A.map(a => `<i class="${!a.online ? 'off' : a.signal === 'in' ? 'in' : ''}" title="${esc(A.length ? '' : '')}"></i>`).join('');
  document.getElementById('netStats').innerHTML = `
   <div class="ns-big"><span>Consensus</span><b>${Math.round(pct * 100)}<small>% long</small></b></div>
   <div class="ns-cells" aria-label="${long} of ${on.length} agents holding a coin">${cells}</div>
   <dl>
    <dt>Agents online</dt><dd>${on.length}/${A.length}</dd>
    <dt>Holding a coin</dt><dd class="up">${long}</dd>
    <dt>In cash</dt><dd class="am">${on.length - long}</dd>
    <dt>Team vote</dt><dd>${tv ? (tv.signal === 'in' ? '<b class="up">BUY</b>' : '<b class="am">CASH</b>') : '–'}</dd>
    <dt>Bot target</dt><dd class="hot">${esc(bt)}</dd>
    <dt>Traded at last close</dt><dd>${traded}</dd>
   </dl>`;
 }

 function pick(e){
  const b = host.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top;
  let best = null, bd = 20; for (const n of nodes) { const d = Math.hypot(n.x - x, n.y - y); if (d < bd) { bd = d; best = n; } }
  hover = best;
  if (!best) { tip.hidden = true; return; }
  const a = best.a;
  tip.innerHTML = `<b>${esc(best.name)}</b><span>${esc(a.family)} · <em style="color:${col(a)}">${posTxt(a)}</em></span><span>Last 365 days <em class="${(a.last365?.return ?? 0) >= 0 ? 'up' : 'dn'}">${pc(a.last365?.return)}</em></span>`;
  tip.hidden = false; tip.style.left = Math.min(Math.max(8, x + 14), W - 230) + 'px'; tip.style.top = Math.min(Math.max(8, y - 10), H - 80) + 'px';
 }
 host.addEventListener('pointermove', pick); host.addEventListener('pointerdown', pick);
 host.addEventListener('pointerleave', () => { hover = null; tip.hidden = true; });

 let booted = false;
 async function load(){
  try { const r = await fetch('data/agents.json?t=' + Date.now(), {cache: 'no-store'}); if (!r.ok) throw 0; D = await r.json(); layout(); stats(); host.classList.remove('waiting');
   const A = Object.values(D.agents); log('SYNC', `agents.json · ${A.length} nodes · ${A.filter(a => a.signal === 'in').length} long`, 'hot');
   if (!booted) { booted = true; log('CORE', 'Twin Trend core online · listening for votes', 'hot'); } }
  catch (e) { if (!D) host.dataset.wait = "Couldn't load the agents' data. Retrying in a minute…"; log('ERR', 'agents.json unreachable · retry 60s', 'dn'); setTimeout(load, 60e3); }
 }
 new ResizeObserver(layout).observe(host);
 load(); setInterval(load, 5 * 60e3); requestAnimationFrame(draw);
})();
