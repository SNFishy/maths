// "Continue where you left off" bar for Home.  await dv.view("_Scripts/continue")
if (typeof dv !== "undefined") {
  if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
  const ad = app.vault.adapter, esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const SKIP = /^(00 Home|Chapters|Practise|Trainers|University|Look Up|Progress|Search)\.md$|^_|\.(json|canvas)$/;
  const recent = (app.workspace.getLastOpenFiles ? app.workspace.getLastOpenFiles() : []).filter(p => !SKIP.test(p.split("/").pop()) && !p.startsWith("_") && app.vault.getAbstractFileByPath(p));
  const act = await rj("_Data/activity.json", []);
  const KIND = {"t-flip": ["Flashcard Flip", "flashcard flip"], "glossary": ["Glossary Quiz", "glossary quiz"], "t-define": ["Define It", "define it"], "t-eqrecall": ["Formula Recall", "formula recall"], "t-symbols": ["Notation", "notation"], "t-results": ["Standard Results", "standard results"], "t-exact": ["Exact Values", "exact values"], "t-cloze": ["Fill the Gap", "fill the gap"], "t-tf": ["True or False", "true or false"], "t-speed": ["Speed Round", "speed round"], "t-why": ["Explain Why", "explain why"], "t-concept": ["Concept Check", "concept check"], "t-oddone": ["Odd One Out", "odd one out"], "t-classify": ["Sort It", "sort it"], "t-order": ["Put It in Order", "put it in order"], "t-cause": ["If This, Then That", "if this, then that"], "t-mistake": ["Spot the Mistake", "spot the mistake"], "t-method": ["Pick the Method", "pick the method"], "t-derive": ["Build the Proof", "build the proof"], "t-teach": ["Teach It Back", "teach it back"], "t-gaps": ["Proof Gaps", "proof gaps"], "walk": ["Step-by-Step Walkthroughs", "step-by-step walkthroughs"], "t-drill": ["Question Drill", "question drill"], "t-pure": ["A-level Pure Drill", "a-level pure drill"], "t-applied": ["Stats and Mechanics Drill", "stats and mechanics drill"], "t-further": ["Further Maths Drill", "further maths drill"], "t-y1": ["Year 1 Drill", "year 1 drill"], "t-y2": ["Year 2 Drill", "year 2 drill"], "t-y3": ["Year 3 Drill", "year 3 drill"], "t-calculus": ["Calculus Drill", "calculus drill"], "t-algebra": ["Algebra Drill", "algebra drill"], "t-prob": ["Probability Drill", "probability drill"], "qbank": ["Question Bank", "question bank"], "chq": ["Chapter Questions", "chapter questions"], "daily": ["Daily 10", "daily 10"], "mini": ["Mini Papers", "mini papers"], "mock": ["Mock Exams", "mock exams"], "paper": ["Practice Papers", "practice papers"], "srs": ["Spaced Review", "spaced review"], "redo": ["Redo Mistakes", "redo mistakes"], "t-command": ["Command Words", "command words"], "t-examiner": ["Mark It Yourself", "mark it yourself"], "t-explain": ["Explain and Interpret", "explain and interpret"]};
  const last = [...act].reverse().find(a => KIND[a.k]);
  const ago = t => { const m = Math.round((Date.now() - t) / 6e4); return m < 60 ? `${m} min ago` : m < 1440 ? `${Math.round(m / 60)} h ago` : `${Math.round(m / 1440)} d ago`; };
  const left = app.workspace.leftSplit;
  const bar = dv.container.createDiv({ cls: "oc-cont" });
  const name = p => p.split("/").pop().replace(/\.md$/, "");
  const where = p => { const f = p.split("/"); return f.length > 1 ? f[f.length - 2].replace(/^\d+\s+/, "") : ""; };
  let h = `<div class="oc-cont-l"><span class="oc-cont-k">Continue</span>`;
  if (recent.length) h += `<a class="oc-cont-main" data-p="${esc(recent[0])}"><b>${esc(name(recent[0]))}</b><em>${esc(where(recent[0]))}</em></a>` + recent.slice(1, 4).map(p => `<a class="oc-cont-chip" data-p="${esc(p)}">${esc(name(p))}</a>`).join("");
  else h += `<span class="oc-cont-none">Nothing opened yet. Start with Chapter 1 or the Daily 10.</span>`;
  if (last) h += `<a class="oc-cont-chip is-act" data-l="${esc(KIND[last.k][0])}" data-c="${last.k === "qbank" && last.c ? last.c : ""}">Last practice: ${esc(KIND[last.k][1])}${last.c ? ` · ch ${esc(last.c)}` : ""} <small>${ago(last.t)}</small></a>`;
  h += `</div>`;
  if (left) h += `<button class="oc-cont-side" title="Show or hide the left sidebar. Obsidian remembers your choice. To use a key instead, set one for Toggle left sidebar in Settings, Hotkeys.">${left.collapsed ? "Show sidebar" : "Hide sidebar"}</button>`;
  bar.innerHTML = h;
  bar.querySelectorAll("[data-p]").forEach(a => a.onclick = e => { e.preventDefault(); const f = app.vault.getAbstractFileByPath(a.dataset.p); if (f) app.workspace.getLeaf(e.ctrlKey || e.metaKey).openFile(f); });
  bar.querySelectorAll("[data-l]").forEach(a => a.onclick = e => { e.preventDefault(); if (a.dataset.c) { const st = JSON.parse(localStorage.getItem("oc-qb") || "{}"); st.c = a.dataset.c; localStorage.setItem("oc-qb", JSON.stringify(st)); } app.workspace.openLinkText(a.dataset.l, "", false); });
  const sb = bar.querySelector(".oc-cont-side");
  const lab = () => { if (sb) sb.textContent = left.collapsed ? "Show sidebar" : "Hide sidebar"; };
  if (sb) sb.onclick = () => { left.toggle ? left.toggle() : (left.collapsed ? left.expand() : left.collapse()); setTimeout(lab, 50); };
  if (sb && app.workspace.on && dv.component && dv.component.registerEvent) dv.component.registerEvent(app.workspace.on("layout-change", lab));
}
