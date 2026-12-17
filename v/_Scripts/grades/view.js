// Grade boundaries, exam-conditions mode and score history for practice papers.
//   One paper:  await dv.view("_Scripts/grades", {code, paper, marks, mins})   (sits between the timer and the answer boxes)
//   Summary:    await dv.view("_Scripts/grades", {summary: true})               (score history over every paper)
// Exam conditions: clears this paper's answers, starts the timer, hides the mark scheme, marking and hints until you finish
// or time runs out, then marks everything and saves it. Saved attempts live in _Data/paper-results.json (xmark writes them).
const GR_RES = "_Data/paper-results.json";
const grEsc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const GR_SCALES = {
  alevel: { name: "A-level Mathematics", note: "Approximate, based on recent OCR A-level Mathematics (H240) boundaries as a percentage of the total.", g: [["A*", 78], ["A", 66], ["B", 54], ["C", 43], ["D", 31], ["E", 20]], low: "U" },
  further: { name: "A-level Further Mathematics", note: "Approximate, based on recent OCR Further Mathematics (H245) boundaries as a percentage of the total.", g: [["A*", 75], ["A", 63], ["B", 51], ["C", 40], ["D", 29], ["E", 18]], low: "U" },
  degree: { name: "UK degree classification", note: "Usual UK university bands for one exam: 70% and above is first-class standard.", g: [["1st", 70], ["2:1", 60], ["2:2", 50], ["3rd", 40]], low: "Fail" },
};
const grScale = (code, chapter) => { code = String(code || ""); if (/^FM/.test(code)) return GR_SCALES.further; if (/^Y\d/.test(code)) return GR_SCALES.degree;
  const m = code.match(/^CH(\d+)/); const n = chapter || (m ? Number(m[1]) : 0); return n >= 37 ? GR_SCALES.degree : n >= 28 ? GR_SCALES.further : GR_SCALES.alevel; };
const grGrade = (sc, pc) => { for (const [g, b] of sc.g) if (pc >= b) return g; return sc.low; };
const grCol = (sc, g) => { const i = sc.g.findIndex(x => x[0] === g); const n = sc.g.length; return i < 0 ? "#fb7185" : `hsl(${Math.round(150 - 150 * i / Math.max(1, n - 1))}, 75%, 62%)`; };
const grT = s => { if (s == null) return "–"; const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return h ? `${h} h ${String(m).padStart(2, "0")} min` : `${m} min`; };
const grD = t => new Date(t).toLocaleDateString(undefined, { day: "numeric", month: "short", year: "2-digit" });
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter, o = input || {};
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const spark = (vals, sc) => {
    if (vals.length < 2) return "";
    const W = 560, H = 120, P = 8, x = i => P + i * (W - 2 * P) / (vals.length - 1), y = v => H - P - v * (H - 2 * P) / 100;
    const lines = sc ? sc.g.map(([g, b]) => `<line x1="${P}" x2="${W - P}" y1="${y(b)}" y2="${y(b)}" stroke="${grCol(sc, g)}" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="${W - P}" y="${y(b) - 2}" text-anchor="end" font-size="9" fill="${grCol(sc, g)}">${g}</text>`).join("") : "";
    return `<svg class="gr-sp" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none">${lines}<polyline fill="none" stroke="var(--interactive-accent)" stroke-width="2" points="${vals.map((v, i) => `${x(i)},${y(v)}`).join(" ")}"/>${vals.map((v, i) => `<circle cx="${x(i)}" cy="${y(v)}" r="3" fill="var(--interactive-accent)"/>`).join("")}</svg>`;
  };
  if (o.summary) {
    const root = dv.container.createDiv({ cls: "ot gr gr-sum" });
    const draw = async () => {
      const [P, R] = await Promise.all([rj("_Data/papers.json", []), rj(GR_RES, [])]); const by = Object.fromEntries(P.map(p => [p.code, p]));
      const rs = R.filter(r => r.of && by[r.code]).sort((a, b) => a.t - b.t);
      if (!rs.length) { root.innerHTML = `<div class="ot-k">Score history</div><div class="ot-muted">No paper saved yet. Sit one under exam conditions (the button on every paper) and your score, grade and time appear here.</div>`; return; }
      const sets = {}; for (const r of rs) { const s = by[r.code].set; (sets[s] = sets[s] || []).push(r); }
      root.innerHTML = `<div class="ot-k">Score history</div>${Object.entries(sets).map(([s, L]) => { const sc = grScale(L[0].code, by[L[0].code].chapter), best = Math.max(...L.map(r => 100 * r.got / r.of)), last = L[L.length - 1], lp = 100 * last.got / last.of;
          return `<div class="gr-set"><div class="gr-set-h"><b>${grEsc(s)}</b><span class="ot-muted">${L.length} saved · best ${Math.round(best)}% (${grGrade(sc, best)}) · last ${Math.round(lp)}% (${grGrade(sc, lp)})</span></div>${spark(L.map(r => 100 * r.got / r.of), sc)}</div>`; }).join("")}
        <table class="gr-t"><thead><tr><th>Date</th><th>Paper</th><th>Score</th><th>Grade</th><th>Time</th><th></th></tr></thead><tbody>${rs.slice().reverse().slice(0, 30).map(r => { const sc = grScale(r.code, by[r.code].chapter), pc = 100 * r.got / r.of, g = grGrade(sc, pc);
          return `<tr><td>${grD(r.t)}</td><td><a class="gr-l" data-l="${grEsc(by[r.code].paper)}">${grEsc(r.code)}</a></td><td>${r.got}/${r.of} · ${Math.round(pc)}%</td><td><b style="color:${grCol(sc, g)}">${g}</b></td><td>${grT(r.secs)}</td><td>${r.exam ? `<span class="ot-chip">exam conditions</span>` : ""}</td></tr>`; }).join("")}</tbody></table>`;
      root.querySelectorAll(".gr-l").forEach(a => a.onclick = e => { e.preventDefault(); app.workspace.openLinkText(a.dataset.l, "", false); });
    };
    await draw();
    const h = () => { if (!root.isConnected) { window.removeEventListener("xr-change", h); return; } draw(); }; window.addEventListener("xr-change", h);
  } else {
    const code = o.code, total = o.marks, sc = grScale(code, o.chapter), EX = "oc-exam-" + code, mins = o.mins || 60;
    const root = dv.container.createDiv({ cls: "ot gr" });
    const marked = () => { try { const R = JSON.parse(localStorage.getItem("oc-xr-" + code) || "{}"); return Object.values(R).reduce((s, r) => s + (r.got || 0), 0); } catch (e) { return 0; } };
    const exam = () => { try { return JSON.parse(localStorage.getItem(EX) || "null"); } catch (e) { return null; } };
    const scope = () => dv.container.closest(".markdown-preview-view, .markdown-reading-view, .view-content") || document.body;
    let tick = null;
    const finish = async (why) => {
      const E = exam(); if (!E) return;
      localStorage.removeItem(EX); localStorage.setItem("oc-exdone-" + code, String(Date.now())); document.body.classList.remove("oc-exam-on");
      const sco = scope();
      const tn = sco.querySelector(".tm-next"); let guard = 0; while (sco.querySelector(".tm-next") && guard++ < 60) { sco.querySelector(".tm-next").click(); }   // stop the timer on the last question
      const all = sco.querySelector(".xm-all"); if (all) all.click();
      await new Promise(r => setTimeout(r, 400));
      const sv = sco.querySelector(".xm-save"); if (sv && !sv.disabled) sv.click();
      await new Promise(r => setTimeout(r, 600));
      localStorage.removeItem("oc-exdone-" + code);
      draw(why);
    };
    const draw = async (msg) => {
      clearInterval(tick);
      const E = exam(), R = (await rj(GR_RES, [])).filter(r => r.code === code && r.of).sort((a, b) => a.t - b.t);
      const got = marked(), pc = total ? 100 * got / total : 0, g = grGrade(sc, pc);
      if (E) {
        document.body.classList.add("oc-exam-on");
        const left = () => E.t0 + mins * 60000 - Date.now();
        const fmt = ms => { const s = Math.max(0, Math.round(ms / 1000)); return `${Math.floor(s / 3600) ? Math.floor(s / 3600) + ":" : ""}${String(Math.floor(s % 3600 / 60)).padStart(Math.floor(s / 3600) ? 2 : 1, "0")}:${String(s % 60).padStart(2, "0")}`; };
        root.innerHTML = `<div class="gr-exam"><div><b>📝 Exam conditions</b><span>Mark scheme, marking and hints are hidden until you finish. Type your final answer on the last line of each box.</span></div><div class="gr-left">${fmt(left())}</div><button class="ot-btn is-main gr-end">Finish and mark ■</button></div>`;
        root.querySelector(".gr-end").onclick = () => finish("Finished early.");
        tick = setInterval(() => { if (!root.isConnected) { clearInterval(tick); document.body.classList.remove("oc-exam-on"); return; } const l = left(); const el = root.querySelector(".gr-left"); if (el) { el.textContent = fmt(l); el.classList.toggle("is-warn", l < 10 * 60000); } if (l <= 0) { clearInterval(tick); finish("Time's up: pens down. Your paper has been marked and saved."); } }, 1000);
        return;
      }
      const bounds = sc.g.map(([gg, b]) => `<div class="gr-b" style="--c:${grCol(sc, gg)}"><b>${gg}</b><span>${Math.ceil(b * total / 100)}</span></div>`).join("");
      const last = R[R.length - 1];
      root.innerHTML = `<div class="gr-top"><div class="gr-start"><button class="ot-btn is-main gr-go">▶ Sit under exam conditions (${mins} min)</button><span class="ot-muted">Clears your answers to this paper, starts the clock and hides the mark scheme until you finish.</span></div>
        <div class="gr-now"><span class="ot-k">Marked so far</span><b>${got}/${total}</b><em style="color:${grCol(sc, g)}">${got ? g : "–"}</em></div></div>
        ${msg ? `<div class="gr-msg">${grEsc(msg)}${last ? ` Score <b>${last.got}/${last.of}</b> (${Math.round(100 * last.got / last.of)}%) · grade <b style="color:${grCol(sc, grGrade(sc, 100 * last.got / last.of))}">${grGrade(sc, 100 * last.got / last.of)}</b>${last.secs ? ` · time ${grT(last.secs)}` : ""}.` : ""} Check the marks below: you can change any of them.</div>` : ""}
        <div class="gr-bounds"><span class="ot-k">Grade boundaries · ${grEsc(sc.name)} · marks out of ${total}</span><div class="gr-bs">${bounds}</div><div class="ot-muted gr-note">${grEsc(sc.note)}</div></div>
        <div class="gr-hist"><span class="ot-k">Your attempts</span>${R.length ? `${spark(R.map(r => 100 * r.got / r.of), sc)}<div class="gr-rows">${R.slice().reverse().map(r => { const p2 = 100 * r.got / r.of, g2 = grGrade(sc, p2); return `<div class="gr-row"><span>${grD(r.t)}</span><b>${r.got}/${r.of}</b><span>${Math.round(p2)}%</span><b style="color:${grCol(sc, g2)}">${g2}</b><span>${grT(r.secs)}</span>${r.exam ? `<span class="ot-chip">exam conditions</span>` : "<span></span>"}</div>`; }).join("")}</div>`
          : `<div class="ot-muted">No attempt saved yet. Finish under exam conditions, or mark your answers and press Save.</div>`}</div>`;
      let armed = false;
      root.querySelector(".gr-go").onclick = e => {
        const typed = Object.keys(localStorage).some(k => k.startsWith(`oc-xa-${code}|`) && localStorage.getItem(k));
        if (typed && !armed) { armed = true; e.target.textContent = "Press again: this clears the answers you have typed"; setTimeout(() => { armed = false; if (e.target.isConnected) e.target.textContent = `▶ Sit under exam conditions (${mins} min)`; }, 4000); return; }
        for (const k of Object.keys(localStorage)) if (k.startsWith(`oc-xa-${code}|`)) localStorage.removeItem(k);
        localStorage.setItem("oc-xr-" + code, "{}");
        const t0 = Date.now();
        localStorage.setItem("oc-tm-" + code, JSON.stringify({ run: true, t0, acc: 0, qi: 0, lap0: 0, laps: [], done: false }));
        localStorage.setItem(EX, JSON.stringify({ t0 }));
        location.reload();
      };
    };
    await draw();
    const h = e => { if (!root.isConnected) { window.removeEventListener("xr-change", h); return; } if (e.detail === code && !exam()) draw(); }; window.addEventListener("xr-change", h);
  }
}
