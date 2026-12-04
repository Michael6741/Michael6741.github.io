// Agent ops window on the dashboard: radar, consensus meter, families, top five and a ticker.
// Every blip, bar and number comes from data/agents.json; the sweep and glows are decoration only.
(() => {
 const host = document.getElementById('deck'); if (!host) return;
 const $ = s => host.querySelector(s);
 const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const num = v => (typeof v === 'number' && isFinite(v)) ? v : 0;
 const pct = (v, d=1) => (v == null || !isFinite(v)) ? 'n/a' : (v >= 0 ? '+' : '−') + Math.abs(v*100).toFixed(d) + '%';
 const cls = v => v > 0 ? 'pos' : v < 0 ? 'neg' : '';
 const two = n => String(n).padStart(2, '0');
 const C = {hot: '#21e6ff', mag: '#ff2bd6', good: '#2bff88', bad: '#ff3d6e', amber: '#ffb627', mut: '#6d8ba0', rule: '#143046', ink: '#d9f6ff'};
 const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

 // Window clock (real UTC) and countdown to the 00:00 UTC decision
 const clock = () => { const now = new Date(), s = Math.floor((Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1) - now) / 1000);
  $('.dk-clock').innerHTML = `UTC ${two(now.getUTCHours())}:${two(now.getUTCMinutes())}:${two(now.getUTCSeconds())} · next decision <b>${two(Math.floor(s/3600))}:${two(Math.floor(s/60)%60)}:${two(s%60)}</b>`; };
 clock(); setInterval(clock, 1000);

 fetch('data/agents.json?t=' + Date.now()).then(r => r.ok ? r.json() : Promise.reject()).then(D => {
  const A = Object.entries(D.agents).map(([n, a]) => ({n, a, r: a.last365?.return}));
  const on = A.filter(x => x.a.online), inv = on.filter(x => x.a.signal === 'in');
  const twin = D.bot.last365?.return, beat = A.filter(x => num(x.r) > num(twin)).length;
  $('.dk-title b').textContent = `${on.length} of ${A.length} agents online`;
  host.classList.add('ready');

  // ---- consensus: how many are invested, and the average position across online agents
  const share = on.length ? inv.length / on.length : 0;
  const avg = k => on.length ? on.reduce((s, x) => s + num(x.a.target?.[k]), 0) / on.length : 0;
  const btc = avg('BTC'), eth = avg('ETH'), cash = Math.max(0, 1 - btc - eth);
  const botIn = Object.values(D.bot.target || {}).some(v => v > 0);
  $('.dk-cons').innerHTML = `<div class="dk-big"><b>${Math.round(share * 100)}%</b><span>of online agents invested now (${inv.length} of ${on.length})</span></div>
   <div class="dk-gauge" style="--p:${share}"><i></i></div>
   <div class="dk-split" title="Average position across online agents"><i style="width:${btc*100}%;background:${C.hot}"></i><i style="width:${eth*100}%;background:${C.mag}"></i><i style="width:${cash*100}%"></i></div>
   <div class="dk-leg"><span><i style="background:${C.hot}"></i>BTC ${Math.round(btc*100)}%</span><span><i style="background:${C.mag}"></i>ETH ${Math.round(eth*100)}%</span><span><i></i>Cash ${Math.round(cash*100)}%</span></div>
   <p class="dk-bot">Twin Trend (the bot) is <b class="${botIn ? 'pos' : ''}">${botIn ? 'invested' : 'in cash'}</b> · ${pct(twin)} over 365 days · ${beat} of ${A.length} agents beat it</p>`;

  // ---- families: invested count and average return per family
  const fam = {};
  for (const x of A) (fam[x.a.family] ||= []).push(x);
  const fams = Object.entries(fam).sort((p, q) => q[1].length - p[1].length);
  const fr = fams.map(([f, xs]) => ({f, n: xs.length, i: xs.filter(x => x.a.signal === 'in').length, off: xs.filter(x => !x.a.online).length, r: xs.reduce((s, x) => s + num(x.r), 0) / xs.length}));
  $('.dk-fam').innerHTML = fr.map((x, k) => `<div class="dk-fr" style="--k:${k}"><span class="nm">${esc(x.f)}</span>
   <span class="cells">${Array.from({length: x.n}, (_, j) => `<i class="${j < x.i ? 'in' : j >= x.n - x.off ? 'off' : ''}"></i>`).join('')}</span>
   <span class="${cls(x.r)}">${pct(x.r, 0)}</span></div>`).join('');

  // ---- top five over the last 365 days, with their real curves
  const spark = cv => { if (!cv || cv.length < 2) return ''; const lo = Math.min(...cv), hi = Math.max(...cv), sp = (hi - lo) || 1;
   return `<svg viewBox="0 0 100 24" preserveAspectRatio="none"><polyline points="${cv.map((v, i) => `${(i/(cv.length-1)*100).toFixed(1)},${(22 - (v-lo)/sp*20).toFixed(1)}`).join(' ')}" fill="none" stroke="${C.good}" stroke-width="1.5" vector-effect="non-scaling-stroke"/></svg>`; };
  const top = A.filter(x => typeof x.r === 'number').sort((p, q) => q.r - p.r).slice(0, 5);
  $('.dk-top').innerHTML = top.map((x, k) => `<a class="dk-tr" href="agents.html" style="--k:${k}"><span class="rk">${two(k+1)}</span><span class="nm">${esc(x.n)}<small>${esc(x.a.family)} · ${x.a.signal === 'in' ? 'invested' : x.a.signal === 'offline' ? 'offline' : 'in cash'}</small></span>${spark(x.a.curve)}<b class="${cls(x.r)}">${pct(x.r)}</b></a>`).join('');

  // ---- ticker
  const items = A.slice().sort((p, q) => num(q.r) - num(p.r)).map(x => `<span><i class="${x.a.signal}"></i>${esc(x.n)} <b class="${cls(x.r)}">${pct(x.r)}</b></span>`).join('');
  $('.dk-tick .track').innerHTML = items + items;

  // ---- radar: one blip per agent. Angle = family sector, distance from centre = last-365-day return
  const cv = $('.dk-radar canvas'), g = cv.getContext('2d'), tip = $('.dk-tip');
  const rs = A.map(x => num(x.r)).concat(num(twin)), lo = Math.min(...rs, 0), hi = Math.max(...rs, 0), span = (hi - lo) || 1;
  const rad = v => .16 + (num(v) - lo) / span * .78;           // share of the radius
  const nf = fams.length, blips = [];
  fams.forEach(([f, xs], fi) => xs.forEach((x, j) => {
   const a0 = fi / nf * Math.PI * 2, a1 = (fi + 1) / nf * Math.PI * 2;
   blips.push({...x, ang: a0 + (j + .5) / xs.length * (a1 - a0) - Math.PI / 2, rr: rad(x.r), lit: 0});
  }));
  let W = 0, H = 0, R = 0, cx = 0, cy = 0, dpr = 1, hover = null;
  const size = () => { const b = cv.getBoundingClientRect(); dpr = devicePixelRatio || 1; W = b.width; H = b.height;
   cv.width = W * dpr; cv.height = H * dpr; R = Math.min(W, H) / 2 - 38; cx = W / 2; cy = H / 2; paint(); };
  addEventListener('resize', size);
  if (window.ResizeObserver) new ResizeObserver(() => size()).observe(cv);
  const pos = b => [cx + Math.cos(b.ang) * b.rr * R, cy + Math.sin(b.ang) * b.rr * R];
  let sweep = -Math.PI / 2, last = performance.now();
  const draw = t => {
   const dt = Math.max(0, Math.min(64, t - last)); last = t;
   const prev = sweep; if (!reduce) sweep += dt * .0011;
   g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
   // rings: zero line, Twin Trend ring, outer edge
   g.lineWidth = 1;
   for (let k = 1; k <= 4; k++) { g.strokeStyle = 'rgba(33,230,255,.10)'; g.beginPath(); g.arc(cx, cy, R * k / 4, 0, 7); g.stroke(); }
   g.setLineDash([3, 4]); g.strokeStyle = 'rgba(109,139,160,.7)'; g.beginPath(); g.arc(cx, cy, rad(0) * R, 0, 7); g.stroke();
   g.strokeStyle = C.hot; g.globalAlpha = .9; g.beginPath(); g.arc(cx, cy, rad(twin) * R, 0, 7); g.stroke(); g.globalAlpha = 1; g.setLineDash([]);
   // family sectors and labels
   g.font = '600 10px "JetBrains Mono", monospace'; g.textAlign = 'center'; g.textBaseline = 'middle';
   fams.forEach(([f], fi) => { const a = fi / nf * Math.PI * 2 - Math.PI / 2, m = (fi + .5) / nf * Math.PI * 2 - Math.PI / 2;
    g.strokeStyle = 'rgba(33,230,255,.12)'; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); g.stroke();
    g.fillStyle = C.mut; g.fillText(f.toUpperCase(), cx + Math.cos(m) * (R + 14), cy + Math.sin(m) * (R + 14)); });
   // sweep wedge
   if (!reduce) { const grd = g.createConicGradient ? g.createConicGradient(sweep - .9, cx, cy) : null;
    if (grd) { grd.addColorStop(0, 'rgba(33,230,255,0)'); grd.addColorStop(.143, 'rgba(33,230,255,.22)'); grd.addColorStop(.1431, 'rgba(33,230,255,0)');
     g.fillStyle = grd; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R, sweep - .9, sweep); g.closePath(); g.fill(); }
    g.strokeStyle = 'rgba(33,230,255,.8)'; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(sweep) * R, cy + Math.sin(sweep) * R); g.stroke(); }
   // blips light up as the sweep passes, then fade
   const norm = a => ((a % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2);
   for (const b of blips) {
    if (!reduce) { const d = norm(b.ang - prev), step = norm(sweep - prev); if (d <= step) b.lit = 1; else b.lit = Math.max(.25, b.lit - dt * .0006); } else b.lit = 1;
    const [x, y] = pos(b), col = b.a.signal === 'in' ? C.good : b.a.signal === 'offline' ? C.mut : C.amber;
    g.globalAlpha = b.lit; g.shadowColor = col; g.shadowBlur = 14 * b.lit; g.fillStyle = col;
    g.beginPath(); g.arc(x, y, b === hover ? 5.5 : 3.6, 0, 7); g.fill(); g.shadowBlur = 0;
    if (b.lit > .9 && !reduce) { g.strokeStyle = col; g.globalAlpha = (b.lit - .9) * 6; g.beginPath(); g.arc(x, y, 4 + Math.max(0, 1 - b.lit) * 120, 0, 7); g.stroke(); }
    g.globalAlpha = 1;
   }
   // centre: the bot
   g.fillStyle = C.hot; g.shadowColor = C.hot; g.shadowBlur = 18; g.beginPath(); g.arc(cx, cy, 5, 0, 7); g.fill(); g.shadowBlur = 0;
  };
  // paint one frame now (also after a resize, which wipes a canvas); the loop keeps it moving
  const paint = () => { if (W) try { draw(performance.now()); } catch (e) {} };
  const loop = t => { try { draw(t); } catch (e) {} if (!reduce) requestAnimationFrame(loop); };
  size(); requestAnimationFrame(loop);
  cv.addEventListener('pointermove', e => {
   const b = cv.getBoundingClientRect(), mx = e.clientX - b.left, my = e.clientY - b.top;
   let best = null, bd = 14; for (const x of blips) { const [px, py] = pos(x), d = Math.hypot(px - mx, py - my); if (d < bd) { bd = d; best = x; } }
   hover = best; cv.style.cursor = best ? 'pointer' : '';
   if (!best) { tip.hidden = true; if (reduce) paint(); return; }
   const v = best.a.votes_365 || {};
   tip.hidden = false; tip.style.left = Math.min(mx + 14, W - 190) + 'px'; tip.style.top = (my + 12) + 'px';
   tip.innerHTML = `<b>${esc(best.n)}</b><span>${esc(best.a.family)} · ${best.a.signal === 'in' ? 'invested' : best.a.signal === 'offline' ? 'offline: no data' : 'in cash'}</span>
    <span>Last 365 days <b class="${cls(best.r)}">${pct(best.r)}</b></span><span>Votes won ${v.votes ? `${v.wins} of ${v.votes}` : '–'}</span>`;
   if (reduce) paint();
  });
  cv.addEventListener('pointerleave', () => { hover = null; tip.hidden = true; });
  cv.addEventListener('click', () => { if (hover) location.href = 'agents.html'; });
 }).catch(() => { $('.dk-title b').textContent = 'waiting for the agents to report'; });
})();
