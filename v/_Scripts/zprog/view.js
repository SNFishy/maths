// Progress overview: Day / Week / Month / All time, time studied with bars, streak ring, every day since you
// started, 16 totals for the chosen period and an Every trainer table (Recall / Understanding / Calculation / Exam Practice).   await dv.view("_Scripts/zprog")
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter;
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  try { await dv.view("_Scripts/game", { silent: true }); } catch (e) {}
  const G = window.ocGame ? await window.ocGame.compute() : { cur: 0, xp: 0, lv: { L: 0, title: "" }, pbs: [] };
  const [act, focus, chres, ep, daily, TRS, trRes, qbRes, qbank, chqT, miniR, chapters] = await Promise.all([rj("_Data/activity.json", []), rj("_Data/focus.json", []), rj("_Data/challenge-results.json", {}), rj("_Data/exam-prep.json", {}), rj("_Data/daily.json", {}),
    rj("_Data/trainers.json", []), rj("_Data/tr-results.json", {}), rj("_Data/qbank-results.json", {}), rj("_Data/qbank.json", []), rj("_Data/questions.json", {}), rj("_Data/mini-results.json", {}), rj("_Data/chapters.json", {})]);
  const [reading, teach, walkR, CHT] = await Promise.all([rj("_Data/reading.json", {}), rj("_Data/teachback.json", {}), rj("_Data/walk-results.json", {}), rj("_Data/challenge.json", [])]);
  const nSecs = Object.values(chapters).reduce((x, c) => x + (c.sections || 0), 0) || 1, nChal = CHT.reduce((x, t) => x + (t.n || 0), 0) || 12500;
  const OC = (ep.topics || {}).OC || {};
  let cards = []; try { if (window.ocDecks) cards = await window.ocDecks.all(); } catch (e) {}
  const DAY = 864e5, T0 = new Date().setHours(0, 0, 0, 0), cs = { total: 0, learned: 0, mature: 0, due: 0 };
  for (const c of cards) { cs.total += c.n || 1; if (c.known && !c.sr) cs.learned += c.n || 1; if (!c.sr && c.kdue) { if (c.kiv >= 21) cs.mature++; if (c.kdue <= Date.now()) cs.due++; } for (const m of (c.sr || "").matchAll(/!(\d{4}-\d\d-\d\d),(\d+),\d+/g)) { cs.learned++; if (Number(m[2]) >= 21) cs.mature++; if (new Date(m[1] + "T00:00:00").getTime() <= T0) cs.due++; } }
  const nCh = Object.keys(chapters).length || 62, nPapers = (TRS.find(t => t.k === "paper") || {}).n || 162, nMini = (TRS.find(t => t.k === "mini") || {}).n || 250;
  const nChq = (TRS.find(t => t.k === "chq") || {}).n || Object.values(chapters).reduce((x, c) => x + (c.questions || 0), 0);
  // how much of each trainer's pool has been tried (all time)
  const triedOf = k => k === "qbank" ? Object.keys(qbRes).length : k === "chq" ? Object.values(chqT).reduce((x, o) => x + Object.keys(o || {}).length, 0) : k === "mini" ? Object.keys(miniR).length
    : k === "paper" ? Object.keys(ep.papers || {}).filter(p => Object.values(ep.papers[p] || {}).some(x => x && x.t)).length : k === "srs" ? Math.min(cs.learned, 1e9) : Object.keys(trRes[k] || {}).length || null;
  const GI = { Recall: ["cards", "#8b7cf6", "#5b4bd8"], Understanding: ["compass", "#60a5fa", "#3b6fd8"], Calculation: ["calc", "#fbbf6a", "#e08a1e"], "Exam Practice": ["paper", "#f49ac1", "#c94f8a"] };
  const KI = { "t-speed": "bolt", "t-flip": "cards", "t-drill": "target", "t-calculus": "wave", "t-prob": "dice", "t-pure": "triangle", "t-y1": "grad", "t-y2": "grad", "t-y3": "grad", "t-algebra": "sigma", qbank: "target", daily: "star", mini: "clock", mock: "clock", srs: "calendar", redo: "flame", "t-derive": "exam", walk: "arrow", "t-define": "book", glossary: "book", "t-examiner": "exam", "t-command": "bookmark" };
  const ico = t => { const [n, a, b] = t.ch ? GI_CH : GI[t.g] || GI.Recall; return `<i class="zt-gi" style="background:linear-gradient(135deg,${a},${b})">${window.ZI ? window.ZI(KI[t.k] || n, 16) : ""}</i>`; };
  const ago = t => { if (!t) return "–"; const d = Math.round((T0 - new Date(t).setHours(0, 0, 0, 0)) / DAY); return d <= 0 ? "Today" : d === 1 ? "Yesterday" : d < 7 ? `${d} days ago` : new Date(t).toLocaleDateString(undefined, { day: "numeric", month: "short" }); };
  const GROUPS = ["Recall", "Understanding", "Calculation", "Exam Practice", "Challenges"];
  // the 25 Challenge topics as table rows (results per question in tr-results under "ch-<key>")
  for (const t of CHT) TRS.push({ k: "ch-" + t.key, t: t.title, p: t.page, g: "Challenges", n: t.n, ch: 1 });
  const GI_CH = ["mountain", "#4fd1a5", "#1f9c74"];
  let grp = localStorage.getItem("z-trg") || "Recall";
  if (!GROUPS.includes(grp)) grp = "Recall";
  const ymd = t => { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
  const ans = act.filter(a => !["focus", "paper"].includes(a.k));
  const minsIn = (a, b) => 0.75 * ans.filter(x => x.t >= a && x.t < b).length + focus.filter(f => f.t >= a && f.t < b).reduce((s, f) => s + (f.min || 0), 0);
  const first = Math.min(Date.now(), ...act.map(a => a.t), ...focus.map(f => f.t));
  const bestTxt = (G.pbs || []).find(p => p[1] === "Longest streak"), best = bestTxt ? parseInt(bestTxt[2]) || 0 : 0;
  const sod = t => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const som = t => { const d = new Date(t); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return d.getTime(); };
  const sOfMonth = t => { const d = new Date(t); return new Date(d.getFullYear(), d.getMonth(), 1).getTime(); };
  const addM = (t, n) => { const d = new Date(t); return new Date(d.getFullYear(), d.getMonth() + n, 1).getTime(); };
  const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  const fmtT = m => m >= 60 ? `${Math.floor(m / 60)}<small>h</small> ${Math.round(m % 60)}<small>m</small>` : `${Math.round(m)}<small>min</small>`;
  const FIXED = typeof input !== "undefined" && input && input.all;   // All Time page: always all time, no switch
  let mode = FIXED ? "all" : (localStorage.getItem("z-prog") || "week");
  const root = dv.container.createDiv({ cls: "zp" + (typeof input !== "undefined" && input && input.all ? " zp-all" : "") });
  const draw = () => {
    const now = Date.now();
    let a, b, bars = [], label;
    if (mode === "day") { a = sod(now); b = a + DAY; label = "Today"; for (let i = 6; i >= 0; i--) { const s = sod(now) - i * DAY; bars.push([DOW[(new Date(s).getDay() + 6) % 7], minsIn(s, s + DAY), i === 0]); } }
    else if (mode === "week") { a = som(now); b = a + 7 * DAY; label = "This week"; for (let i = 0; i < 7; i++) { const s = a + i * DAY; bars.push([DOW[i], minsIn(s, s + DAY), sod(now) === s]); } }
    else if (mode === "month") { a = sOfMonth(now); b = addM(now, 1); label = "This month"; for (let i = 5; i >= 0; i--) { const s = som(now) - i * 7 * DAY; bars.push([i ? `${new Date(s).getDate()} ${MON[new Date(s).getMonth()]}` : "This wk", minsIn(s, s + 7 * DAY), i === 0]); } }
    else { a = first; b = now + 1; label = `Since you started · ${new Date(first).getDate()} ${MON[new Date(first).getMonth()]}`; const s0 = sOfMonth(first); let s = Math.max(s0, addM(now, -5)); while (s <= now) { bars.push([MON[new Date(s).getMonth()], minsIn(s, addM(s, 1)), s === sOfMonth(now)]); s = addM(s, 1); } }
    const A = ans.filter(x => x.t >= a && x.t < b), scored = A.filter(x => x.s != null);
    const acc = scored.length ? Math.round(100 * scored.reduce((s, x) => s + Math.min(1, x.s), 0) / scored.length) : null;
    const days = new Set([...A.map(x => ymd(x.t)), ...focus.filter(f => f.t >= a && f.t < b).map(f => ymd(f.t))]).size;
    const chOk = Object.values(chres).filter(r => r && r.ok && r.last >= a && r.last < b).length;
    const cnt = k => A.filter(x => x.k === k).length;
    const papers = Object.values(ep.papers || {}).flatMap(t => Object.values(t || {})).filter(x => x && x.t && x.t >= a && x.t < b).length;
    const dailyN = Object.entries(daily).filter(([k, d]) => d.done && new Date(k + "T12:00:00").getTime() >= a && new Date(k + "T12:00:00").getTime() < b).length;
    const max = Math.max(1, ...bars.map(x => x[1]));
    const pct = v => v == null ? "–" : v + "%", N = v => Number(v || 0).toLocaleString();
    const chP = new Set(A.filter(x => x.c != null && x.c !== "").map(x => String(x.c))).size;
    const badges = G.B ? G.B.filter(x => x.tier > 0 || x.stars).length : 0, ach = G.A ? G.A.filter(x => x.ok).length : 0;
    const tiles = [[fmtT(minsIn(a, b)).replace(/<\/?small>/g, ""), "studied"], [N(days), "days studied"], [N(A.length), "things done"], [pct(acc), "accuracy"],
      [`${best} day${best === 1 ? "" : "s"}`, `best streak · now ${G.cur}`], [`Level ${G.lv.L}`, `${G.lv.title} · ${N(G.xp)} XP`], [`${N(cs.learned)} / ${N(cs.total)}`, `flashcards learned · ${N(cs.mature)} mature · ${N(cs.due)} due`], [`${N(Object.keys(qbRes).length)} / ${N(qbank.length || 0)}`, "Question Bank answered"],
      [`${N(triedOf("chq"))} / ${N(nChq)}`, "chapter questions tried"], [`${N(Object.keys(ep.papers || {}).filter(k => Object.values(ep.papers[k] || {}).some(x => x && x.t >= a && x.t < b)).length)} / ${N(nPapers)}`, "papers sat"], [`${N(Object.values(miniR).filter(r => !r.t || (r.t >= a && r.t < b)).length)} / ${N(nMini)}`, "mini papers marked"], [N(cnt("mock")), "mock exams sat"],
      [`${N(chP)} / ${N(nCh)}`, "chapters practised"], [N(badges), "badges started"], [N(ach), "achievements"], [N(cnt("redo")), "mistakes redone"],
      [`${N(Object.values(chres).filter(r => r && (r.last_s >= 1 || r.ok > 0) && (!r.last || (r.last >= a && r.last < b))).length)} / ${N(nChal)}`, "challenges solved"],
      [`${N(mode === "all" ? Object.values(reading).reduce((x, r) => x + Object.keys((r && (r.ever || r.secs)) || {}).length, 0) : cnt("read"))} / ${N(nSecs)}`, "note sections read"],
      [`${N(Object.keys(chapters).filter(c => { const r = reading[String(c).padStart(2, "0")], k = Object.keys((r && (r.ever || r.secs)) || {}).length; return chapters[c].sections && k >= chapters[c].sections; }).length)} / ${N(nCh)}`, "chapters fully read"],
      [`${N(Object.values(OC).filter(Boolean).length)} / ${N(nCh * 6)}`, "study ticks"],
      [N(dailyN), "Daily 10s finished"], [`${N(Object.values(walkR).filter(r => !r.last || (r.last >= a && r.last < b)).length)} / ${N(((TRS.find(t => t.k === "walk") || {}).n) || 62)}`, "walkthroughs done"],
      [N(Object.values(teach).filter(x => x && x.text && x.text.trim() && (!x.t || (x.t >= a && x.t < b))).length), "teach-backs written"], [N(focus.filter(f => f.t >= a && f.t < b).length), "focus sessions"]];
    // every trainer in the chosen group
    const rows = TRS.filter(t => t.g === grp).map(t => { if (t.ch) { const R = Object.values(trRes[t.k] || {}), Rp = R.filter(r => !r.last || (r.last >= a && r.last < b)), n = Rp.reduce((x, r) => x + (r.n || 0), 0), ok = Rp.reduce((x, r) => x + (r.ok || 0), 0);
        return { t, n, acc: n ? Math.round(100 * Math.min(1, ok / n)) : null, tried: R.length, pool: t.n || 0, last: R.length ? Math.max(...R.map(r => r.last || 0)) || null : null }; }
      const x = A.filter(e => e.k === t.k), sc = x.filter(e => e.s != null), tr = triedOf(t.k);
      return { t, n: x.length, acc: sc.length ? Math.round(100 * sc.reduce((s2, e) => s2 + Math.min(1, e.s), 0) / sc.length) : null, tried: tr == null ? x.length : tr, pool: t.n || 0, last: x.length ? Math.max(...x.map(e => e.t)) : null }; });
    const gA = grp === "Challenges" ? A.filter(e => e.k === "challenge" && e.s != null) : rows.flatMap(r => A.filter(e => e.k === r.t.k && e.s != null)), gAcc = gA.length ? Math.round(100 * gA.reduce((s2, e) => s2 + Math.min(1, e.s), 0) / gA.length) : null;
    const used = TRS.filter(t => !t.ch && ans.some(e => e.k === t.k)).length, chUsed = TRS.filter(t => t.ch && Object.keys(trRes[t.k] || {}).length).length;
    const accCol = v => v == null ? "var(--z-faint)" : v >= 75 ? "#1f9c74" : v >= 50 ? "#d9822b" : "#d6456b";
    const trHtml = `<div class="zp-card zt"><div class="zt-top"><h2>Every trainer · ${mode === "all" ? "All time" : label}</h2><div class="zp-seg zt-seg">${GROUPS.map(g => `<button data-g="${g}" class="${g === grp ? "on" : ""}">${g}</button>`).join("")}</div></div>
      <div class="zt-sum"><div><b>${grp === "Challenges" ? `${chUsed}/${CHT.length}` : `${used}/${TRS.length - CHT.length}`}</b><span>${grp === "Challenges" ? "topics tried" : "trainers used"}</span></div><div><b>${N(rows.reduce((s2, r) => s2 + r.n, 0))}</b><span>answers marked</span></div><div><b>${pct(gAcc)}</b><span>overall accuracy</span></div></div>
      <div class="zt-head"><span></span><span>Trainer</span><span>Answers</span><span>Tried of pool</span><span>Accuracy</span><span>Last used</span></div>
      ${rows.map(r => `<a class="zt-row ${r.n || r.tried ? "" : "off"}" data-href="${r.t.p}">${ico(r.t)}<b>${r.t.t}</b><span class="zt-num">${N(r.n)}</span><span class="zt-pool">${r.pool ? `<span class="zt-bar"><i style="width:${Math.min(100, 100 * r.tried / r.pool).toFixed(1)}%"></i></span><small>${N(r.tried)} / ${N(r.pool)}</small>` : `<small>${N(r.tried)} done · no fixed pool</small>`}</span><span class="zt-acc" style="color:${accCol(r.acc)}">${pct(r.acc)}</span><span class="zt-last">${ago(r.last)}</span></a>`).join("")}</div>`;
    // every day since you started (last 10 weeks)
    const counts = {}; for (const x of ans) counts[ymd(x.t)] = (counts[ymd(x.t)] || 0) + 1; for (const f of focus) counts[ymd(f.t)] = (counts[ymd(f.t)] || 0) + 5;
    const start = som(now) - 9 * 7 * DAY, cells = [];
    for (let t = start; t < som(now) + 7 * DAY; t += DAY) { const c = counts[ymd(t)] || 0, lv = t > now ? -1 : c === 0 ? 0 : c < 10 ? 1 : c < 30 ? 2 : 3; cells.push(`<i class="l${lv}" title="${ymd(t)}: ${c}"></i>`); }
    const r = 46, C = 2 * Math.PI * r, frac = best ? Math.min(1, G.cur / best) : 0;
    root.innerHTML = (FIXED ? "" : `<div class="zp-seg">${[["day", "Day"], ["week", "Week"], ["month", "Month"], ["all", "All time"]].map(([k, l]) => `<button data-m="${k}" class="${mode === k ? "on" : ""}">${l}</button>`).join("")}</div>`) + `
      <div class="zp-top">
        <div class="zp-card zp-time"><div class="zp-big">${fmtT(minsIn(a, b))}</div><span class="zp-k">${label}</span>${days ? `<em class="zp-pill">${days} study day${days === 1 ? "" : "s"}</em>` : ""}
          <div class="zp-bars">${bars.map(([l, v, on]) => `<div class="${on ? "on" : ""}"><i style="height:${Math.max(6, 100 * v / max)}%" title="${Math.round(v)} min"></i><span>${l}</span></div>`).join("")}</div></div>
        <div class="zp-card zp-streak"><svg viewBox="0 0 110 110" width="120" height="120"><circle cx="55" cy="55" r="${r}" fill="none" stroke="var(--z-acc-soft)" stroke-width="8"/><circle cx="55" cy="55" r="${r}" fill="none" stroke="url(#zpg)" stroke-width="8" stroke-linecap="round" stroke-dasharray="${(C * frac).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 55 55)"/><defs><linearGradient id="zpg"><stop offset="0" stop-color="#8b7cf6"/><stop offset="1" stop-color="#4fd1a5"/></linearGradient></defs><text x="55" y="66" text-anchor="middle" font-size="32" font-weight="700" fill="currentColor">${G.cur}</text></svg><span class="zp-k">day streak</span><span class="zp-k">best ${best}</span></div>
        <div class="zp-card zp-heat"><span class="zp-k">The last ten weeks</span><div class="zp-grid">${cells.join("")}</div></div>
      </div>
      <div class="zp-tot">${tiles.map(([v, l]) => `<div class="zp-card"><b>${v}</b><span>${l}</span></div>`).join("")}</div>${trHtml}`;
    root.querySelectorAll("[data-m]").forEach(bt => bt.onclick = () => { mode = bt.dataset.m; localStorage.setItem("z-prog", mode); draw(); });
    root.querySelectorAll("[data-g]").forEach(bt => bt.onclick = () => { grp = bt.dataset.g; localStorage.setItem("z-trg", grp); draw(); });
    root.querySelectorAll(".zt-row[data-href]").forEach(el => el.onclick = () => { try { app.workspace.openLinkText(el.dataset.href, "", false); } catch (e) {} });
  };
  draw();
}
