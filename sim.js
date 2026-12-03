// Practice account: fake-money trading at live prices, saved in this browser only.
(() => {
 const KEY = 'tt-practice-v1', START = 10000, FEE = 0.001, SLIP = 0.0005, COINS = ['BTC', 'ETH'];
 const $ = id => document.getElementById(id);
 const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const usd = (v, d = 2) => (v < 0 ? '−' : '') + '$' + Math.abs(+v || 0).toLocaleString('en-US', {minimumFractionDigits: d, maximumFractionDigits: d});
 const sgn = v => (v >= 0 ? '+' : '−') + usd(Math.abs(v)).replace('−', '');
 const pct = v => (v >= 0 ? '+' : '−') + Math.abs(v * 100).toFixed(2) + '%';
 const fresh = () => ({cash: START, pos: {BTC: {qty: 0, cost: 0}, ETH: {qty: 0, cost: 0}}, realized: 0, fees: 0, trades: [], started: new Date().toISOString()});
 let A = fresh(), side = 'BUY', coin = 'BTC', saveOk = true;
 try { const raw = localStorage.getItem(KEY); if (raw) A = Object.assign(fresh(), JSON.parse(raw)); } catch (e) { saveOk = false; }
 const save = () => { try { localStorage.setItem(KEY, JSON.stringify(A)); } catch (e) { saveOk = false; } };
 const px = k => (window.TT ? TT.price(k) : 0);
 const value = () => A.cash + COINS.reduce((a, k) => a + A.pos[k].qty * px(k), 0);

 // Quote an order. BUY: amount = USD to spend incl. fee. SELL: amount = coin quantity.
 function quote(amount){
  const p = px(coin); if (!(p > 0) || !(amount > 0)) return null;
  if (side === 'BUY') {
   const fill = p * (1 + SLIP), qty = amount / (fill * (1 + FEE)), fee = qty * fill * FEE;
   return {p, fill, qty, fee, slip: qty * (fill - p), total: amount};
  }
  const fill = p * (1 - SLIP), qty = amount, gross = qty * fill, fee = gross * FEE;
  return {p, fill, qty, fee, slip: qty * (p - fill), total: gross - fee};
 }
 const amt = () => parseFloat(String($('simAmt').value).replace(/[$,\s]/g, ''));

 function renderTicket(){
  document.querySelectorAll('#simForm [data-side]').forEach(b => b.classList.toggle('on', b.dataset.side === side));
  document.querySelectorAll('#simForm [data-coin]').forEach(b => b.classList.toggle('on', b.dataset.coin === coin));
  $('simAmtLbl').textContent = side === 'BUY' ? 'Amount to spend (USD, fees included)' : `Amount to sell (${coin})`;
  $('simAmt').placeholder = side === 'BUY' ? '0.00' : '0.00000000';
  const a = amt(), q = quote(a), have = A.pos[coin].qty;
  let err = '';
  if (!(px(coin) > 0)) err = 'Waiting for a price…';
  else if (a > 0 && side === 'BUY' && a > A.cash + 1e-9) err = `Not enough cash (you have ${usd(A.cash)}).`;
  else if (a > 0 && side === 'SELL' && a > have + 1e-12) err = `You only have ${have.toFixed(8)} ${coin}.`;
  else if (a > 0 && q && q.total < 1) err = 'Minimum order is $1.';
  $('simPrev').innerHTML = q ? [
   ['Live price', usd(q.p)], ['Your fill price', usd(q.fill)], [side === 'BUY' ? 'You get' : 'You sell', q.qty.toFixed(8) + ' ' + coin],
   ['Fee (0.10%)', usd(q.fee)], ['Slippage (0.05%)', usd(q.slip)], [side === 'BUY' ? 'Total cost' : 'You receive', usd(q.total)]
  ].map(([k, v]) => `<span>${k}</span><b>${esc(v)}</b>`).join('') : `<span>Live price</span><b>${px(coin) > 0 ? usd(px(coin)) : '…'}</b>`;
  $('simGo').textContent = (side === 'BUY' ? 'Buy ' : 'Sell ') + coin;
  $('simGo').disabled = !q || !!err;
  if (err && a > 0) msg(err, true); else if ($('simMsg').dataset.err) msg('');
 }
 function msg(t, err){ const m = $('simMsg'); m.textContent = t; m.style.color = err ? 'var(--bad)' : ''; m.dataset.err = err ? '1' : ''; }

 function renderAccount(){
  const v = value(), pl = v - START, bot = window.TT?.bot?.(), botPl = bot ? bot.value / (bot.start || START) - 1 : null;
  $('simFigs').innerHTML = [
   [usd(v), 'your account value, live'],
   [sgn(pl), 'your profit/loss (' + pct(pl / START) + ')'],
   [usd(A.cash), 'cash available'],
   [botPl === null ? '…' : pct(pl / START - botPl), botPl === null ? 'vs the bot' : `vs the bot (bot ${pct(botPl)})`]
  ].map(([b, s]) => `<div class="fg"><b class="mono">${esc(b)}</b><span>${esc(s)}</span></div>`).join('');
  const rows = COINS.filter(k => A.pos[k].qty > 1e-12).map(k => {
   const P = A.pos[k], mv = P.qty * px(k), avg = P.cost / P.qty, u = mv - P.cost;
   return `<tr><td>${k}</td><td>${P.qty.toFixed(8)}</td><td>${usd(avg)}</td><td>${usd(px(k))}</td><td>${usd(mv)}</td><td class="${u >= 0 ? 'pos' : 'neg'}">${sgn(u)} (${pct(u / P.cost)})</td></tr>`; });
  $('simPos').innerHTML = rows.length
   ? `<table><tr><th>Coin</th><th>Quantity</th><th>Avg cost</th><th>Price</th><th>Value</th><th>Unrealized P/L</th></tr>${rows.join('')}</table><p class="note">Realized P/L ${sgn(A.realized)} · fees and slippage paid ${usd(A.fees)}</p>`
   : `<div class="empty">No open positions. You're all in cash.${A.realized || A.fees ? ` Realized P/L ${sgn(A.realized)}, fees and slippage paid ${usd(A.fees)}.` : ''}</div>`;
  $('simTrades').innerHTML = A.trades.length
   ? `<table><tr><th>When</th><th>Side</th><th>Coin</th><th>Quantity</th><th>Fill</th><th>Total</th><th>Fee + slip.</th><th>P/L</th></tr>${A.trades.slice().reverse().slice(0, 100).map(t =>
     `<tr><td>${esc(new Date(t.time).toLocaleString('en-US', {month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', second: '2-digit'}))}</td><td class="${t.side === 'BUY' ? 'pos' : 'neg'}">${t.side}</td><td>${t.coin}</td><td>${(+t.qty).toFixed(8)}</td><td>${usd(t.fill)}</td><td>${usd(t.total)}</td><td>${usd(t.fee + t.slip)}</td><td>${t.side === 'SELL' ? `<span class="${t.pl >= 0 ? 'pos' : 'neg'}">${sgn(t.pl)}</span>` : ''}</td></tr>`).join('')}</table>`
   : `<div class="empty">No trades yet. Place an order on the left.</div>`;
  if (!saveOk) msg("Your browser isn't letting this page save, so your account will reset when you leave.", true);
 }

 function place(e){
  e.preventDefault();
  let a = amt(); const P = A.pos[coin];
  if (side === 'SELL' && Math.abs(a - P.qty) < 1e-9) a = P.qty;        // treat "Max" exactly
  if (side === 'BUY' && Math.abs(a - A.cash) < 0.005) a = A.cash;
  const q = quote(a); if (!q) return;
  if (side === 'BUY') {
   if (a > A.cash + 1e-9) return;
   A.cash -= q.total; P.qty += q.qty; P.cost += q.total;
   A.trades.push({time: new Date().toISOString(), side, coin, qty: q.qty, price: q.p, fill: q.fill, total: q.total, fee: q.fee, slip: q.slip});
   msg(`Bought ${q.qty.toFixed(8)} ${coin} at ${usd(q.fill)}.`);
  } else {
   if (a > P.qty + 1e-12) return;
   const basis = P.cost * (q.qty / P.qty), pl = q.total - basis;
   A.cash += q.total; P.cost -= basis; P.qty -= q.qty; if (P.qty < 1e-12) { P.qty = 0; P.cost = 0; }
   A.realized += pl;
   A.trades.push({time: new Date().toISOString(), side, coin, qty: q.qty, price: q.p, fill: q.fill, total: q.total, fee: q.fee, slip: q.slip, pl});
   msg(`Sold ${q.qty.toFixed(8)} ${coin} at ${usd(q.fill)} for ${sgn(pl)}.`);
  }
  A.fees += q.fee + q.slip;
  if (A.cash < 0 && A.cash > -1e-6) A.cash = 0;
  save(); $('simAmt').value = ''; renderAccount(); renderTicket();
 }

 document.querySelectorAll('#simForm [data-side]').forEach(b => b.onclick = () => { side = b.dataset.side; $('simAmt').value = ''; msg(''); renderTicket(); });
 document.querySelectorAll('#simForm [data-coin]').forEach(b => b.onclick = () => { coin = b.dataset.coin; $('simAmt').value = ''; msg(''); renderTicket(); });
 document.querySelectorAll('#simForm [data-pct]').forEach(b => b.onclick = () => {
  const f = +b.dataset.pct;
  $('simAmt').value = side === 'BUY' ? (Math.floor(A.cash * f * 100) / 100).toFixed(2) : (f === 1 ? A.pos[coin].qty : Math.floor(A.pos[coin].qty * f * 1e8) / 1e8).toFixed(8);
  renderTicket(); });
 $('simAmt').addEventListener('input', renderTicket);
 $('simForm').addEventListener('submit', place);
 let armed = false;
 $('simReset').onclick = () => {
  if (!armed) { armed = true; $('simReset').textContent = 'Tap again to reset'; setTimeout(() => { armed = false; $('simReset').textContent = 'Reset to $10,000'; }, 4000); return; }
  armed = false; A = fresh(); save(); $('simReset').textContent = 'Reset to $10,000'; $('simAmt').value = ''; msg('Account reset to $10,000.'); renderAccount(); renderTicket();
 };
 let pending = false;
 addEventListener('tt-price', () => { if (pending) return; pending = true; requestAnimationFrame(() => { pending = false; renderAccount(); renderTicket(); }); });
 renderAccount(); renderTicket();
})();
