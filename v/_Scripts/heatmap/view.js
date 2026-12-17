// Weak Spots for the Maths vault.  await dv.view("_Scripts/heatmap")
// Every source of marks, by chapter and by question type, so you can see where marks are lost and go straight to practice.
// Reads: tr-results (all 40+ trainers; drill item ids are "<chapter>-<index>"), qbank-results, mocks, paper-results, recall,
// mistakes + auto-mistakes. Drill question types come from _Data/drill/NN.json (the "tag" of each question).
const hxEsc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const hxH = v => Math.round(Math.max(0, Math.min(100, v)) * 1.25);
const hxCol = v => v == null ? "transparent" : `hsla(${hxH(v)}, 75%, 50%, .26)`;
const hxTxt = v => v == null ? "var(--text-faint)" : `hsl(${hxH(v)}, 85%, 68%)`;
const HX_BANDS = [["A-level Pure", 1, 19, "A-level Pure Drill"], ["Stats and Mechanics", 20, 27, "Stats and Mechanics Drill"], ["Further Maths", 28, 36, "Further Maths Drill"],
  ["University Year 1", 37, 46, "Year 1 Drill"], ["University Year 2", 47, 55, "Year 2 Drill"], ["University Year 3", 56, 62, "Year 3 Drill"]];
const HX_DRILLS = ["t-drill", "t-pure", "t-applied", "t-further", "t-y1", "t-y2", "t-y3", "t-calculus", "t-algebra", "t-prob"];
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter;
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const [chapters, papers, rc, tr, qbr, mocks, pres, mk, amk] = await Promise.all([rj("_Data/chapters.json", {}), rj("_Data/papers.json", []), rj("_Data/recall.json", {}),
    rj("_Data/tr-results.json", {}), rj("_Data/qbank-results.json", {}), rj("_Data/mocks.json", []), rj("_Data/paper-results.json", []), rj("_Data/mistakes.json", []), rj("_Data/auto-mistakes.json", [])]);
  const chs = Object.keys(chapters).map(Number).sort((a, b) => a - b);
  const acc = {}; const A = n => acc[n] = acc[n] || { drill: [0, 0], train: [0, 0], qb: [0, 0], mock: [0, 0], paper: [0, 0], tries: 0 };
  const tags = {};                       // "c|i" for drill items so we can look the question type up
  for (const [tid, items] of Object.entries(tr)) {
    const isDrill = HX_DRILLS.includes(tid);
    for (const [iid, r] of Object.entries(items || {})) {
      const c = Number(r.c != null ? r.c : String(iid).split("-")[0]); if (!c || !r.n) continue;
      const a = A(c), k = isDrill ? "drill" : "train"; a[k][0] += r.ok || 0; a[k][1] += r.n; a.tries += r.n;
      if (isDrill) { const i = Number(String(iid).split("-")[1]); if (!isNaN(i)) (tags[c] = tags[c] || []).push([i, r.ok || 0, r.n]); }
    }
  }
  for (const r of Object.values(qbr)) if (r.ch && r.marks) { const a = A(Number(r.ch)); a.qb[0] += r.got || 0; a.qb[1] += r.marks; a.tries += r.n || 1; }
  for (const m of mocks) for (const q of m.qs || []) if (q.ch && q.of) { const a = A(Number(q.ch)); a.mock[0] += q.got || 0; a.mock[1] += q.of; a.tries++; }
  const pByCode = Object.fromEntries(papers.map(p => [p.code, p]));
  for (const r of pres) { const p = pByCode[r.code]; if (!p || !r.of) continue; const cs = p.chapter ? [p.chapter] : (p.chapters || []); const w = 1 / Math.max(1, cs.length);
    for (const c of cs) { const a = A(c); a.paper[0] += w * r.got; a.paper[1] += w * r.of; } }
  const mist = {}; for (const m of [...mk, ...amk]) { const c = Number(m.chapter != null ? m.chapter : m.c); if (c) mist[c] = (mist[c] || 0) + 1; }
  const pc = x => x[1] ? 100 * x[0] / x[1] : null;
  const rows = chs.map(n => {
    const a = acc[n] || A(n);
    const rv = Object.values(rc[n] || {}).flatMap(d => Object.values(d)); const recall = rv.length ? 100 * rv.filter(Boolean).length / rv.length : null;
    const v = { drill: pc(a.drill), train: pc(a.train), qb: pc(a.qb), mock: pc(a.mock), paper: pc(a.paper), recall };
    const W = { drill: a.drill[1], train: a.train[1], qb: a.qb[1] / 2, mock: a.mock[1] / 2, paper: a.paper[1] / 4, recall: rv.length };
    let sw = 0, s = 0; for (const k in v) if (v[k] != null) { const w = Math.min(40, Math.max(3, W[k])); s += w * v[k]; sw += w; }
    let overall = sw ? s / sw : null; const mi = mist[n] || 0; if (overall != null && mi) overall = Math.max(0, overall - 2 * Math.min(10, mi));
    return Object.assign({ n, title: chapters[n].title, mist: mi, tries: a.tries, overall, conf: sw }, v);
  });
  const link = n => `${String(n).padStart(2, "0")} Practice Questions`, notes = n => `${String(n).padStart(2, "0")} Simple Notes`;
  const band = n => HX_BANDS.find(b => n >= b[1] && n <= b[2]) || HX_BANDS[0];
  const tested = rows.filter(r => r.overall != null);
  const focus = tested.slice().sort((a, b) => (a.overall - b.overall) || (b.tries - a.tries)).slice(0, 6);
  // weakest question types from the drills (needs the drill files of the chapters you have tried)
  const typeAcc = {};
  for (const c of Object.keys(tags).map(Number).sort((a, b) => a - b).slice(0, 40)) {
    const D = await rj(`_Data/drill/${String(c).padStart(2, "0")}.json`, []);
    for (const [i, ok, n] of tags[c]) { const it = D[i]; if (!it) continue; const k = `${c}|${it.tag || "Mixed"}`; const t = typeAcc[k] = typeAcc[k] || { c, tag: it.tag || "Mixed", ok: 0, n: 0 }; t.ok += ok; t.n += n; }
  }
  const types = Object.values(typeAcc).filter(t => t.n >= 2).map(t => Object.assign(t, { v: 100 * t.ok / t.n })).sort((a, b) => a.v - b.v || b.n - a.n);
  const bands = HX_BANDS.map(([name, a, b, page]) => { const rs = rows.filter(r => r.n >= a && r.n <= b && r.overall != null); return { name, page, a, b, n: rs.length, of: rows.filter(r => r.n >= a && r.n <= b).length, v: rs.length ? rs.reduce((s, r) => s + r.overall, 0) / rs.length : null }; });
  const cell = v => `<td class="hx-c" style="background:${hxCol(v)};color:${hxTxt(v)}">${v == null ? "·" : Math.round(v) + "%"}</td>`;
  let h = `<div class="hx-top"><div class="ot-panel"><div class="ot-k">Focus next</div>${focus.length ? focus.map(r => `<div class="hx-f2"><a class="hx-f" data-l="${notes(r.n)}"><span>${r.n}</span><em>${hxEsc(r.title)}</em><b style="color:${hxTxt(r.overall)}">${Math.round(r.overall)}%</b></a><a class="ot-chip" data-l="${link(r.n)}">Practise</a><a class="ot-chip" data-l="${band(r.n)[3]}">Drill</a></div>`).join("")
      : `<div class="ot-muted">No scores yet. Do some drills, a mini paper or a practice paper and this fills in.</div>`}</div>
    <div class="ot-panel"><div class="ot-k">By level</div>${bands.map(b => `<a class="hx-bar" data-l="${b.page}"><span>${b.name}</span><div class="ot-bar"><i style="width:${b.v || 0}%;background:${hxTxt(b.v)}"></i></div><b>${b.v == null ? "–" : Math.round(b.v) + "%"}</b><em class="ot-muted">${b.n}/${b.of} ch</em></a>`).join("")}</div></div>`;
  h += `<div class="ot-panel"><div class="ot-k">Weakest question types (from the drills)</div>${types.length ? `<div class="hx-types">${types.slice(0, 18).map(t => `<a class="hx-ty" data-l="${link(t.c)}" style="background:${hxCol(t.v)};color:${hxTxt(t.v)}"><b>${Math.round(t.v)}%</b><span>${hxEsc(t.tag)}</span><em>ch ${t.c} · ${t.n} tries</em></a>`).join("")}</div>`
    : `<div class="ot-muted">Answer some questions in the Question Drill or a level drill and the question types you find hardest show up here.</div>`}</div>`;
  const untested = rows.filter(r => r.overall == null);
  h += `<div class="ot-panel"><div class="ot-k">By chapter</div><table class="hx-t"><thead><tr><th>Chapter</th><th>Drills</th><th>Trainers</th><th>Q bank</th><th>Mocks</th><th>Papers</th><th>Recall</th><th>Mistakes</th><th>Overall</th></tr></thead><tbody>
    ${rows.map(r => `<tr><td><a class="hx-ch" data-l="${notes(r.n)}"><span>${r.n}</span>${hxEsc(r.title)}</a></td>${cell(r.drill)}${cell(r.train)}${cell(r.qb)}${cell(r.mock)}${cell(r.paper)}${cell(r.recall)}<td class="hx-c" style="background:${r.mist ? `rgba(251,113,133,${Math.min(0.85, 0.2 + r.mist * 0.08)})` : "transparent"}">${r.mist || "·"}</td>${cell(r.overall)}</tr>`).join("")}</tbody></table>
    <div class="ot-muted" style="margin-top:6px">${untested.length} of ${rows.length} chapters not tested yet. Overall weights each source by how many questions you have done; each logged mistake takes off 2%.</div></div>`;
  const box = dv.container.createDiv({ cls: "ot hx" }); box.innerHTML = h;
  box.querySelectorAll("[data-l]").forEach(a => a.onclick = e => { e.preventDefault(); app.workspace.openLinkText(a.dataset.l, "", false); });
}
