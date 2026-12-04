// Agent network: the 26 agents, the Twin Trend bot and the two coins, drawn as a live network.
// Node colours are each agent's real current position from data/agents.json. Lines are real
// relationships (team memberships, current holdings). Pulses are real live Coinbase price ticks
// flowing to the agents, and each agent's current vote flowing to the bot. Nothing is invented.
(() => {
 const host = document.getElementById('netCv'); if (!host) return;
 const cv = host.querySelector('canvas'), tip = document.getElementById('netTip');
 const C = {hot: '#21e6ff', mag: '#ff2bd6', good: '#2bff88', bad: '#ff3d6e', amber: '#ffb627', mut: '#6d8ba0', rule: '#143046', ink: '#d9f6ff'};
 host.classList.add('waiting'); host.dataset.wait = 'Loading the 26 agents…';
 const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
 let D = null, nodes = [], byName = {}, bot, coins = {}, packets = [], bursts = [], W = 0, H = 0, hover = null, rr = 0;
 const lastPx = {BTC: 0, ETH: 0};
 const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const pc = v => v == null || !isFinite(v) ? 'n/a' : (v >= 0 ? '+' : '−') + Math.abs(v * 100).toFixed(1) + '%';
 const FAM = ['Trend', 'Mean reversion', 'Volatility', 'Calendar', 'On-chain', 'Cross-asset', 'New data', 'Simulation-tested', 'Candidate', 'Team'];

 function layout(){
  const r = devicePixelRatio || 1; W = host.clientWidth; H = host.clientHeight;
  cv.width = W * r; cv.height = H * r; cv.getContext('2d').setTransform(r, 0, 0, r, 0, 0);
  if (!D) return;
  const cx = W / 2, cy = H / 2, small = W < 640;
  bot = {name: 'Twin Trend', x: cx, y: cy, r: small ? 15 : 20, kind: 'bot', a: D.bot, flash: 0};
  coins.BTC = {name: 'BTC', x: small ? 26 : W * 0.06 + 10, y: cy, r: small ? 13 : 17, kind: 'coin', flash: 0};
  coins.ETH = {name: 'ETH', x: W - (small ? 26 : W * 0.06 + 10), y: cy, r: small ? 13 : 17, kind: 'coin', flash: 0};
  const list = Object.entries(D.agents).sort((a, b) => FAM.indexOf(a[1].family) - FAM.indexOf(b[1].family));
  const outer = list.filter(([, a]) => a.family !== 'Team'), inner = list.filter(([, a]) => a.family === 'Team');
  const rx = Math.min(W * (small ? 0.36 : 0.30), 440), ry = H * (small ? 0.40 : 0.38);
  const old = byName; nodes = []; byName = {};
  const place = (arr, fx, fy, off) => arr.forEach(([n, a], i) => { const t = off + i / arr.length * Math.PI * 2;
   const o = {name: n, a, x: cx + Math.cos(t) * rx * fx, y: cy + Math.sin(t) * ry * fy, r: small ? 4.5 : 6, kind: 'agent', t, flash: old[n]?.flash || 0};
   nodes.push(o); byName[n] = o; });
  place(outer, 1, 1, -Math.PI / 2); place(inner, 0.48, 0.5, -Math.PI / 4);
 }
 const col = a => !a.online ? C.mut : a.signal === 'in' ? C.good : C.amber;
 const holds = a => Object.entries(a.target || {}).filter(([, w]) => w > 0.001);

 function packet(from, to, color, dur){
  if (reduce || packets.length > 180) return;
  packets.push({from, to, color, t0: performance.now(), dur: dur || 900 + Math.random() * 500});
 }

 // real live ticks: the price moves, the coin node pulses and the tick fans out to the agents
 addEventListener('tt-price', () => {
  if (!D || !window.TT) return;
  for (const k of ['BTC', 'ETH']) { const p = TT.price(k); if (!p || p === lastPx[k]) continue;
   const up = p > lastPx[k], first = !lastPx[k]; lastPx[k] = p; const c = coins[k]; if (!c) continue; c.flash = 1; c.up = up;
   if (first) continue;
   for (let i = 0; i < 3; i++) { const n = nodes[(rr++) % nodes.length]; packet(c, n, up ? C.good : C.bad); }
   nodes.filter(n => holds(n.a).some(([h]) => h === k)).slice(0, 4).forEach(n => packet(c, n, C.hot, 700));
  }
 });
 // each agent's current vote travels to the bot, and team members report to their team agent
 setInterval(() => { if (!D || !nodes.length) return; const n = nodes[Math.floor(Math.random() * nodes.length)];
  if (n.a.online) packet(n, bot, col(n.a), 1300); }, 260);
 setInterval(() => { if (!D) return;
  for (const t of nodes.filter(n => n.a.team?.members)) { const m = Object.entries(t.a.team.members); const [name] = m[Math.floor(Math.random() * m.length)];
   if (byName[name]) packet(byName[name], t, C.mag, 1100); } }, 700);
 setInterval(() => { if (!D) return; nodes.filter(n => n.a.traded_now).forEach(n => bursts.push({x: n.x, y: n.y, t0: performance.now(), color: col(n.a)})); }, 2200);

 function draw(now){
  const g = cv.getContext('2d'); g.clearRect(0, 0, W, H);
  if (!D) { requestAnimationFrame(draw); return; }
  // static links
  g.lineWidth = 1;
  for (const n of nodes) { g.strokeStyle = 'rgba(33,230,255,.07)'; g.beginPath(); g.moveTo(n.x, n.y); g.lineTo(bot.x, bot.y); g.stroke();
   for (const [k, w] of holds(n.a)) { const c = coins[k]; g.strokeStyle = `rgba(43,255,136,${.12 + .5 * Math.min(1, w)})`; g.lineWidth = .6 + 1.6 * Math.min(1, w); g.beginPath(); g.moveTo(n.x, n.y); g.quadraticCurveTo((n.x + c.x) / 2, n.y - 30, c.x, c.y); g.stroke(); g.lineWidth = 1; }
   if (n.a.team?.members) for (const [m, w] of Object.entries(n.a.team.members)) { const o = byName[m]; if (!o) continue; g.strokeStyle = `rgba(255,43,214,${.18 + .6 * Math.min(1, +w || .3)})`; g.lineWidth = .6 + 2 * Math.min(1, +w || .3); g.beginPath(); g.moveTo(o.x, o.y); g.lineTo(n.x, n.y); g.stroke(); g.lineWidth = 1; } }
  for (const [k, w] of Object.entries(D.bot.target || {})) if (w > 0.001) { const c = coins[k]; g.strokeStyle = C.hot; g.lineWidth = 2; g.beginPath(); g.moveTo(bot.x, bot.y); g.lineTo(c.x, c.y); g.stroke(); g.lineWidth = 1; }
  // packets
  packets = packets.filter(p => { const u = (now - p.t0) / p.dur; if (u >= 1) { p.to.flash = Math.max(p.to.flash, .7); return false; }
   const e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, x = p.from.x + (p.to.x - p.from.x) * e, y = p.from.y + (p.to.y - p.from.y) * e;
   const bx = p.from.x + (p.to.x - p.from.x) * Math.max(0, e - .08), by = p.from.y + (p.to.y - p.from.y) * Math.max(0, e - .08);
   const gr = g.createLinearGradient(bx, by, x, y); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, p.color);
   g.strokeStyle = gr; g.lineWidth = 2; g.beginPath(); g.moveTo(bx, by); g.lineTo(x, y); g.stroke(); g.lineWidth = 1;
   g.fillStyle = p.color; g.shadowColor = p.color; g.shadowBlur = 8; g.beginPath(); g.arc(x, y, 1.8, 0, 7); g.fill(); g.shadowBlur = 0; return true; });
  // bursts (agents that traded at the latest close)
  bursts = bursts.filter(b => { const u = (now - b.t0) / 1400; if (u >= 1) return false; g.strokeStyle = b.color; g.globalAlpha = 1 - u; g.beginPath(); g.arc(b.x, b.y, 6 + 26 * u, 0, 7); g.stroke(); g.globalAlpha = 1; return true; });
  // nodes
  const small = W < 640;
  g.font = `${small ? 9 : 10.5}px "JetBrains Mono", monospace`; g.textBaseline = 'middle';
  for (const n of nodes) { const c = col(n.a), fl = n.flash; n.flash *= .93;
   g.fillStyle = c; g.shadowColor = c; g.shadowBlur = 6 + 14 * fl; g.beginPath(); g.arc(n.x, n.y, n.r + 2.5 * fl, 0, 7); g.fill(); g.shadowBlur = 0;
   if (n.a.family === 'Team') { g.strokeStyle = C.mag; g.beginPath(); g.arc(n.x, n.y, n.r + 4, 0, 7); g.stroke(); }
   if (hover === n) { g.strokeStyle = C.ink; g.beginPath(); g.arc(n.x, n.y, n.r + 6, 0, 7); g.stroke(); }
   if (!small && W >= 900) { const lbl = n.name.length > 22 ? n.name.slice(0, 21) + '…' : n.name, right = n.x >= bot.x;
    g.fillStyle = hover === n ? C.ink : 'rgba(150,180,200,.75)'; g.textAlign = n.a.family === 'Team' ? 'center' : right ? 'left' : 'right';
    const dx = n.a.family === 'Team' ? 0 : right ? 11 : -11, dy = n.a.family === 'Team' ? -15 : 0; g.fillText(lbl, n.x + dx, n.y + dy); } }
  for (const k of ['BTC', 'ETH']) { const c = coins[k], fl = c.flash; c.flash *= .9;
   const cc = fl > .05 ? (c.up ? C.good : C.bad) : C.ink;
   g.strokeStyle = cc; g.lineWidth = 1.5; g.shadowColor = cc; g.shadowBlur = 8 + 18 * fl; g.fillStyle = '#03060b';
   g.beginPath(); g.arc(c.x, c.y, c.r + 3 * fl, 0, 7); g.fill(); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1;
   g.fillStyle = C.ink; g.textAlign = 'center'; g.font = `600 ${small ? 9 : 11}px "JetBrains Mono", monospace`; g.fillText(k, c.x, c.y);
   if (lastPx[k]) { g.fillStyle = cc; g.font = `${small ? 9 : 11}px "JetBrains Mono", monospace`; g.fillText('$' + lastPx[k].toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}), c.x, c.y + c.r + 14); } }
  { const fl = bot.flash; bot.flash *= .95; const ph = reduce ? 0 : (Math.sin(now / 600) + 1) / 2;
   g.strokeStyle = 'rgba(33,230,255,.35)'; g.beginPath(); g.arc(bot.x, bot.y, bot.r + 8 + 6 * ph, 0, 7); g.stroke();
   g.fillStyle = '#03060b'; g.strokeStyle = C.hot; g.lineWidth = 2; g.shadowColor = C.hot; g.shadowBlur = 16 + 16 * fl;
   g.beginPath(); g.arc(bot.x, bot.y, bot.r, 0, 7); g.fill(); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1;
   g.fillStyle = C.hot; g.textAlign = 'center'; g.font = `700 ${small ? 8 : 10}px "JetBrains Mono", monospace`; g.fillText('BOT', bot.x, bot.y); }
  requestAnimationFrame(draw);
 }

 function stats(){
  const A = Object.values(D.agents), on = A.filter(a => a.online), long = on.filter(a => a.signal === 'in').length;
  const tv = D.agents['Team vote'], bt = Object.entries(D.bot.target || {}).filter(([, w]) => w > .001).map(([k, w]) => Math.round(w * 100) + '% ' + k).join(' + ') || '100% cash';
  const traded = A.filter(a => a.traded_now).length;
  document.getElementById('netStats').innerHTML = [
   [A.length, 'agents online'], [long, 'holding a coin'], [on.length - long, 'in cash'],
   [tv ? (tv.signal === 'in' ? 'BUY' : 'CASH') : '–', 'team vote'], [bt, 'bot target'], [traded, 'traded at last close']
  ].map(([b, s]) => `<div><b>${esc(b)}</b><span>${esc(s)}</span></div>`).join('');
 }

 host.addEventListener('pointermove', e => {
  const b = host.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top;
  let best = null, bd = 18; for (const n of nodes) { const d = Math.hypot(n.x - x, n.y - y); if (d < bd) { bd = d; best = n; } }
  hover = best;
  if (!best) { tip.hidden = true; return; }
  const a = best.a, h = holds(a).map(([k, w]) => Math.round(w * 100) + '% ' + k).join(' + ');
  tip.innerHTML = `<b>${esc(best.name)}</b><br>${esc(a.family)} · <span style="color:${col(a)}">${a.online ? (a.signal === 'in' ? 'holding ' + (h || 'a position') : 'in cash') : 'offline'}</span><br>Last 365 days ${pc(a.last365?.return)}`;
  tip.hidden = false; tip.style.left = Math.min(Math.max(8, x + 14), W - 230) + 'px'; tip.style.top = Math.max(8, y - 10) + 'px';
 });
 host.addEventListener('pointerleave', () => { hover = null; tip.hidden = true; });

 async function load(){
  try { const r = await fetch('data/agents.json?t=' + Date.now(), {cache: 'no-store'}); if (!r.ok) throw 0; D = await r.json(); layout(); stats(); host.classList.remove('waiting'); }
  catch (e) { if (!D) host.dataset.wait = "Couldn't load the agents' data. Retrying in a minute…"; setTimeout(load, 60e3); }
 }
 new ResizeObserver(layout).observe(host);
 load(); setInterval(load, 5 * 60e3); requestAnimationFrame(draw);
})();
