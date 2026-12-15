// 15-minute and 1-hour windows for Bitcoin and Ether: real candles from Coinbase (Kraken, then CoinGecko,
// if Coinbase is unreachable), the window that is open right now, and the chance it ends above where it
// started. The open window follows the live price stream from fx.js every second; candles are re-downloaded
// every 20 seconds. Display only: nothing here trades or bets. The chance comes from how much the price has
// been moving (volatility), not from guessing direction, which our forecast lab found is a coin flip.
(() => {
 const $ = id => document.getElementById(id);
 const COINS = ['BTC', 'ETH'];
 const MODES = {15: {ms: 15 * 60e3, n: 96, label: '15-minute', every: 6 * 3600e3},     // 96 windows = 24 hours
                60: {ms: 60 * 60e3, n: 48, label: '1-hour', every: 12 * 3600e3}};      // 48 windows = 2 days
 let mode = +(localStorage.getItem('tt-window') || 15); if (!MODES[mode]) mode = 15;
 const C = {BTC: [], ETH: []};                                      // [startMs, open, high, low, close], oldest first
 const got = {BTC: 0, ETH: 0};                                      // when candles were last downloaded
 const f2 = v => (+v).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
 const pct = v => (v >= 0 ? '+' : '−') + Math.abs(v * 100).toFixed(2) + '%';
 const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
 const hm = ms => new Date(ms).toLocaleTimeString([], {hour: 'numeric', minute: '2-digit'});
 const hms = ms => new Date(ms).toLocaleTimeString([], {hour: 'numeric', minute: '2-digit', second: '2-digit'});
 // standard normal CDF (Abramowitz-Stegun 7.1.26)
 const Phi = z => { const t = 1 / (1 + 0.3275911 * Math.abs(z) / Math.SQRT2), e = Math.exp(-z * z / 2);
  const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * e; return z >= 0 ? (1 + y) / 2 : (1 - y) / 2; };
 const wait = t => { for (const k of COINS) { const e = $('w15C-' + k); if (e) { e.classList.add('waiting'); e.dataset.wait = t.replace('{k}', k); } } };
 wait(`Loading {k} ${MODES[mode].label} candles…`);

 async function load(k){
  const M = MODES[mode], m = mode;
  try {
   const r = await fetch(`https://api.exchange.coinbase.com/products/${k}-USD/candles?granularity=${M.ms / 1000}`, {cache: 'no-store'}); if (!r.ok) throw 0;
   const rows = (await r.json()).map(c => [c[0] * 1000, +c[3], +c[2], +c[1], +c[4]]).sort((a, b) => a[0] - b[0]);
   if (rows.length && m === mode) { C[k] = rows.slice(-M.n); got[k] = Date.now(); return; }
  } catch (e) {}
  try {   // fallback: Kraken's public candles
   const r = await fetch(`https://api.kraken.com/0/public/OHLC?pair=${k === 'BTC' ? 'XBTUSD' : 'ETHUSD'}&interval=${m}`, {cache: 'no-store'}); if (!r.ok) throw 0;
   const j = await r.json(), key = Object.keys(j.result || {}).find(x => x !== 'last');
   const rows = (j.result?.[key] || []).map(c => [c[0] * 1000, +c[1], +c[2], +c[3], +c[4]]);
   if (rows.length && m === mode) { C[k] = rows.slice(-M.n); got[k] = Date.now(); return; }
  } catch (e) {}
  try {   // last resort: CoinGecko's 5-minute prices for the last day (or hourly for 2 days), grouped into windows
   const r = await fetch(`https://api.coingecko.com/api/v3/coins/${k === 'BTC' ? 'bitcoin' : 'ethereum'}/market_chart?vs_currency=usd&days=${m === 60 ? 2 : 1}`); if (!r.ok) throw 0;
   const G = new Map();
   for (const [t, v] of (await r.json()).prices || []) { const s = Math.floor(t / M.ms) * M.ms, c = G.get(s);
    if (!c) G.set(s, [s, v, v, v, v]); else { c[2] = Math.max(c[2], v); c[3] = Math.min(c[3], v); c[4] = v; } }
   const rows = [...G.values()].sort((a, b) => a[0] - b[0]);
   if (rows.length && m === mode) { C[k] = rows.slice(-M.n); got[k] = Date.now(); return; }
   throw 0;
  } catch (e) {
   const el = $('w15C-' + k); if (el && !C[k].length) el.dataset.wait = 'Candles unavailable right now. Retrying…';
  }
 }

 // keep the open window up to date with the live price the Market pulse feed streams
 function live(k){
  const rows = C[k], M = MODES[mode]; if (!rows.length) return null;
  const now = Date.now(), start = Math.floor(now / M.ms) * M.ms, px = window.FX?.last?.(k), at = window.FX?.at?.(k) || 0;
  let cur = rows.at(-1);
  if (cur[0] < start) {                       // a new window opened since the last download
   if (!px) return null;
   cur = [start, cur[4], cur[4], cur[4], cur[4]]; rows.push(cur); if (rows.length > M.n) rows.shift();
  }
  // use the live price only if it is newer than the downloaded candles
  if (px && cur[0] === start && at >= got[k] - 30e3) { cur[4] = px; cur[2] = Math.max(cur[2], px); cur[3] = Math.min(cur[3], px); }
  return cur;
 }

 // how far one window typically moves (spread of log returns over the past windows)
 function sigma(rows){
  const r = rows.slice(0, -1).map(c => Math.log(c[4] / c[1])).filter(Number.isFinite); if (r.length < 8) return null;
  const m = r.reduce((a, b) => a + b, 0) / r.length; return Math.sqrt(r.reduce((a, b) => a + (b - m) ** 2, 0) / (r.length - 1));
 }

 function draw(k){
  const el = $('w15C-' + k), rows = C[k], M = MODES[mode]; if (!el || rows.length < 2) return; el.classList.remove('waiting');
  const cv = el.querySelector('canvas'), W = el.clientWidth, H = el.clientHeight, dpr = devicePixelRatio || 1; if (!W || !H) return;
  if (cv.width !== W * dpr) { cv.width = W * dpr; cv.height = H * dpr; }
  const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
  let lo = Infinity, hi = -Infinity; for (const c of rows) { lo = Math.min(lo, c[3]); hi = Math.max(hi, c[2]); }
  const pad = (hi - lo) * 0.08 || hi * 0.001; lo -= pad; hi += pad;
  const L = 4, R = 74, TP = 8, B = 18, n = rows.length, bw = (W - L - R) / M.n;
  const x = i => L + (M.n - n + i + .5) * bw, y = v => TP + (hi - v) / (hi - lo) * (H - TP - B);
  const xt = t => x(n - 1 - (rows.at(-1)[0] - t) / M.ms);
  const rule = css('--rule'), mut = css('--mut'), good = css('--good'), bad = css('--bad'), hot = css('--hot');
  g.font = '11px "JetBrains Mono", monospace'; g.textBaseline = 'middle';
  for (let i = 0; i <= 3; i++) { const v = lo + (hi - lo) * i / 3, yy = y(v); g.strokeStyle = rule; g.lineWidth = 1; g.beginPath(); g.moveTo(L, yy); g.lineTo(W - R, yy); g.stroke(); g.fillStyle = mut; g.textAlign = 'left'; g.fillText(f2(v), W - R + 6, yy); }
  // clock-time labels (your time) every 6 hours for 15-minute windows, every 12 hours for 1-hour windows
  g.textAlign = 'center'; g.fillStyle = mut;
  const off = new Date().getTimezoneOffset() * 60e3;
  for (let t = Math.ceil((rows[0][0] - off) / M.every) * M.every + off; t <= rows.at(-1)[0]; t += M.every) {
   const xx = xt(t); if (xx < L + 26 || xx > W - R - 26) continue;
   const d = new Date(t); g.fillText(d.getHours() === 0 ? d.toLocaleDateString([], {month: 'short', day: 'numeric'}) : hm(t), xx, H - 7);
  }
  rows.forEach((c, i) => {
   const up = c[4] >= c[1], col = up ? good : bad, xx = x(i), last = i === n - 1;
   g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 1;
   g.beginPath(); g.moveTo(xx, y(c[2])); g.lineTo(xx, y(c[3])); g.stroke();
   const top = y(Math.max(c[1], c[4])), h = Math.max(1, y(Math.min(c[1], c[4])) - top), w = Math.max(1, bw * .62);
   g.globalAlpha = last ? 1 : .85; g.fillRect(xx - w / 2, top, w, h); g.globalAlpha = 1;
   if (last) { g.strokeStyle = hot; g.lineWidth = 1.5; g.strokeRect(xx - w / 2 - 2, y(c[2]) - 2, w + 4, y(c[3]) - y(c[2]) + 4); }
  });
  const lv = rows.at(-1)[4], ly = y(lv);
  g.setLineDash([3, 3]); g.strokeStyle = hot; g.globalAlpha = .6; g.beginPath(); g.moveTo(L, ly); g.lineTo(W - R, ly); g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
  g.fillStyle = hot; g.fillRect(W - R + 2, ly - 9, R - 2, 18); g.fillStyle = '#001018'; g.font = '600 11px "JetBrains Mono", monospace'; g.textAlign = 'left'; g.fillText(f2(lv), W - R + 6, ly);
 }

 function panel(k){
  const cur = live(k), rows = C[k], M = MODES[mode]; if (!cur) return;
  const now = Date.now(), end = cur[0] + M.ms, left = Math.max(0, end - now), mv = cur[4] / cur[1] - 1, up = cur[4] >= cur[1];
  const s = sigma(rows), rem = s ? s * Math.sqrt(Math.max(left, 1000) / M.ms) : null;
  const pUp = rem ? Phi(Math.log(cur[4] / cur[1]) / rem) : null;
  const mm = Math.floor(left / 60e3), ss = String(Math.floor(left / 1000) % 60).padStart(2, '0');
  $('w15H-' + k).innerHTML = `${k} · ${M.label} window ${hm(cur[0])}–${hm(end)} <b>${mm}:${ss} left</b>`;
  $('w15N-' + k).innerHTML = `<div><span>Started at</span><b>$${f2(cur[1])}</b></div><div><span>Now</span><b>$${f2(cur[4])}</b></div>`
   + `<div><span>So far</span><b class="${up ? 'pos' : 'neg'}">${pct(mv)} ${up ? '▲ up' : '▼ down'}</b></div>`
   + `<div><span>Chance it ends up</span><b>${pUp == null ? '…' : Math.min(99, Math.max(1, Math.round(pUp * 100))) + '%'}</b></div>`;
  const done = rows.slice(0, -1), ups = done.filter(c => c[4] >= c[1]).length, span = mode === 60 ? '48h' : '24h';
  const avg = done.length ? done.reduce((a, c) => a + Math.abs(c[4] / c[1] - 1), 0) / done.length : 0;
  const big = done.reduce((b, c) => Math.abs(c[4] / c[1] - 1) > Math.abs(b) ? c[4] / c[1] - 1 : b, 0);
  let streak = 0; for (let i = done.length - 1; i >= 0 && (done[i][4] >= done[i][1]) === (done.at(-1)[4] >= done.at(-1)[1]); i--) streak++;
  $('w15S-' + k).innerHTML = done.length ? `<span>Last ${span} <b><span class="pos">${ups} up</span> / <span class="neg">${done.length - ups} down</span></b></span><span>Typical move <b>±${(avg * 100).toFixed(2)}%</b></span><span>Biggest <b class="${big >= 0 ? 'pos' : 'neg'}">${pct(big)}</b></span><span>Streak <b>${streak} ${done.at(-1)[4] >= done.at(-1)[1] ? 'up' : 'down'}</b></span>` : '';
  // freshness: when the price shown was last updated, and where from
  const fr = $('w15U-' + k), at = Math.max(window.FX?.at?.(k) || 0, got[k]);
  if (fr && at) { const age = Math.max(0, Math.round((now - at) / 1000)); fr.className = 'fresh' + (age > 30 ? ' old' : '');
   fr.textContent = `Price updated ${hms(at)} · ${age}s ago · ${window.FX?.live?.() ? window.FX.src() + ' live stream' : 'Coinbase, every 5s'}`; }
 }

 const all = () => COINS.forEach(k => { panel(k); draw(k); });
 async function refresh(){ await Promise.all(COINS.map(load)); all(); }
 function setMode(m){
  if (m === mode) return; mode = m; localStorage.setItem('tt-window', m); C.BTC = []; C.ETH = []; got.BTC = got.ETH = 0;
  document.querySelectorAll('#w15Mode button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.m === m));
  const h = $('w15T'); if (h) h.textContent = MODES[m].label.replace(/^./, c => c.toUpperCase()) + ' windows';
  wait(`Loading {k} ${MODES[m].label} candles…`); refresh();
 }
 document.querySelectorAll('#w15Mode button').forEach(b => { b.setAttribute('aria-pressed', +b.dataset.m === mode); b.onclick = () => setMode(+b.dataset.m); });
 { const h = $('w15T'); if (h) h.textContent = MODES[mode].label.replace(/^./, c => c.toUpperCase()) + ' windows'; }
 refresh(); setInterval(refresh, 20e3);
 setInterval(all, 1000);
 addEventListener('resize', () => COINS.forEach(draw));
 // a background tab gets its timers slowed down; catch up straight away when it is shown again
 document.addEventListener('visibilitychange', () => { if (!document.hidden) refresh(); });
})();
