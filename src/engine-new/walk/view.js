// Step-by-step walkthroughs: one worked example per chapter, revealed a step at a time.  await dv.view("_Scripts/walk", {c?})
// Data: _Data/walk.json [{id, c, title, name, q, steps: [{p, w}], ans}]. Ratings: _Data/walk-results.json {id: {n, ok, last}}.
const WK_RES = "_Data/walk-results.json";
const wkEsc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const wkMath = s => { s = wkEsc(s); try { if (window.katex) s = s.replace(/\$\$([^$]+)\$\$/g, (_, x) => katex.renderToString(x.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"), { throwOnError: false, displayMode: true })).replace(/\$([^$]+)\$/g, (_, x) => katex.renderToString(x.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"), { throwOnError: false })); } catch (e) {} return s.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>"); };
if (typeof dv !== "undefined") {
  const ad = app.vault.adapter, o = input || {};
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const wj = async (p, v) => { if (!(await ad.exists("_Data"))) await ad.mkdir("_Data"); await ad.write(p, JSON.stringify(v)); };
  const W = await rj("_Data/walk.json", []), root = dv.container.createDiv({ cls: "ot wk" });
  let R = await rj(WK_RES, {});
  let cur = o.c ? W.findIndex(w => w.c === Number(o.c)) : Number(localStorage.getItem("oc-wk-i") || 0); if (!(cur >= 0 && cur < W.length)) cur = 0;
  let shown = 0, all = false;
  const draw = () => {
    const w = W[cur]; if (!w) { root.innerHTML = `<div class="ot-muted">No walkthroughs yet.</div>`; return; }
    localStorage.setItem("oc-wk-i", cur);
    const r = R[w.id], done = shown >= w.steps.length;
    root.innerHTML = `<div class="wk-top"><select class="wk-pick">${W.map((x, i) => `<option value="${i}" ${i === cur ? "selected" : ""}>${x.c}. ${wkEsc(x.title)} · ${wkEsc(x.name.replace(/\$/g, ""))}${R[x.id] ? (R[x.id].ok ? " ✓" : " ↻") : ""}</option>`).join("")}</select>
        <button class="ot-btn wk-prev">◀</button><button class="ot-btn wk-next">▶</button><button class="ot-btn wk-hard" title="Next one you marked Again, or not done yet">Next to practise</button></div>
      <div class="wk-card"><div class="wk-ch">Chapter ${w.c} · ${wkEsc(w.title)}</div><h3 class="wk-name">${wkMath(w.name)}</h3><div class="wk-q">${wkMath(w.q)}</div>
        <ol class="wk-steps">${w.steps.map((s, i) => `<li class="${i < shown ? "is-on" : i === shown ? "is-next" : ""}"><div class="wk-p">${wkMath(s.p)}</div>${i < shown ? `<div class="wk-w">${wkMath(s.w)}</div>` : i === shown ? `<button class="ot-btn is-main wk-show">Think, then reveal step ${i + 1}</button>` : ""}</li>`).join("")}</ol>
        ${done || all ? `<div class="wk-ans"><span class="ot-k">Answer</span> ${wkMath(w.ans)}</div>
          <div class="wk-rate"><span>How did it go?</span><button class="ot-btn is-good wk-ok">Got it</button><button class="ot-btn wk-again">Again</button>${r ? `<span class="ot-muted">last time: ${r.ok ? "got it" : "again"}</span>` : ""}</div>`
          : `<div class="wk-acts"><button class="ot-btn wk-all">Show every step</button><button class="ot-btn wk-only">Show the answer only</button></div>`}</div>
      <div class="ot-muted wk-foot">${W.length} walkthroughs · ${Object.values(R).filter(x => x.ok).length} marked got it</div>`;
    const on = (c, f) => { const b = root.querySelector(c); if (b) b.onclick = f; };
    on(".wk-show", () => { shown++; draw(); }); on(".wk-all", () => { shown = w.steps.length; draw(); }); on(".wk-only", () => { all = true; draw(); });
    on(".wk-prev", () => { cur = (cur - 1 + W.length) % W.length; shown = 0; all = false; draw(); }); on(".wk-next", () => { cur = (cur + 1) % W.length; shown = 0; all = false; draw(); });
    on(".wk-hard", () => { for (let k = 1; k <= W.length; k++) { const j = (cur + k) % W.length, x = R[W[j].id]; if (!x || !x.ok) { cur = j; break; } } shown = 0; all = false; draw(); });
    root.querySelector(".wk-pick").onchange = e => { cur = Number(e.target.value); shown = 0; all = false; draw(); };
    const rate = async ok => { const x = R[w.id] = R[w.id] || { n: 0, ok: 0 }; x.n++; x.ok = ok ? 1 : 0; x.last = Date.now(); await wj(WK_RES, R);
      const A = await rj("_Data/activity.json", []); A.push({ t: Date.now(), k: "walk", s: ok ? 1 : 0, c: w.c }); await ad.write("_Data/activity.json", JSON.stringify(A.slice(-20000)));
      const tr = await rj("_Data/tr-results.json", {}); (tr.walk = tr.walk || {})[w.id] = { n: x.n, ok: ok ? 1 : 0, last: Date.now(), c: w.c }; await wj("_Data/tr-results.json", tr);
      cur = (cur + 1) % W.length; shown = 0; all = false; draw(); };
    on(".wk-ok", () => rate(true)); on(".wk-again", () => rate(false));
  };
  draw();
}
