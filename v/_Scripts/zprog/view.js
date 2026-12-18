// Progress overview: Day / Week / Month / All time, time studied with bars, streak ring, every day since you
// started, and a grid of totals for the chosen period.   await dv.view("_Scripts/zprog")
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter;
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  try { await dv.view("_Scripts/game", { silent: true }); } catch (e) {}
  const G = window.ocGame ? await window.ocGame.compute() : { cur: 0, xp: 0, lv: { L: 0, title: "" }, pbs: [] };
  const [act, focus, chres, ep, daily] = await Promise.all([rj("_Data/activity.json", []), rj("_Data/focus.json", []), rj("_Data/challenge-results.json", {}), rj("_Data/exam-prep.json", {}), rj("_Data/daily.json", {})]);
  let cards = []; try { if (window.ocDecks) cards = await window.ocDecks.all(); } catch (e) {}
  const DAY = 864e5, ymd = t => { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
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
  let mode = localStorage.getItem("z-prog") || "week";
  const root = dv.container.createDiv({ cls: "zp" });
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
    const learned = cards.filter(c => c.sr || c.known).length;
    const max = Math.max(1, ...bars.map(x => x[1]));
    const tiles = [[fmtT(minsIn(a, b)).replace(/<small>/g, "").replace(/<\/small>/g, ""), "studied"], [String(days), "days studied"], [A.length.toLocaleString(), "answers marked"], [acc == null ? "–" : acc + "%", "accuracy"],
      [`${best} days`, `best streak · now ${G.cur}`], [`Level ${G.lv.L}`, `${G.lv.title} · ${G.xp.toLocaleString()} XP`], [`${learned.toLocaleString()} / ${cards.length.toLocaleString()}`, "flashcards learned"], [String(chOk), "challenges solved"],
      [String(cnt("chq")), "chapter questions"], [String(cnt("qbank")), "question bank"], [String(dailyN), "Daily 10s finished"], [String(papers), "papers and minis marked"]];
    // every day since you started (last 10 weeks)
    const counts = {}; for (const x of ans) counts[ymd(x.t)] = (counts[ymd(x.t)] || 0) + 1; for (const f of focus) counts[ymd(f.t)] = (counts[ymd(f.t)] || 0) + 5;
    const start = som(now) - 9 * 7 * DAY, cells = [];
    for (let t = start; t < som(now) + 7 * DAY; t += DAY) { const c = counts[ymd(t)] || 0, lv = t > now ? -1 : c === 0 ? 0 : c < 10 ? 1 : c < 30 ? 2 : 3; cells.push(`<i class="l${lv}" title="${ymd(t)}: ${c}"></i>`); }
    const r = 46, C = 2 * Math.PI * r, frac = best ? Math.min(1, G.cur / best) : 0;
    root.innerHTML = `<div class="zp-seg">${[["day", "Day"], ["week", "Week"], ["month", "Month"], ["all", "All time"]].map(([k, l]) => `<button data-m="${k}" class="${mode === k ? "on" : ""}">${l}</button>`).join("")}</div>
      <div class="zp-top">
        <div class="zp-card zp-time"><div class="zp-big">${fmtT(minsIn(a, b))}</div><span class="zp-k">${label}</span>${days ? `<em class="zp-pill">${days} study day${days === 1 ? "" : "s"}</em>` : ""}
          <div class="zp-bars">${bars.map(([l, v, on]) => `<div class="${on ? "on" : ""}"><i style="height:${Math.max(6, 100 * v / max)}%" title="${Math.round(v)} min"></i><span>${l}</span></div>`).join("")}</div></div>
        <div class="zp-card zp-streak"><svg viewBox="0 0 110 110" width="120" height="120"><circle cx="55" cy="55" r="${r}" fill="none" stroke="var(--z-acc-soft)" stroke-width="8"/><circle cx="55" cy="55" r="${r}" fill="none" stroke="url(#zpg)" stroke-width="8" stroke-linecap="round" stroke-dasharray="${(C * frac).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 55 55)"/><defs><linearGradient id="zpg"><stop offset="0" stop-color="#8b7cf6"/><stop offset="1" stop-color="#4fd1a5"/></linearGradient></defs><text x="55" y="66" text-anchor="middle" font-size="32" font-weight="700" fill="currentColor">${G.cur}</text></svg><span class="zp-k">day streak</span><span class="zp-k">best ${best}</span></div>
        <div class="zp-card zp-heat"><span class="zp-k">The last ten weeks</span><div class="zp-grid">${cells.join("")}</div></div>
      </div>
      <div class="zp-tot">${tiles.map(([v, l]) => `<div class="zp-card"><b>${v}</b><span>${l}</span></div>`).join("")}</div>`;
    root.querySelectorAll("[data-m]").forEach(bt => bt.onclick = () => { mode = bt.dataset.m; localStorage.setItem("z-prog", mode); draw(); });
  };
  draw();
}
