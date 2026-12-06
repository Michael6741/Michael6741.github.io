// Market pulse: live charts, order book, trade feed and console, all from real public Coinbase data
// and the bot's own files. Nothing here is simulated: every number and line comes from a real feed.
(() => {
 const $ = id => document.getElementById(id);
 const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const f2 = v => (+v).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
 const pct = v => (v >= 0 ? '+' : '−') + Math.abs(v * 100).toFixed(2) + '%';
 const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
 const hhmmss = d => d.toLocaleTimeString('en-GB', {hour12: false});
 const COINS = ['BTC', 'ETH'];
 const T = {BTC: [], ETH: []};          // [ms, price] ticks
 const Q = {};                          // latest ticker message per coin (24h stats)
 let book = null, msgs = 0, rate = 0, snap = null, agents = null, wsUp = false;
 const dirty = new Set();
 // Every price point goes through here so the line never doubles back: drop bad numbers, keep time order,
 // and never place a point in the future (candle close times can be up to a minute ahead of "now").
 const okPt = p => Number.isFinite(p[0]) && Number.isFinite(p[1]) && p[1] > 0;
 function addTick(k, t, v){
  const p = [Math.min(t, Date.now()), +v]; if (!okPt(p)) return;
  const a = T[k], last = a.at(-1);
  if (last && p[0] <= last[0]) p[0] = last[0] + 1;   // clock wobble or a seeded candle ahead of us: keep order
  a.push(p); if (a.length > 6000) a.splice(0, 1000); dirty.add(k);
 }
 function mergeTicks(k, rows){
  const now = Date.now(), m = new Map();
  for (const p of T[k].concat(rows.map(r => [Math.min(+r[0], now), +r[1]]))) if (okPt(p)) m.set(p[0], p);
  T[k] = [...m.values()].sort((a, b) => a[0] - b[0]).slice(-6000); dirty.add(k);
 }
 const WAIT = {'fxT-BTC': 'Waiting for live BTC prices…', 'fxT-ETH': 'Waiting for live ETH prices…', 'fxBook': 'Waiting for the order book…', 'fxFeed': 'Waiting for market trades…'};
 for (const [id, t] of Object.entries(WAIT)) { const e = $(id); if (e) { e.classList.add('waiting'); e.dataset.wait = t; } }
 const ready = id => { const e = $(id); if (e && e.classList.contains('waiting')) e.classList.remove('waiting'); };
 setTimeout(() => { for (const id of Object.keys(WAIT)) { const e = $(id); if (e?.classList.contains('waiting')) e.dataset.wait = id === 'fxFeed' || id === 'fxBook'
   ? "This browser couldn't open Coinbase's live feed. Prices still update below." : 'Live prices unavailable right now. Retrying…'; } }, 12000);

 // ---------- console ----------
 const logEl = $('fxLog');
 function log(html){
  if (!logEl) return;
  const d = document.createElement('div'); d.innerHTML = `<span>${hhmmss(new Date())}</span> ${html}`;
  logEl.prepend(d); while (logEl.children.length > 40) logEl.lastChild.remove();
 }

 // ---------- tick charts ----------
 function drawTick(k){
  const el = $('fxT-' + k); if (!el) return;
  const cv = el.querySelector('canvas'), W = el.clientWidth, H = el.clientHeight, r = devicePixelRatio || 1;
  if (!W || !H) return;
  if (cv.width !== Math.round(W * r) || cv.height !== Math.round(H * r)) { cv.width = Math.round(W * r); cv.height = Math.round(H * r); }
  const g = cv.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
  const pts = T[k]; if (pts.length < 2) return; ready('fxT-' + k);
  const now = Date.now(), t0 = now - 60 * 60e3;
  const vis = pts.filter(p => p[0] >= t0); if (vis.length < 2) return;
  let lo = Infinity, hi = -Infinity; for (const [, v] of vis) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
  const pad = Math.max((hi - lo) * 0.12, hi * 0.0002); lo -= pad; hi += pad;
  const L = 4, R = 74, TP = 8, B = 18;
  const x = t => L + (t - t0) / (now - t0) * (W - L - R), y = v => TP + (hi - v) / (hi - lo) * (H - TP - B);
  const hot = css('--hot'), rule = css('--rule'), mut = css('--mut');
  g.font = '11px "JetBrains Mono", monospace'; g.textBaseline = 'middle';
  for (let i = 0; i <= 3; i++) { const v = lo + (hi - lo) * i / 3, yy = y(v); g.strokeStyle = rule; g.lineWidth = 1; g.beginPath(); g.moveTo(L, yy); g.lineTo(W - R, yy); g.stroke(); g.fillStyle = mut; g.fillText(f2(v), W - R + 6, yy); }
  for (let m = 0; m < 60; m += 15) { const xx = x(now - m * 60e3); g.fillStyle = mut; g.textAlign = 'center'; g.fillText(m ? `-${m}m` : 'now', Math.min(xx, W - R - 14), H - 7); }
  g.textAlign = 'left';
  // area
  const grd = g.createLinearGradient(0, TP, 0, H - B); grd.addColorStop(0, 'rgba(33,230,255,.28)'); grd.addColorStop(1, 'rgba(33,230,255,0)');
  g.beginPath(); vis.forEach(([t, v], i) => i ? g.lineTo(x(t), y(v)) : g.moveTo(x(t), y(v)));
  g.lineTo(x(vis[vis.length - 1][0]), H - B); g.lineTo(x(vis[0][0]), H - B); g.closePath(); g.fillStyle = grd; g.fill();
  // line with glow
  g.beginPath(); vis.forEach(([t, v], i) => i ? g.lineTo(x(t), y(v)) : g.moveTo(x(t), y(v)));
  g.strokeStyle = hot; g.lineWidth = 1.6; g.shadowColor = hot; g.shadowBlur = 10; g.stroke(); g.shadowBlur = 0;
  // last price marker
  const [lt, lv] = vis[vis.length - 1], ly = y(lv), lx = x(lt);
  g.setLineDash([3, 3]); g.strokeStyle = hot; g.globalAlpha = .6; g.beginPath(); g.moveTo(L, ly); g.lineTo(W - R, ly); g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
  const ph = (Math.sin(now / 250) + 1) / 2;
  g.fillStyle = `rgba(33,230,255,${.15 + .25 * ph})`; g.beginPath(); g.arc(lx, ly, 6 + 4 * ph, 0, 7); g.fill();
  g.fillStyle = hot; g.beginPath(); g.arc(lx, ly, 3, 0, 7); g.fill();
  g.fillStyle = hot; g.fillRect(W - R + 2, ly - 9, R - 2, 18); g.fillStyle = '#001018'; g.font = '600 11px "JetBrains Mono", monospace'; g.fillText(f2(lv), W - R + 6, ly);
 }
 function tickStats(k){
  const q = Q[k], el = $('fxS-' + k), px = $('fxP-' + k); if (!el) return;
  const last = T[k].length ? T[k][T[k].length - 1][1] : null;
  if (px && last) px.textContent = '$' + f2(last);
  if (!q) return;
  const ch = last / +q.open_24h - 1;
  el.innerHTML = `<span>24h <b class="${ch >= 0 ? 'pos' : 'neg'}">${pct(ch)}</b></span><span>High <b>$${f2(q.high_24h)}</b></span><span>Low <b>$${f2(q.low_24h)}</b></span><span>Vol <b>${(+q.volume_24h).toLocaleString('en-US', {maximumFractionDigits: 0})} ${k}</b></span><span>Spread <b>$${f2(Math.max(0, q.best_ask - q.best_bid))}</b></span>`;
 }

 // ---------- order book depth ----------
 function drawBook(){
  const el = $('fxBook'); if (!el || !book?.bids?.length || !book?.asks?.length) return; ready('fxBook');
  const cv = el.querySelector('canvas'), W = el.clientWidth, H = el.clientHeight, r = devicePixelRatio || 1;
  if (!W || !H) return;
  if (cv.width !== Math.round(W * r) || cv.height !== Math.round(H * r)) { cv.width = Math.round(W * r); cv.height = Math.round(H * r); }
  const g = cv.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
  const mid = (+book.bids[0][0] + +book.asks[0][0]) / 2, span = mid * 0.004;
  const cum = (side, dir) => { let c = 0; const out = []; for (const [p, s] of side) { const pp = +p; if (Math.abs(pp - mid) > span) break; c += +s; out.push([pp, c]); } return out; };
  const bids = cum(book.bids), asks = cum(book.asks), mx = Math.max(bids.at(-1)?.[1] || 0, asks.at(-1)?.[1] || 0) || 1;
  const B = 18, x = p => (p - (mid - span)) / (2 * span) * W, y = c => H - B - c / mx * (H - B - 8);
  const area = (pts, col, fill) => { if (!pts.length) return; g.beginPath(); g.moveTo(x(pts[0][0]), H - B); pts.forEach(([p, c]) => g.lineTo(x(p), y(c))); g.lineTo(x(pts.at(-1)[0]), H - B); g.closePath(); g.fillStyle = fill; g.fill();
   g.beginPath(); pts.forEach(([p, c], i) => i ? g.lineTo(x(p), y(c)) : g.moveTo(x(p), y(c))); g.strokeStyle = col; g.lineWidth = 1.5; g.shadowColor = col; g.shadowBlur = 8; g.stroke(); g.shadowBlur = 0; };
  area(bids, css('--good'), 'rgba(43,255,136,.14)'); area(asks, css('--bad'), 'rgba(255,61,110,.14)');
  g.strokeStyle = css('--hot'); g.setLineDash([2, 3]); g.beginPath(); g.moveTo(W / 2, 4); g.lineTo(W / 2, H - B); g.stroke(); g.setLineDash([]);
  g.font = '11px "JetBrains Mono", monospace'; g.fillStyle = css('--mut'); g.textBaseline = 'middle';
  g.textAlign = 'left'; g.fillText('$' + f2(mid - span), 2, H - 7); g.textAlign = 'right'; g.fillText('$' + f2(mid + span), W - 2, H - 7);
  g.textAlign = 'center'; g.fillStyle = css('--hot'); g.fillText('mid $' + f2(mid), W / 2, H - 7);
  const bsum = bids.at(-1)?.[1] || 0, asum = asks.at(-1)?.[1] || 0;
  $('fxBookH').innerHTML = `BTC depth ±0.4% <b><span class="pos">${bsum.toFixed(2)}</span> / <span class="neg">${asum.toFixed(2)}</span> BTC</b>`;
 }
 async function pollBook(){
  if (src === 'Kraken') return;
  try { const r = await fetch('https://api.exchange.coinbase.com/products/BTC-USD/book?level=2'); if (r.ok) { book = await r.json(); dirty.add('book'); } } catch (e) {}
 }

 // ---------- trade feed ----------
 const feedEl = $('fxFeed'); let feedQ = [];
 function pushTrade(m){
  const k = m.product_id.split('-')[0], px = +m.price, sz = +m.size, usd = px * sz;
  const side = m.side === 'sell' ? 'BUY' : 'SELL';      // Coinbase reports the maker side; the taker did the opposite
  feedQ.push({k, px, sz, usd, side, t: new Date(m.time)});
  if (usd >= 250000) log(`<b>large print</b> ${k} ${side} ${sz.toFixed(4)} @ $${f2(px)} ($${Math.round(usd).toLocaleString('en-US')})`);
 }
 function flushFeed(){
  if (!feedEl || !feedQ.length) return; ready('fxFeed');
  const batch = feedQ.slice(-6); feedQ = [];
  for (const t of batch) { const d = document.createElement('div'); if (t.usd >= 50000) d.className = 'big';
   d.innerHTML = `<span>${hhmmss(t.t)}</span><span class="${t.side === 'BUY' ? 'b' : 's'}">${t.k}&nbsp;${t.side}</span><span>$${f2(t.px)}</span><span style="text-align:right">${t.sz.toFixed(5)}</span>`; feedEl.prepend(d); }
  while (feedEl.children.length > 40) feedEl.lastChild.remove();
 }
 setInterval(flushFeed, 250);

 // ---------- websockets: Coinbase first, Kraken if Coinbase's feed can't be reached ----------
 let ws, src = 'Coinbase', gotTick = false, kbook = null;
 const setSrc = n => { src = n; const e = $('fxSrc'); if (e) e.textContent = n.toUpperCase(); const e2 = $('fxSrc2'); if (e2) e2.textContent = n === 'Kraken' ? "Kraken (Coinbase's live feed isn't reachable from this browser)" : n; };
 function connect(){
  gotTick = false;
  try { ws = new WebSocket('wss://ws-feed.exchange.coinbase.com'); } catch (e) { connectKraken(); return; }
  const giveUp = setTimeout(() => { if (!gotTick) { log('<b>feed</b> Coinbase feed not reachable from this browser · switching to Kraken'); try { ws.onclose = null; ws.close(); } catch (_) {} connectKraken(); } }, 7000);
  ws.onopen = () => { ws.send(JSON.stringify({type: 'subscribe', product_ids: ['BTC-USD', 'ETH-USD'], channels: ['ticker', 'matches']})); };
  ws.onmessage = e => { msgs++; let m; try { m = JSON.parse(e.data); } catch (_) { return; }
   const k = (m.product_id || '').split('-')[0]; if (!T[k]) return;
   if (!gotTick && (m.type === 'ticker' || m.type === 'match')) { gotTick = true; wsUp = true; clearTimeout(giveUp); setSrc('Coinbase'); log('<b>feed</b> connected to Coinbase · channels ticker, matches'); }
   if (m.type === 'ticker') { Q[k] = m; addTick(k, Date.now(), m.price); }
   else if (m.type === 'match') pushTrade(m); };
  ws.onerror = () => {};
  ws.onclose = () => { clearTimeout(giveUp); if (wsUp) log('<b>feed</b> disconnected, retrying in 10s'); wsUp = false; if (gotTick) setTimeout(connect, 10000); else connectKraken(); pollTicker(); };
 }
 function connectKraken(){
  if (ws && ws._kraken && ws.readyState < 2) return;
  try { ws = new WebSocket('wss://ws.kraken.com/v2'); ws._kraken = true; } catch (e) { return; }
  const SYM = {'BTC/USD': 'BTC', 'ETH/USD': 'ETH'}, syms = Object.keys(SYM);
  ws.onopen = () => {
   for (const params of [{channel: 'ticker', symbol: syms}, {channel: 'trade', symbol: syms}, {channel: 'ohlc', symbol: syms, interval: 1}, {channel: 'book', symbol: ['BTC/USD'], depth: 100}])
    ws.send(JSON.stringify({method: 'subscribe', params}));
  };
  ws.onmessage = e => { msgs++; let m; try { m = JSON.parse(e.data); } catch (_) { return; }
   if (!m.channel || !Array.isArray(m.data)) return;
   if (!wsUp && m.channel !== 'heartbeat' && m.channel !== 'status') { wsUp = true; setSrc('Kraken'); log('<b>feed</b> connected to Kraken · channels ticker, trade, ohlc, book'); }
   if (m.channel === 'ticker') for (const d of m.data) { const k = SYM[d.symbol]; if (!k) continue;
    Q[k] = {open_24h: d.last / (1 + d.change_pct / 100), high_24h: d.high, low_24h: d.low, volume_24h: d.volume, best_bid: d.bid, best_ask: d.ask};
    addTick(k, Date.now(), d.last); }
   else if (m.channel === 'trade') for (const d of m.data) { const k = SYM[d.symbol]; if (!k) continue;
    // Kraken reports the taker side; pushTrade expects Coinbase's maker side, so flip it
    pushTrade({product_id: k + '-USD', price: d.price, size: d.qty, side: d.side === 'buy' ? 'sell' : 'buy', time: d.timestamp}); }
   else if (m.channel === 'ohlc' && m.type === 'snapshot') { for (const k of COINS) {
    const rows = m.data.filter(d => SYM[d.symbol] === k).map(d => [Date.parse(d.interval_begin) + 60e3, +d.close]).filter(r => r[0] > hourAgo());
    if (rows.length && T[k].filter(r => r[0] > hourAgo()).length < rows.length) { mergeTicks(k, rows); log(`<b>history</b> ${k} · ${rows.length} one-minute candles loaded`); } } }
   else if (m.channel === 'book') for (const d of m.data) {
    if (m.type === 'snapshot' || !kbook) kbook = {b: new Map(), a: new Map()};
    for (const [side, key] of [['bids', 'b'], ['asks', 'a']]) for (const l of d[side] || []) { if (+l.qty === 0) kbook[key].delete(+l.price); else kbook[key].set(+l.price, +l.qty); }
    book = {bids: [...kbook.b].sort((x, y) => y[0] - x[0]), asks: [...kbook.a].sort((x, y) => x[0] - y[0])}; dirty.add('book'); }
  };
  ws.onerror = () => {};
  ws.onclose = () => { if (wsUp) log('<b>feed</b> Kraken disconnected, retrying in 10s'); wsUp = false; setTimeout(connectKraken, 10000); pollTicker(); };
 }
 async function pollTicker(){   // fallback when the socket is down
  for (const k of COINS) {
   try { const r = await fetch(`https://api.exchange.coinbase.com/products/${k}-USD/ticker`); if (r.ok) { const j = await r.json(); addTick(k, Date.now(), j.price); continue; } } catch (e) {}
   try { const r = await fetch(`https://api.coinbase.com/v2/prices/${k}-USD/spot`); if (r.ok) { const j = await r.json(); addTick(k, Date.now(), j.data.amount); } } catch (e) {}
  }
 }
 setInterval(() => { if (!wsUp || !T.BTC.length) pollTicker(); }, 10000); pollTicker();

 // seed the last hour with real 1-minute candles so the charts are full on load.
 // Coinbase first, then Kraken (same exchange as the backup live feed), then CoinGecko's 5-minute prices.
 const hourAgo = () => Date.now() - 61 * 60e3;
 const fetch4 = u => fetch(u, {signal: AbortSignal.timeout(4000)});   // a blocked site can hang for 20s+; give up fast
 const HIST = [
  ['Coinbase', 'one-minute candles', async k => { const r = await fetch4(`https://api.exchange.coinbase.com/products/${k}-USD/candles?granularity=60`); if (!r.ok) return [];
    return (await r.json()).map(c => [c[0] * 1000 + 60e3, +c[4]]); }],
  ['Kraken', 'one-minute candles', async k => { const r = await fetch4(`https://api.kraken.com/0/public/OHLC?pair=${k === 'BTC' ? 'XBT' : k}USD&interval=1`); if (!r.ok) return [];
    const res = (await r.json()).result || {}, key = Object.keys(res).find(x => x !== 'last'); return key ? res[key].map(c => [c[0] * 1000 + 60e3, +c[4]]) : []; }],
  ['CoinGecko', 'five-minute points', async k => { const r = await fetch4(`https://api.coingecko.com/api/v3/coins/${k === 'BTC' ? 'bitcoin' : 'ethereum'}/market_chart?vs_currency=usd&days=1`); if (!r.ok) return [];
    return (await r.json()).prices || []; }],
 ];
 async function seed(){
  await Promise.all(COINS.map(async k => { for (const [name, what, get] of HIST) {
   let rows = []; try { rows = (await get(k)).filter(r => r[0] > hourAgo()); } catch (e) {}
   if (rows.length < 5) continue;
   mergeTicks(k, rows); log(`<b>history</b> ${k} · ${rows.length} ${what} loaded from ${name}`); return;
  } }));
 }

 // ---------- bot + agents ----------
 async function loadBot(){
  try {
   const r = await fetch('data/snapshot.json?t=' + Date.now(), {cache: 'no-store'}); if (!r.ok) return; const s = await r.json();
   const first = !snap || snap.updated_utc !== s.updated_utc; snap = s;
   if (first) { const tgt = Object.entries(s.coins).filter(([, c]) => c.target > .001).map(([k, c]) => Math.round(c.target * 100) + '% ' + k).join(' + ') || '100% cash';
    log(`<b>bot</b> snapshot ${s.updated_utc.slice(11, 16)} UTC · target ${esc(tgt)} · tilt ${esc(s.tilt)}`);
    for (const k of COINS) { const c = s.coins[k]; log(`<b>signal</b> ${k} ${c.above ? 'above' : 'below'} ${s.params.sma}d avg ($${f2(c.sma)}) → ${c.above ? 'trend ON' : 'trend OFF'}`); }
    if (s.memory?.fear_greed) log(`<b>sentiment</b> Fear &amp; Greed ${esc(s.memory.fear_greed.value)} (${esc(s.memory.fear_greed.label)})`); }
  } catch (e) {}
  try {
   const r = await fetch('data/agents.json?t=' + Date.now(), {cache: 'no-store'}); if (!r.ok) return; const d = await r.json();
   const firstA = !agents; agents = d;
   if (firstA) { const A = Object.values(d.agents || {}); const inv = A.filter(a => a.signal === 'in').length;
    log(`<b>agents</b> ${A.length} online · ${inv} invested · ${A.length - inv} in cash`); }
  } catch (e) {}
 }

 // ---------- ticker tape ----------
 function tape(){
  const el = $('tapeTrack'); if (!el) return;
  const items = [];
  for (const k of COINS) { const last = T[k].at(-1)?.[1] || snap?.coins?.[k]?.price; const q = Q[k];
   if (last) items.push(`<span>${k}/USD</span> <b>$${f2(last)}</b>` + (q ? ` <b class="${last / q.open_24h >= 1 ? 'pos' : 'neg'}">${pct(last / q.open_24h - 1)}</b>` : '')); }
  const b = T.BTC.at(-1)?.[1], e = T.ETH.at(-1)?.[1]; if (b && e) items.push(`<span>ETH/BTC</span> <b>${(e / b).toFixed(5)}</b>`);
  if (snap) { const tgt = Object.entries(snap.coins).filter(([, c]) => c.target > .001).map(([k, c]) => Math.round(c.target * 100) + '% ' + k).join(' ') || '100% CASH';
   items.push(`<span>BOT TARGET</span> <b style="color:var(--hot)">${esc(tgt)}</b>`);
   items.push(`<span>BOT ACCOUNT</span> <b>$${f2(window.TT?.bot?.()?.value ?? snap.account.value)}</b>`);
   if (snap.memory?.fear_greed) items.push(`<span>FEAR&amp;GREED</span> <b>${esc(snap.memory.fear_greed.value)} ${esc(snap.memory.fear_greed.label)}</b>`); }
  if (agents) { const A = Object.values(agents.agents || {}); items.push(`<span>AGENTS INVESTED</span> <b>${A.filter(a => a.signal === 'in').length}/${A.length}</b>`); }
  items.push(`<span>FEED</span> <b class="${wsUp ? 'pos' : 'neg'}">${wsUp ? rate + ' msg/s' : 'offline'}</b>`);
  const n = new Date(), nxt = Date.UTC(n.getUTCFullYear(), n.getUTCMonth(), n.getUTCDate() + 1); const m = Math.round((nxt - n) / 60000);
  items.push(`<span>NEXT DAILY CLOSE</span> <b>${Math.floor(m / 60)}h ${String(m % 60).padStart(2, '0')}m</b>`);
  const g = '<div class="grp">' + items.map(h => `<div class="it">${h}</div>`).join('') + '</div>'; el.innerHTML = g + g;
 }

 // ---------- loop ----------
 let lastRate = Date.now(), beat = 0;
 setInterval(() => { rate = Math.round(msgs * 1000 / (Date.now() - lastRate)); msgs = 0; lastRate = Date.now(); tape();
  if (++beat % 30 === 0 && wsUp) log(`<b>heartbeat</b> feed ${rate} msg/s · BTC ${T.BTC.length} ticks · ETH ${T.ETH.length} ticks buffered`); }, 1000);
 function frame(){
  for (const k of COINS) { drawTick(k); if (dirty.has(k)) tickStats(k); }   // redraw every frame for the pulsing marker
  if (dirty.has('book')) drawBook();
  dirty.clear(); requestAnimationFrame(frame);
 }
 const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
 if (reduce) setInterval(() => { COINS.forEach(k => { drawTick(k); tickStats(k); }); drawBook(); }, 1000); else requestAnimationFrame(frame);
 addEventListener('resize', () => { COINS.forEach(drawTick); drawBook(); });

 log('<b>boot</b> terminal online');
 seed(); connect(); pollBook(); setInterval(pollBook, 4000); loadBot(); setInterval(loadBot, 5 * 60e3);
})();
