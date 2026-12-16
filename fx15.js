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

 // Kalshi's own 15-minute up/down markets (KXBTC15M, KXETH15M): the target price each window is judged
 // against, and what YES (up) and NO (down) cost right now. Browsers can't ask Kalshi directly (Kalshi
 // refuses requests from other websites), so the desktop app fetches it live (every 3 s), and the website reads
 // the copy a GitHub server publishes every minute (kalshi-live.yml -> branch "kalshi-live", file live15.json),
 // then the hourly snapshot (data/kalshi/live15.json). If none has this window yet, the target is estimated from
 // Coinbase's price at the window's start (Kalshi's is the 60-second average of CF Benchmarks' index before it).
 const DESK = /^(127\.0\.0\.1|localhost)$/.test(location.hostname);
 const K = {data: null, at: 0, live: false, api: 0, off: 0};
 const RAW = 'https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/kalshi-live/live15.json';
 const API = 'https://api.github.com/repos/Michael6741/Michael6741.github.io/contents/live15.json?ref=kalshi-live';
 const ms = t => t ? Date.parse(t) : 0;
 async function loadK(){
  if (DESK) try {
   const r = await fetch('/_app/api/kalshi15', {cache: 'no-store'}), j = await r.json();
   if (r.ok && j.coins) { K.data = j; K.at = Date.now(); K.live = true; return; }
  } catch (e) {}
  // GitHub's API has the copy from the last minute but allows 60 reads an hour per visitor, so ask it every 90 s;
  // the raw file below is free but GitHub's cache can hold it for up to 5 minutes.
  const t = Date.now();
  if (!K.live && t - K.api >= 90e3 && t > K.off) try {
   K.api = t;
   const r = await fetch(API, {cache: 'no-store', headers: {Accept: 'application/vnd.github.raw+json'}});
   if (r.status === 403 || r.status === 429) K.off = t + 15 * 60e3;
   const j = r.ok ? await r.json() : null; if (j?.coins && ms(j.updated) > K.at) { K.data = j; K.at = ms(j.updated); }
  } catch (e) {}
  if (Date.now() - K.at < 75e3) return;
  for (const u of [RAW, 'data/kalshi/live15.json']) try {   // newest copy wins
   const r = await fetch(u + '?t=' + Math.floor(Date.now() / 30e3), {cache: 'no-store'}); if (!r.ok) throw 0;
   const j = await r.json(); if (j.coins && ms(j.updated) > (K.live ? Infinity : K.at)) { K.data = j; K.at = ms(j.updated); K.live = false; }
   if (Date.now() - K.at < 10 * 60e3) return;
  } catch (e) {}
 }
 // Kalshi's market for the window that starts at `start` (ms), and the settled ones before it
 const kOpen = (k, start) => (K.data?.coins?.[k]?.open || []).find(w => ms(w.open) === start) || null;
 const kDone = k => K.data?.coins?.[k]?.settled || [];
 const cents = v => v == null ? '–' : Math.round(v * 100) + '¢';
 // The bot's pick uses the rules that are switched on right now in data/kalshi/rules15.json, which
 // bot/kalshi15_learn.py keeps up to date: it records every pick and how it turned out, retires rules that lose,
 // and once a week re-tests everything and switches on new rules that pass. Each rule: "after m minutes, buy the
 // side whose price is between lo and hi". Paper only.
 const FW = {data: null};
 async function loadFwd(){ try { const r = await fetch('data/kalshi/rules15.json?t=' + Math.floor(Date.now() / 300e3)); if (r.ok) FW.data = await r.json(); } catch (e) {} }
 const activeRules = k => (FW.data?.rules || []).filter(r => r.coin === k && r.status === 'active' && r.kind === 'band').sort((a, b) => a.m - b.m || a.lo - b.lo);
 const c1 = v => Math.round(v * 1000) / 10;
 const record = r => { const sc = r.score || {}; return sc.n ? `this rule so far: ${sc.n} paper picks, ${Math.round((sc.win_rate || 0) * 100)}% won, ${sc.profit >= 0 ? '+' : '−'}P$${Math.abs(sc.profit).toFixed(2)}` : 'this rule has no picks yet'; };
 function botPick(k, kw, start, now){
  const el = (now - start) / 60e3, rules = activeRules(k);
  if (!FW.data) return {title: 'Loading rules…', why: ''};
  if (!rules.length) return {title: 'NO BET', why: 'No rule is switched on for this coin right now: every one tried so far lost or looked like luck.'};
  if (!kw || kw.yes_ask == null || kw.yes_bid == null) return {title: 'Waiting for Kalshi', why: 'No Kalshi prices for this window yet.'};
  const ya = kw.yes_ask, na = kw.no_ask ?? 1 - kw.yes_bid;
  for (const r of rules) if (el >= r.m && el < r.m + 1)
   for (const [side, px] of [['YES (over)', ya], ['NO (under)', na]])
    if (px >= r.lo && px < r.hi) return {side, title: `BET ${side} at ${cents(px)}`,
     why: `Rule: ${r.name.toLowerCase()}. ${px >= 0.85 ? `${side.startsWith('YES') ? 'Over' : 'Under'} is the strong favourite with ${Math.ceil(15 - el)} min left.` : `This is the underdog side.`} A win pays $1 per contract (+${Math.round((1 - px) * 100)}¢ minus Kalshi's fee); a loss costs ${cents(px)}. ${record(r)[0].toUpperCase() + record(r).slice(1)}.`};
  const next = rules.map(r => r.m).filter(m => m > el).sort((a, b) => a - b)[0];
  const list = rules.map(r => `after ${r.m} min if a side costs ${c1(r.lo)}–${c1(r.hi)}¢`).join('; ');
  return {title: next != null ? 'NO BET yet' : 'NO BET', why: (next != null ? `Next check at ${hm(start + next * 60e3)}. ` : `Nothing matched in this window. `) + `Rules on now (${rules.length}): ${list}.`};
 }
 function fwdText(k){
  const rs = (FW.data?.rules || []).filter(r => r.coin === k && r.since >= '2026-12-16'), n = rs.reduce((a, r) => a + (r.score?.n || 0), 0), p = rs.reduce((a, r) => a + (r.score?.profit || 0), 0);
  return n ? ` All ${k} picks so far: ${n}, ${p >= 0 ? '+' : '−'}P$${Math.abs(p).toFixed(2)}.` : '';
 }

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
  if (mode === 15) {   // Kalshi's target for the open window: the line the price has to end at or over
   const kw = kOpen(k, rows.at(-1)[0]), tv = kw?.target || rows.at(-1)[1];
   if (tv > lo && tv < hi) { const ty = y(tv), x0 = x(Math.max(0, n - 9)), ink = css('--ink') || '#fff';
    g.setLineDash([6, 3]); g.strokeStyle = ink; g.globalAlpha = .75; g.lineWidth = 1.25; g.beginPath(); g.moveTo(x0, ty); g.lineTo(W - R, ty); g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
    g.font = '600 10px "JetBrains Mono", monospace'; g.textAlign = 'right'; g.fillStyle = ink; g.fillText(`Over/under line${kw?.target ? '' : ' ≈'}`, x0 - 4, ty); }
  }
  const lv = rows.at(-1)[4], ly = y(lv);
  g.setLineDash([3, 3]); g.strokeStyle = hot; g.globalAlpha = .6; g.beginPath(); g.moveTo(L, ly); g.lineTo(W - R, ly); g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
  g.fillStyle = hot; g.fillRect(W - R + 2, ly - 9, R - 2, 18); g.fillStyle = '#001018'; g.font = '600 11px "JetBrains Mono", monospace'; g.textAlign = 'left'; g.fillText(f2(lv), W - R + 6, ly);
 }

 function panel(k){
  const cur = live(k), rows = C[k], M = MODES[mode]; if (!cur) return;
  const now = Date.now(), end = cur[0] + M.ms, left = Math.max(0, end - now), mv = cur[4] / cur[1] - 1, up = cur[4] >= cur[1];
  const s = sigma(rows), rem = s ? s * Math.sqrt(Math.max(left, 1000) / M.ms) : null;
  // Kalshi's threshold for this window (15-minute mode only): exact when live, else estimated from Coinbase
  const kw = mode === 15 ? kOpen(k, cur[0]) : null, exact = !!kw?.target, base = exact ? kw.target : cur[1];
  const pUp = rem ? Phi(Math.log(cur[4] / base) / rem) : null;
  const mm = Math.floor(left / 60e3), ss = String(Math.floor(left / 1000) % 60).padStart(2, '0');
  $('w15H-' + k).innerHTML = `${k} · ${M.label} window ${hm(cur[0])}–${hm(end)} <b>${mm}:${ss} left</b>`;
  const ch = pUp == null ? '…' : Math.min(99, Math.max(1, Math.round(pUp * 100))) + '%', kk = $('w15K-' + k);
  if (mode === 15) {
   const d = cur[4] - base, over = d >= 0;
   $('w15N-' + k).innerHTML = `<div><span>Over/under line${exact ? '' : ' ≈'}</span><b>$${f2(base)}</b></div><div><span>Price now</span><b>$${f2(cur[4])}</b></div>`
    + `<div class="big"><span>Right now</span><b class="${over ? 'pos' : 'neg'}">${over ? '▲ OVER' : '▼ UNDER'} by $${f2(Math.abs(d))}</b></div>`;
   let h = '';
   if (kw && kw.yes_bid != null && kw.yes_ask != null) {
    const pOver = Math.round((kw.yes_bid + kw.yes_ask) / 2 * 100), noAsk = kw.no_ask ?? 1 - kw.yes_bid;
    h += `<div class="kodds"><span>Kalshi's odds</span><div class="kbar"><i class="pos" style="width:${pOver}%">${pOver >= 12 ? pOver + '% over' : ''}</i><i class="neg" style="width:${100 - pOver}%">${pOver <= 88 ? (100 - pOver) + '% under' : ''}</i></div>`
     + `<span class="kcost">YES (over) costs <b>${cents(kw.yes_ask)}</b> · NO (under) costs <b>${cents(noAsk)}</b></span></div>`;
   } else h += `<div class="kodds"><span>Kalshi's odds for this window haven't arrived yet (they refresh every minute). The line ≈ Coinbase's price at ${hm(cur[0])}.</span></div>`;
   const pk = botPick(k, kw, cur[0], now);
   h += `<div class="kpick ${pk.side ? 'go' : ''}"><div><span>Bot's pick</span><b>${pk.title}</b></div><p>${pk.why}</p>`
    + `<p class="fine">Paper only, nothing is bet. The rules change as the bot learns (re-tested weekly, losers retired); in our tests none has beaten luck yet.${fwdText(k)}</p></div>`;
   const done = kDone(k).slice(-12);
   if (done.length) h += `<div class="kh"><span>Last ${done.length} windows</span> ` + done.map(w => { const u = w.result === 'yes';
     return `<i class="${u ? 'pos' : 'neg'}" title="${hm(ms(w.open))}: line $${f2(w.target)}, ended $${f2(w.final)}">${u ? '▲' : '▼'}</i>`; }).join('') + ` <span>(oldest → newest)</span></div>`;
   if (kk) kk.innerHTML = h;
  } else {
   $('w15N-' + k).innerHTML = `<div><span>Started at</span><b>$${f2(cur[1])}</b></div><div><span>Now</span><b>$${f2(cur[4])}</b></div>`
    + `<div><span>So far</span><b class="${up ? 'pos' : 'neg'}">${pct(mv)} ${up ? '▲ up' : '▼ down'}</b></div>`
    + `<div><span>Chance it ends up</span><b>${ch}</b></div>`;
   if (kk) kk.innerHTML = '';
  }
  const done = rows.slice(0, -1), ups = done.filter(c => c[4] >= c[1]).length, span = mode === 60 ? '48h' : '24h';
  const avg = done.length ? done.reduce((a, c) => a + Math.abs(c[4] / c[1] - 1), 0) / done.length : 0;
  const big = done.reduce((b, c) => Math.abs(c[4] / c[1] - 1) > Math.abs(b) ? c[4] / c[1] - 1 : b, 0);
  let streak = 0; for (let i = done.length - 1; i >= 0 && (done[i][4] >= done[i][1]) === (done.at(-1)[4] >= done.at(-1)[1]); i--) streak++;
  const kd = mode === 15 ? kDone(k).filter(w => ms(w.close) > now - 24 * 3600e3) : [], kup = kd.filter(w => w.result === 'yes').length;
  const ktxt = kd.length ? `<span>Kalshi results, last 24h: <b><span class="pos">${kup} up</span> / <span class="neg">${kd.length - kup} down</span></b></span>` : '';
  $('w15S-' + k).innerHTML = mode === 15 || !done.length ? ktxt : `<span>Last ${span} <b><span class="pos">${ups} up</span> / <span class="neg">${done.length - ups} down</span></b></span><span>Typical move <b>±${(avg * 100).toFixed(2)}%</b></span><span>Biggest <b class="${big >= 0 ? 'pos' : 'neg'}">${pct(big)}</b></span><span>Streak <b>${streak} ${done.at(-1)[4] >= done.at(-1)[1] ? 'up' : 'down'}</b></span>` + ktxt;
  // freshness: when the price shown was last updated, and where from
  const fr = $('w15U-' + k), at = Math.max(window.FX?.at?.(k) || 0, got[k]);
  if (fr && at) { const age = Math.max(0, Math.round((now - at) / 1000)); fr.className = 'fresh' + (age > 30 ? ' old' : '');
   fr.textContent = `Price updated ${hms(at)} · ${age}s ago · ${window.FX?.live?.() ? window.FX.src() + ' live stream' : 'Coinbase, every 5s'}`
   + (mode !== 15 ? '' : K.live ? ` · Kalshi live, ${Math.max(0, Math.round((now - K.at) / 1000))}s ago` : K.at ? ` · Kalshi as of ${hms(K.at)}, ${Math.max(0, Math.round((now - K.at) / 1000))}s ago` : ''); }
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
 loadK(); setInterval(loadK, DESK ? 3e3 : 30e3);
 loadFwd(); setInterval(loadFwd, 300e3);
 setInterval(all, 1000);
 addEventListener('resize', () => COINS.forEach(draw));
 // a background tab gets its timers slowed down; catch up straight away when it is shown again
 document.addEventListener('visibilitychange', () => { if (!document.hidden) { refresh(); loadK(); } });
})();
