// Challenges: 25 topics x 500 new questions, difficulty 1-5 (100 at each level).
//   await dv.view("_Scripts/challenge", {hub: true})   the topic grid with progress
//   await dv.view("_Scripts/challenge", {key: "integration"})   one topic: level tabs, a 100-tile board per level, typed answers
// Data: _Data/challenge.json [{key, title, icon, c, blurb, page, n}] and _Data/challenge/<key>.json {items: [{id, q, ans, chk, work, mk, lvl}]}.
// Results: _Data/challenge-results.json {id: {n, ok, last_s, last, h}}. Each answer also goes to tr-results under "ch-<key>"
// (chapter c = the topic's main chapter, so Weak Spots counts it), to activity.json (k "challenge") and, if wrong, to auto-mistakes.
const CH_RES = "_Data/challenge-results.json";
const CH_LV = [[1, "Warm-up", "Routine: one idea, one or two steps"], [2, "Standard", "A typical exam question"], [3, "Hard", "The hardest A-level parts and Further Maths"],
  [4, "Challenge", "Several steps, STEP / MAT style"], [5, "Extreme", "University and olympiad flavour"]];
const chEsc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const chMath = s => { s = chEsc(s); try { if (window.katex) s = s.replace(/\$\$([^$]+)\$\$/g, (_, x) => katex.renderToString(x.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"), { throwOnError: false, displayMode: true })).replace(/\$([^$]+)\$/g, (_, x) => katex.renderToString(x.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"), { throwOnError: false })); } catch (e) {} return s.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>"); };

if (typeof dv !== "undefined") {
  const ad = app.vault.adapter, o = input || {};
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const wj = async (p, v) => { if (!(await ad.exists("_Data"))) await ad.mkdir("_Data"); await ad.write(p, JSON.stringify(v)); };
  const root = dv.container.createDiv({ cls: "ot tr chg" });
  const IDX = await rj("_Data/challenge.json", []);
  let RES = await rj(CH_RES, {});
  const open = l => app.workspace.openLinkText(l, "", false);
  const wire = el => el.querySelectorAll("[data-l]").forEach(a => a.onclick = e => { e.preventDefault(); open(a.dataset.l); });
  const tally = key => { const lv = [0, 0, 0, 0, 0, 0], tr = [0, 0, 0, 0, 0, 0]; for (const [id, r] of Object.entries(RES)) { const m = id.match(/^(.+)-(\d)-\d+$/); if (!m || m[1] !== key) continue; tr[m[2]]++; if (r.last_s >= 1 || r.ok > 0) lv[m[2]]++; } return { lv, tr, solved: lv.reduce((a, b) => a + b, 0), tried: tr.reduce((a, b) => a + b, 0) }; };

  if (o.hub) {
    // ------------------------------------------------------------------ hub: every topic with its progress
    const T = IDX.map(t => Object.assign({}, t, tally(t.key)));
    const tot = T.reduce((a, t) => a + t.n, 0), sol = T.reduce((a, t) => a + t.solved, 0), tri = T.reduce((a, t) => a + t.tried, 0);
    const top = T.filter(t => t.solved).sort((a, b) => b.solved - a.solved)[0];
    const hardest = T.map(t => ({ t, l: [5, 4, 3, 2, 1].find(l => t.lv[l] > 0) || 0 })).sort((a, b) => b.l - a.l)[0];
    let h = `<div class="ot-stats"><div class="ot-stat"><b>${sol.toLocaleString()}<small>/${tot.toLocaleString()}</small></b><span>solved</span></div><div class="ot-stat"><b>${tri.toLocaleString()}</b><span>tried</span></div>
      <div class="ot-stat"><b>${top ? chEsc(top.title.split(" ")[0]) : "–"}</b><span>most solved topic</span></div><div class="ot-stat"><b>${hardest && hardest.l ? "Level " + hardest.l : "–"}</b><span>highest level cracked</span></div></div>`;
    h += `<div class="chg-lvkey">${CH_LV.map(([n, nm, d]) => `<span class="chg-lk chg-l${n}" title="${chEsc(d)}"><b>${n}</b> ${nm}</span>`).join("")}</div>`;
    h += `<div class="chg-grid">${T.map(t => `<a class="chg-topic" data-l="${chEsc(t.page)}"><div class="chg-ti"><span class="chg-ic">${String(T.indexOf(t) + 1).padStart(2, "0")}</span><b>${chEsc(t.title)}</b></div><div class="ot-muted chg-bl">${chEsc(t.blurb)}</div>
        <div class="chg-lvs">${[1, 2, 3, 4, 5].map(l => `<i class="chg-l${l}" title="Level ${l}: ${t.lv[l]}/100 solved"><s style="height:${t.lv[l]}%"></s></i>`).join("")}</div><div class="chg-ct"><b>${t.solved}</b>/${t.n} solved</div></a>`).join("")}</div>`;
    root.innerHTML = h; wire(root);
  } else {
    // ------------------------------------------------------------------ one topic
    const meta = IDX.find(t => t.key === o.key) || { key: o.key, title: o.key, c: null };
    const D = await rj(`_Data/challenge/${o.key}.json`, { items: [] });
    if (!window.ocMath) { try { await dv.view("_Scripts/mathcheck"); } catch (e) {} }
    const OM = window.ocMath, ITEMS = D.items || [];
    const KEY = "oc-chg-" + o.key, st = Object.assign({ lvl: 1, i: 0 }, JSON.parse(localStorage.getItem(KEY) || "{}"));
    const keep = () => localStorage.setItem(KEY, JSON.stringify(st));
    const lvItems = l => ITEMS.filter(x => x.lvl === l);
    let done = null, hint = 0;
    const state = x => { const r = RES[x.id]; return !r ? "new" : r.last_s >= 1 ? "ok" : r.ok > 0 ? "was" : "bad"; };
    const record = async (x, s, given) => {
      RES = await rj(CH_RES, {}); const r = RES[x.id] = RES[x.id] || { n: 0, ok: 0 }; r.n++; r.ok += s; r.last_s = s; r.last = Date.now(); if (hint) r.h = (r.h || 0) + 1; await wj(CH_RES, RES);
      const TR = await rj("_Data/tr-results.json", {}); const tk = "ch-" + o.key; const y = (TR[tk] = TR[tk] || {})[x.id] = TR[tk][x.id] || { n: 0, ok: 0 }; y.n++; y.ok += s; y.last_s = s; y.last = Date.now(); y.c = meta.c; await wj("_Data/tr-results.json", TR);
      const A = await rj("_Data/activity.json", []); A.push({ t: Date.now(), k: "challenge", s, c: meta.c, lvl: x.lvl }); await wj("_Data/activity.json", A.slice(-20000));
      if (s < 1) { const m = await rj("_Data/auto-mistakes.json", []); if (!m.some(z => z.q === x.q)) m.push({ t: Date.now(), src: `${meta.title} challenge (level ${x.lvl})`, q: x.q, a: "$" + x.ans + "$", c: meta.c }); await wj("_Data/auto-mistakes.json", m.slice(-400)); }
    };
    const go = (l, i) => { st.lvl = l; st.i = i; keep(); done = null; hint = 0; draw(); };
    const nextUnsolved = () => { const L = lvItems(st.lvl); for (let k = 1; k <= L.length; k++) { const j = (st.i + k) % L.length; if (state(L[j]) !== "ok") return go(st.lvl, j); } if (st.lvl < 5) go(st.lvl + 1, 0); else go(st.lvl, (st.i + 1) % L.length); };
    const draw = () => {
      const t = tally(o.key), L = lvItems(st.lvl); if (!L.length) { root.innerHTML = `<div class="ot-muted">This topic's questions are missing.</div>`; return; }
      if (st.i >= L.length) st.i = 0;
      const x = L[st.i], lv = CH_LV[st.lvl - 1];
      let h = `<div class="chg-tabs">${CH_LV.map(([n, nm]) => `<button class="chg-tab chg-l${n} ${n === st.lvl ? "is-on" : ""}" data-v="${n}"><b>${n}</b><span>${nm}</span><em>${t.lv[n]}/100</em></button>`).join("")}</div>`;
      h += `<div class="ot-muted chg-ld">Level ${lv[0]} · ${lv[1]}: ${lv[2]}. ${t.solved}/${ITEMS.length} solved in this topic.</div>`;
      h += `<div class="chg-board">${L.map((y, i) => `<button class="chg-sq is-${state(y)} ${i === st.i ? "is-cur" : ""}" data-i="${i}" title="Question ${i + 1}">${i + 1}</button>`).join("")}</div>`;
      h += `<div class="ot-panel chg-card chg-l${st.lvl}"><div class="chg-qh"><span class="ot-badge">Level ${st.lvl}</span><span class="ot-badge">Q${st.i + 1} of 100</span>${x.mk ? `<span class="ot-muted">${x.mk} mark${x.mk > 1 ? "s" : ""}</span>` : ""}${RES[x.id] ? `<span class="ot-muted">tried ${RES[x.id].n}×</span>` : ""}</div><div class="chg-q">${chMath(x.q)}</div>`;
      if (done) {
        h += `<div class="tr-res ${done.s >= 1 ? "" : "is-bad"}"><b>${done.s >= 1 ? "✓ Correct" : done.given ? "✗ Not quite" : "Solution"}</b><div class="tr-ex">${done.given ? `You wrote <i>${chEsc(done.given)}</i>${done.why ? ` · ${chEsc(done.why)}` : ""} · ` : ""}answer: <b>${chMath("$" + x.ans + "$")}</b></div></div>
          <details class="tr-work" open><summary>Worked solution</summary>${(x.work || []).map(l => `<div>${chMath(l)}</div>`).join("")}</details>
          <div class="ot-row">${done.s < 1 && done.given ? `<button class="ot-btn chg-retry">Try again</button><button class="ot-btn chg-over">I was right, count it</button>` : ""}<button class="ot-btn is-main chg-next" style="margin-left:auto">Next unsolved ▶</button></div>`;
      } else {
        h += `<div class="ot-row"><input class="tr-in chg-in" placeholder="Type your answer, e.g. 3/4, 2sqrt(3), x^2 - 1, x = 2, x = -3" autocomplete="off" spellcheck="false"><button class="ot-btn is-main chg-chk">Check</button>
            <button class="ot-btn chg-hint" ${hint >= (x.work || []).length - 1 ? "disabled" : ""}>Hint${hint ? ` ${hint + 1}` : ""}</button><button class="ot-btn chg-show">Show solution</button></div>
          <div class="tr-prev ot-muted">Preview: <span class="chg-pv"></span></div>${hint ? `<div class="chg-hints">${x.work.slice(0, hint).map((l, i) => `<div><span class="ot-k">Hint ${i + 1}</span> ${chMath(l)}</div>`).join("")}</div>` : ""}
          <details class="tr-help"><summary class="ot-muted">How to type maths</summary><div class="ot-muted">Fractions <code>3/4</code> · powers <code>x^2</code>, <code>e^(2x)</code> · roots <code>sqrt(5)</code> · π <code>pi</code> · logs <code>ln(x)</code> · trig <code>sin(2x)</code> · several answers <code>x = 1, x = -2</code> · points <code>(1, -2)</code> · matrices <code>1, 2; 3, 4</code> · complex <code>3 - 2i</code>. Decimals are marked to the accuracy the question asks for (3 s.f. if it doesn't say).</div></details>`;
      }
      h += `</div><div class="ot-row chg-nav"><button class="ot-btn chg-prev">◀ Previous</button><button class="ot-btn chg-rand">Random unsolved</button><button class="ot-btn chg-skip">Next ▶</button></div>`;
      root.innerHTML = h;
      const on = (c, f) => { const b = root.querySelector(c); if (b) b.onclick = f; };
      root.querySelectorAll(".chg-tab").forEach(b => b.onclick = () => { const l = Number(b.dataset.v); const LL = lvItems(l); const j = LL.findIndex(y => state(y) !== "ok"); go(l, j < 0 ? 0 : j); });
      root.querySelectorAll(".chg-sq").forEach(b => b.onclick = () => go(st.lvl, Number(b.dataset.i)));
      on(".chg-prev", () => go(st.lvl, (st.i - 1 + L.length) % L.length)); on(".chg-skip", () => go(st.lvl, (st.i + 1) % L.length));
      on(".chg-rand", () => { const U = L.map((y, i) => i).filter(i => state(L[i]) !== "ok" && i !== st.i); if (U.length) go(st.lvl, U[Math.floor(Math.random() * U.length)]); });
      on(".chg-next", nextUnsolved); on(".chg-retry", () => { done = null; draw(); });
      on(".chg-over", async () => { RES = await rj(CH_RES, {}); const r = RES[x.id]; if (r) { r.ok += 1; r.last_s = 1; await wj(CH_RES, RES); } const TR = await rj("_Data/tr-results.json", {}); const y = (TR["ch-" + o.key] || {})[x.id]; if (y) { y.ok += 1; y.last_s = 1; await wj("_Data/tr-results.json", TR); } done.s = 1; draw(); });
      const inp = root.querySelector(".chg-in"), pv = root.querySelector(".chg-pv");
      const check = async v => { let r = { ok: false }; try { r = v.trim() ? OM.check(v, x.chk) : { ok: false }; } catch (e) {} const s = r.ok ? 1 : 0; let why = r.why || ""; if (!r.ok && v.trim() && !why) { try { why = OM.diagnose(v, x.chk, x.q) || ""; } catch (e) {} } done = { s, given: v.trim(), why }; await record(x, s, v); draw(); };
      if (inp) {
        inp.focus();
        inp.oninput = () => { const tx = OM && inp.value.trim() ? OM.toTex(inp.value) : null; try { pv.innerHTML = tx ? katex.renderToString(tx, { throwOnError: false }) : inp.value.trim() ? "<i>can't read that yet</i>" : ""; } catch (e) { pv.textContent = tx || ""; } };
        inp.onkeydown = e => { if (e.key === "Enter" && inp.value.trim()) check(inp.value); };
        on(".chg-chk", () => inp.value.trim() && check(inp.value)); on(".chg-show", () => check(""));
        on(".chg-hint", () => { const v = inp.value; hint++; draw(); const i2 = root.querySelector(".chg-in"); if (i2) { i2.value = v; i2.dispatchEvent(new Event("input")); } });
      } else { const b = root.querySelector(".chg-next"); if (b) setTimeout(() => b.focus(), 0); }
    };
    draw();
  }
}
