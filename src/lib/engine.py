"""Copy OrgChem's _Scripts engine into the new vault and retarget the chemistry-specific parts."""
import os, re, shutil, json
from registry import TRAINERS

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "engine-scripts")
NEW = os.path.join(HERE, "engine-new")

DROP = {"lib", "model3d", "m3lib", "mol3d", "molcard", "molindex", "mechanim", "mechindex", "mechpick", "mechwhy", "drills", "errors",
        "player", "predict", "stereo", "synth", "usynth", "uspec", "spectra", "spectro", "msfrag", "nmrtree", "ctests", "named", "reagents",
        "rxnmap", "ptable", "pka", "conj", "subsim", "energy", "chiral", "drugs", "polymers", "peri", "collect", "coins", "databook",
        "dbtable", "motd", "drawmech", "timeline"}


class Patch:
    def __init__(self, dst):
        self.dst = dst

    def rep(self, rel, old, new, count=1, regex=False):
        p = os.path.join(self.dst, rel)
        s = open(p, encoding="utf-8").read()
        if regex:
            s2, n = re.subn(old, new, s, count=0 if count == 0 else count, flags=re.S)
        else:
            n = s.count(old)
            s2 = s.replace(old, new) if count == 0 else s.replace(old, new, count)
        assert n >= 1, f"patch failed in {rel}: {old[:80]!r}"
        open(p, "w", encoding="utf-8").write(s2)


def tools_js(extra_first=()):
    rows = [list(x) for x in extra_first]
    for k, page, icon, desc, grp, script in TRAINERS:
        rows.append([k, icon, page])
    return json.dumps(rows, ensure_ascii=False)


def build(dst, counts):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    for d in sorted(os.listdir(SRC)):
        if d in DROP:
            continue
        shutil.copytree(os.path.join(SRC, d), os.path.join(dst, d))
    for d in sorted(os.listdir(NEW)):
        if os.path.exists(os.path.join(dst, d)):
            shutil.rmtree(os.path.join(dst, d))
        shutil.copytree(os.path.join(NEW, d), os.path.join(dst, d))
    P = Patch(dst)
    tr_kinds = [t[0] for t in TRAINERS]

    # ---------- chapter steps: Mechanisms -> Derivations
    P.rep("chapters/view.js", 'const CP_COLS = ["Source", "Simple", "Mechs", "Cards", "Questions", "Paper"];', 'const CP_COLS = ["Source", "Simple", "Derivs", "Cards", "Questions", "Paper"];')
    P.rep("chapters/view.js", 'Mechs: "Mechanisms"', 'Derivs: "Proofs"')
    P.rep("chapters/view.js", "${c.mechanisms} mechanisms", "${c.mechanisms} proofs")
    # chapter parts may list their chapters explicitly (Pure / Mechanics / Statistics tabs)
    P.rep("chapters/view.js", "const all = Object.keys(chapters).map(Number).sort((a, b) => a - b);\n    const done", "const all = Object.keys(chapters).map(Number).sort((a, b) => a - b);\n    const mine = (input && input.parts) ? all.filter(n => parts.some(([, a, b, only]) => only ? only.includes(n) : n >= a && n <= b)) : all;\n    const done")
    P.rep("chapters/view.js", "const tot = all.reduce((s, n) => s + done(n), 0), max = all.length * CP_COLS.length;", "const tot = mine.reduce((s, n) => s + done(n), 0), max = mine.length * CP_COLS.length;")
    P.rep("chapters/view.js", "<span>of all chapter steps ticked</span>", "<span>${mine.length === all.length ? \"of all chapter steps ticked\" : `of the steps in these ${mine.length} chapters ticked`}</span>")
    P.rep("chapters/view.js", '${T[`${nn(n)}|${col}`] ? "✓ " : ""}${col}</a>', '${T[`${nn(n)}|${col}`] ? "✓ " : ""}${({ Simple: "Summary", Derivs: "Proofs", Questions: "Qs" })[col] || col}</a>')
    P.rep("chapters/view.js", "for (const [name, a, b] of parts) {", "for (const [name, a, b, only] of parts) {")
    P.rep("chapters/view.js", "const ns = all.filter(n => n >= a && n <= b)", "const ns = all.filter(n => only ? only.includes(n) : n >= a && n <= b)")
    P.rep("chapters/view.js", "<em>Chapters ${a}–${Math.min(b, all[all.length - 1])}</em>", "<em>${only ? (only.length > 1 ? `${only.length} chapters` : `Chapter ${only[0]}`) : `Chapters ${a}–${Math.min(b, all[all.length - 1])}`}</em>")
    P.rep("home/view.js", 'Mechs: "Mechanisms"', 'Derivs: "Proofs"')
    P.rep("home/view.js", '<button class="hm-study">▶ Study session</button>', '<button class="hm-study">Start a study session</button>')
    P.rep("home/view.js", '"Mechs"', '"Derivs"', count=0)
    P.rep("home/view.js", "${ch.mechanisms} mechanisms", "${ch.mechanisms} proofs")
    P.rep("home/view.js", '[["Chapters", chs.length], ["Mechanisms", hs.mechs || 0], ["3D molecules", hs.mols || 0], ["Flashcards", st.total], ["Questions", qTot], ["Papers", papers.length], ["Data Book tables", `${tablesOk}/${tables}`],',
          '[["Chapters", chs.length], ["Proofs", hs.mechs || 0], ["Drill questions", hs.mols || 0], ["Flashcards", st.total], ["Questions", qTot], ["Challenges", (hs.chal || 0).toLocaleString()], ["Papers", papers.length], ["Trainers", hs.trainers || 43],')
    P.rep("home/view.js", "// Home dashboard for the Organic Chemistry vault.", "// Home dashboard for the Maths vault.")
    P.rep("readtrack/view.js", '["Mechs", "Mechanisms", "⚗️"]', '["Derivs", "Proofs", "✍️"]')
    P.rep("plan/view.js", '["Mechs", "Mechanisms", 2]', '["Derivs", "Proofs", 2]')
    P.rep("planner/view.js", '["Mechanisms", "Mechanisms", "🎯", 25]', '["Proofs", "Derivations", "✍️", 25]')
    # planner: choose which levels your exam covers, so the plan only uses those chapters
    P.rep("planner/view.js", 'const S = Object.assign({ goal: "", mins: 60, days: [1, 2, 3, 4, 5, 6], done: {} }, await rj(PN_FILE, {}));',
          'const S = Object.assign({ goal: "", mins: 60, days: [1, 2, 3, 4, 5, 6], done: {}, scope: ["ap", "as"] }, await rj(PN_FILE, {}));\n    const PN_SC = [["ap", "A-level Pure", 1, 19], ["as", "Stats + Mechanics", 20, 27], ["fm", "Further Maths", 28, 36], ["y1", "Uni Year 1", 37, 46], ["y2", "Uni Year 2", 47, 55], ["y3", "Uni Year 3", 56, 62]];')
    P.rep("planner/view.js", 'const chs = Object.keys(chapters).map(Number).sort((a, b) => a - b);',
          'const chs = Object.keys(chapters).map(Number).sort((a, b) => a - b).filter(c => PN_SC.some(([k, , a, b]) => S.scope.includes(k) && c >= a && c <= b));')
    P.rep("planner/view.js", '<span class="pn-days">', '<span class="pn-scope"><span class="ot-k">My exam covers</span>${PN_SC.map(([k, t]) => `<button class="pn-d pn-sc ${S.scope.includes(k) ? "is-on" : ""}" data-s="${k}">${t}</button>`).join("")}</span><span class="pn-days">')
    P.rep("planner/view.js", 'box.querySelector(".pn-mins").onchange = e => { S.mins = Number(e.target.value); save(); };',
          'box.querySelector(".pn-mins").onchange = e => { S.mins = Number(e.target.value); save(); };\n    box.querySelectorAll(".pn-sc").forEach(b => b.onclick = () => { const k = b.dataset.s; S.scope = S.scope.includes(k) ? S.scope.filter(x => x !== k) : [...S.scope, k]; if (!S.scope.length) S.scope = [k]; save(); });')
    P.rep("planner/view.js", 'items.push({ t: "Mini-paper", ch: 0, l: "Mini Papers", i: "⏱️", m: 30, note: "30 marks across all chapters" });',
          'items.push(di % 2 ? { t: "Mini-paper", ch: 0, l: "Mini Papers", i: "⏱️", m: 30, note: "30 marks, pick your level" } : { t: "Full paper, exam conditions", ch: 0, l: "Practice Papers", i: "📝", m: 120, note: "timed, with grade boundaries" });')
    # ---------- search: chapters, definitions, equations, trainers (no reagents/mechanisms/molecules)
    P.rep("search/view.js", 'rj("_Data/reagents.json", [])', 'Promise.resolve([])')
    P.rep("search/view.js", 'rj("_Data/mechanisms.json", [])', 'rj("_Data/equations.json", [])')
    P.rep("search/view.js", '["Mechanisms", "Mechanisms"]', '["Formulae", "Formulae"]')
    P.rep("search/view.js", 'for (const m of mech) add("Mechanisms", m.name, `Chapter ${m.chapter}${m.overall ? " · " + m.overall : ""}`, { link: `${m.page}#${m.name.replace(/[#^|\\[\\]]/g, " ")}` }, (m.reagents || []).join(" ") + " " + (m.type || []).join(" "));',
          'for (const m of mech) add("Formulae", m.name, `Chapter ${m.chapter} · formula`, { link: `${m.page}#${m.name.replace(/[#^|\\[\\]]/g, " ")}` }, (m.where || "") + " " + (m.use || ""));')
    P.rep("search/view.js", 'p.startsWith("07 Molecules/") ? "Molecules" : p.startsWith("05 Data Book/") ? "Data Book" : p.startsWith("08 Study Tools/Spectra/") ? "Spectra" : p.startsWith("04 Mechanisms/") ? "Mechanisms" : "Pages"',
          'p.startsWith("05 Formulae/") ? "Formulae" : p.startsWith("06 Exam Prep/Practice Papers/") ? "Papers" : p.startsWith("08 Study Tools/Trainers/") ? "Trainers" : "Pages"')
    P.rep("search/view.js", 'const ORDER = ["Pages", "Chapters", "Reagents", "Molecules", "Mechanisms", "Definitions", "Data Book", "Spectra"];',
          'const ORDER = ["Pages", "Chapters", "Trainers", "Definitions", "Formulae", "Papers"];')
    P.rep("search/view.js", "// Site search: chapters, reagents, molecules, mechanisms, definitions, Data Book, tools.", "// Site search: chapters, definitions, formulae, trainers, papers.")
    # ---------- reference: no molecule card overlay in this vault
    P.rep("reference/view.js", '  try { await dv.view("_Scripts/molcard"); } catch (e) {}   // card overlay styles\n', '')
    # ---------- progress tool lists
    P.rep("alltime/view.js", r"const AT_TOOLS = \[.*?\]\];", "const AT_TOOLS = " + tools_js([["cards", "🃏", "Flashcard reviews"], ["recall", "🧠", "Recall checks"], ["challenge", "🏔️", "Challenges"]]) + ";", regex=True)
    P.rep("progress/view.js", r"const PR_TOOLS = \[.*?\]\];", "const PR_TOOLS = " + tools_js([["cards", "🃏", "Flashcards reviewed"], ["recall", "🧠", "Recall checks"], ["challenge", "🏔️", "Challenges"]]) + ";", regex=True)
    P.rep("progress/view.js", '!sum("errors", wk0).n && !sum("drills", wk0).n ? "Do 15 minutes of mechanism drills or arrow-error spotting." : ""', '!sum("t-drill", wk0).n ? "Do 15 minutes of the Question Drill." : ""')
    kinds = {t[0]: [t[1], t[1].lower()] for t in TRAINERS}
    P.rep("continue/view.js", r"const KIND = \{.*?\};", "const KIND = " + json.dumps(kinds, ensure_ascii=False) + ";", regex=True)
    # alltime Questions tab: drop the chemistry banks, add every trainer from the registry
    P.rep("alltime/view.js", r"    // Mechanism why\n.*?    // Exam papers \(A-level\)", "    // Exam papers (A-level)", regex=True)
    P.rep("alltime/view.js", '["papers.json", "📝", "Exam papers (A-level)", "Exam Prep", "100-mark papers, Redo 1–5"], ["unipapers.json", "🎓", "University papers", "University Papers", "university-style papers + model answers"]',
          '["papers.json", "📝", "Practice papers", "Practice Papers", "100 papers + chapter papers, with mark schemes"]')
    P.rep("alltime/view.js", r"    // Mechanism drills\n.*?(    const tq = )", r"""    // every trainer (activity + per-question results)
    for (const tr of (V["trainers.json"] || [])) {
      if (["qbank", "chq", "mini", "paper", "mock"].includes(tr.k)) continue;
      const a = tool(tr.k), x = past.filter(e => e.k === tr.k), R = (V["tr-results.json"] || {})[tr.k] || {};
      B.push({ i: tr.i, t: tr.t, p: tr.p, d: tr.n ? `${tr.n.toLocaleString()} in the pool · ${tr.g}` : tr.d, tried: tr.n ? Object.keys(R).length : a.n, tot: tr.n || null, unit: "answered", acc: a.acc, n: a.n, last: last(x.map(e => e.t)) });
    }
    { const a = tool("challenge"), x = past.filter(e => e.k === "challenge"), CR = V["challenge-results.json"] || {}, sol = Object.values(CR).filter(r => r.last_s >= 1 || r.ok > 0).length;
      B.push({ i: "🏔️", t: "Challenges", p: "Challenges", d: `${sol.toLocaleString()} solved · 25 topics, levels 1–5`, tried: Object.keys(CR).length, tot: 12500, unit: "tried", acc: a.acc, n: a.n, last: last(x.map(e => e.t)) }); }
\1""", regex=True)
    P.rep("alltime/view.js", '"papers.json", "unipapers.json", "drills.json", "predict.json", "synth.json", "stereo.json", "errors.json", "spectro.json", "tests.json", "glossary.json"]',
          '"papers.json", "glossary.json", "trainers.json", "tr-results.json", "challenge-results.json"]')
    P.rep("alltime/view.js", "for synthesis and spectroscopy problems Got it = 100%, Partly = 50%; ", "for sorting and ordering trainers a partly right answer counts 50%; ")
    # ---------- game layer: titles, quests, badges, season
    P.rep("game/view.js", 'const GM_TITLES = [[0, "Apprentice"], [5, "Lab Technician"], [10, "Synthetic Chemist"], [15, "Mechanism Master"], [20, "Professor"], [30, "Nobel Laureate"]];',
          'const GM_TITLES = [[0, "Apprentice"], [5, "Problem Solver"], [10, "Mathematician"], [15, "Analyst"], [20, "Professor"], [30, "Fields Medallist"]];')
    P.rep("game/view.js", r"const GM_PRESTIGE = new Set\(\[.*?\]\);", 'const GM_PRESTIGE = new Set(["time", "focus", "days", "qbank", "recallg", "underg", "calcg", "examg", "recall", "papers", "daily", "perfect", "quests", "srs", "derive", "mocks", "glossary", "cards"]);', regex=True)
    groups = {g: [t[0] for t in TRAINERS if t[4] == g] for g in ("Recall", "Understanding", "Calculation", "Exam Practice")}
    P.rep("game/view.js", r"const GM_QUESTS = \[.*?\]\];", """const GM_GROUPS = """ + json.dumps(groups) + """;
const GM_QUESTS = [
  ["qb30", "❓", "Answer 30 Question Bank questions", w => w.cnt("qbank"), 30], ["dy5", "🌟", "Finish 5 Daily 10s", w => w.daily, 5], ["nd30", "🔢", "Get 30 Question Drill answers right", w => w.ok("t-drill"), 30],
  ["fo180", "⏱️", "Focus for 3 hours", w => w.focus, 180], ["pa1", "📝", "Sit a timed paper", w => w.cnt("paper"), 1], ["tf40", "⚖️", "Get 40 True or False right", w => w.ok("t-tf"), 40],
  ["wy10", "🧠", "Write 10 Explain Why answers", w => w.cnt("t-why"), 10], ["kp15", "📐", "Solve 15 A-level Pure Drill questions", w => w.ok("t-pure"), 15], ["gl20", "🔤", "Get 20 glossary terms right", w => w.ok("glossary"), 20],
  ["or10", "🔢", "Put 10 sequences in order", w => w.ok("t-order"), 10], ["d5", "📆", "Study on 5 different days", w => w.days, 5], ["sp20", "✅", "Rate 20 spec points", w => w.spec, 20],
  ["dv8", "✍️", "Build 8 proofs", w => w.cnt("t-derive"), 8], ["rc15", "🧠", "Answer 15 recall checks", w => w.cnt("recall"), 15],
  ["sr30", "🔁", "Review 30 spaced-review cards", w => w.cnt("srs"), 30], ["mn2", "⏱️", "Mark 2 mini papers", w => w.cnt("mini"), 2], ["mk1", "⏱️", "Sit a mock exam", w => w.cnt("mock"), 1],
  ["rg50", "🃏", "Answer 50 recall-trainer questions", w => GM_GROUPS.Recall.reduce((s, k) => s + w.cnt(k), 0), 50], ["cg25", "🧮", "Get 25 calculations right", w => GM_GROUPS.Calculation.reduce((s, k) => s + w.ok(k), 0), 25],
  ["chl10", "🏔️", "Solve 10 Challenges", w => w.ok("challenge"), 10], ["wk3", "👣", "Finish 3 walkthroughs", w => w.cnt("walk"), 3]];""", regex=True)
    P.rep("game/view.js", r'    \["errors", "🔍", "Arrow errors judged right".*?\["cards", "🃏", "Flashcards learned"', """    ["recallg", "🃏", "Recall trainer answers", GM_GROUPS.Recall.reduce((s, k) => s + cnt(k), 0), [25, 100, 300, 700, 1500], "", "Skills"], ["underg", "💡", "Understanding answers right", GM_GROUPS.Understanding.reduce((s, k) => s + okc(k), 0), [10, 50, 150, 400, 800], "", "Skills"],
    ["calcg", "🧮", "Calculations right", GM_GROUPS.Calculation.reduce((s, k) => s + okc(k), 0), [10, 50, 150, 400, 800], "", "Skills"], ["examg", "📝", "Exam-practice answers", GM_GROUPS["Exam Practice"].reduce((s, k) => s + cnt(k), 0), [25, 100, 300, 600, 1000], "", "Skills"],
    ["glossary", "🔤", "Glossary terms known", vals(V["glossary-results"]).filter(r => r.last_s === 1).length, [25, 100, 200, 300, 400], "", "Skills"],
    ["derive", "✍️", "Proofs built", okc("t-derive"), [3, 10, 25, 50, 100], "", "Skills"], ["speed", "⚡", "Speed-round answers right", okc("t-speed"), [10, 50, 150, 300, 600], "", "Skills"],
    ["chal", "🏔️", "Challenges solved", okc("challenge"), [10, 50, 200, 600, 1500], "", "Skills"], ["chal5", "🌋", "Level 5 challenges solved", act.filter(a => a.k === "challenge" && a.lvl === 5 && a.s === 1).length, [1, 10, 30, 75, 150], "", "Skills"],
    ["cards", "🃏", "Flashcards learned\"""", regex=True)
    P.rep("game/view.js", '["srs", "🔁", "Spaced reviews done", cnt("srs"), [25, 100, 300, 700, 1500], "", "Skills"], ["drawmech", "✍️", "Mechanism steps drawn", cnt("drawmech"), [10, 50, 150, 400, 800], "", "Skills"],',
          '["srs", "🔁", "Spaced reviews done", cnt("srs"), [25, 100, 300, 700, 1500], "", "Skills"],')
    P.rep("game/view.js", '["mastery", "👑", "Chapters at gold or better", CH.filter(c => c.met >= 3).length, [1, 5, 10, 20, 31], "", "Chapters"]', '["mastery", "👑", "Chapters at gold or better", CH.filter(c => c.met >= 3).length, [1, 10, 25, 40, 62], "", "Chapters"]')
    P.rep("game/view.js", '["teach", "🗣️", "Teach-backs written", Object.keys(V.teachback).length, [1, 5, 10, 20, 31], "", "Exams"]', '["teach", "🗣️", "Teach-backs written", Object.keys(V.teachback).length, [1, 10, 25, 40, 62], "", "Exams"]')
    P.rep("game/view.js", 'name: "Advent of Organic"', 'name: "Advent of Maths"')
    P.rep("game/view.js", 'icon: "🎄", name: "Advent', 'icon: "24", name: "Advent')
    P.rep("icons/view.js", "[⏰-⏺⚖⚗✅✍✨⚡⭐]", "[⏰-⏺⚖⚗✅✍✨⚡⭐❓❗\\u{1F0CF}]")
    P.rep("game/view.js", '["synoptic", "🧬", "Synoptic", "Score a synoptic paper", paperEntries.some(x => /Synoptic/.test(x.p))]', '["synoptic", "🧩", "Full paper", "Score a full practice paper", paperEntries.some(x => /Practice Papers\\//.test(x.p))]')
    # ---------- daily 10: question bank, glossary, true/false and concept checks
    P.rep("daily/view.js", '["qbank", "glossary", "stereo", "tests", "predict", "synth", "named"].map(n => rj(`_Data/${n}.json`, []))', '["qbank", "glossary", "tr/t-tf", "tr/t-concept", "tr/t-exact", "synth", "named"].map(n => rj(`_Data/${n}.json`, []))')
    P.rep("daily/view.js", "  const plan = [[", """  const TF = (sx && sx.items) || [], CC = (ct && ct.items) || [];
  mk.tf = x => ({ src: "True or false", ch: x.c, prompt: `<b>True or false?</b><br>${rich(x.s)}`, opts: [{ t: "True" }, { t: "False" }], ans: x.t ? 0 : 1, explain: rich(x.ex || ""), mq: "True or false: " + x.s, ma: (x.t ? "True. " : "False. ") + (x.ex || "") });
  mk.cc = x => { const o = shuf(x.opts.map((t, i) => ({ t, ok: i === x.ans }))); return { src: "Concept check", ch: x.c, prompt: rich(x.q), opts: o.map(y => ({ t: rich(y.t) })), ans: o.findIndex(y => y.ok), explain: rich(x.ex || ""), mq: x.q, ma: x.opts[x.ans] }; };
  const plan0 = [[""")
    P.rep("daily/view.js", r"  const plan0 = \[\[.*?\]\]\];", """  const plan = [["qb", qb.filter(q => q.type === "mcq" && q.options), 4, q => q.chapter], ["gl", gl, 2, g => g.chapter], ["tf", TF, 2, x => x.c], ["cc", CC, 2, x => x.c]];""", regex=True)
    # ---------- spaced review: equations, definitions and misses
    P.rep("srs/view.js", 'const DECKS = { m: ["Mechanisms", "⚙️"], r: ["Reagents", "🧪"], x: ["Missed questions", "🔁"] };', 'const DECKS = { m: ["Formulae", "🧮"], r: ["Definitions", "📖"], x: ["Missed questions", "🔁"] };')
    P.rep("srs/view.js", '[rj("_Data/mechanisms.json", []), rj("_Data/mechanim.json", []), rj("_Data/reagents.json", []),', '[rj("_Data/equations.json", []), Promise.resolve([]), rj("_Data/glossary.json", []),')
    P.rep("srs/view.js", 'for (const r of reag) out.push({ id: "r:" + r.id, deck: "r", ch: (r.chapters || [])[0] || null, r });', 'for (const r of reag) out.push({ id: "r:" + r.id, deck: "r", ch: r.chapter || null, r });')
    P.rep("srs/view.js", r"      if \(it\.deck === \"m\"\) \{\n        const m = it\.m;\n        return `<div class=\"srs-kind\">⚙️ Mechanism.*?Sketch it on paper, then check\.</div>`;\n      \}\n      if \(it\.deck === \"r\"\) \{\n        const r = it\.r;\n.*?</div>`;\n      \}",
          """      if (it.deck === "m") {
        const m = it.m;
        return `<div class="srs-kind">🧮 Formula · Chapter ${m.chapter}</div><div class="srs-q">${srsEsc(m.name)}</div><div class="srs-ask">Write the formula and say what each symbol means and when it applies. Then check.</div>`;
      }
      if (it.deck === "r") {
        const r = it.r;
        return `<div class="srs-kind">📖 Definition · Chapter ${r.chapter}</div><div class="srs-q">${srsEsc(r.term)}</div><div class="srs-ask">Define it in one or two sentences, then check.</div>`;
      }""", regex=True)
    P.rep("srs/view.js", r"      if \(it\.deck === \"m\"\) \{\n        const m = it\.m, a = it\.a;.*?return h;\n      \}\n      if \(it\.deck === \"r\"\) \{\n        const r = it\.r;\n.*?\n      \}",
          """      if (it.deck === "m") {
        const m = it.m, K = s => { try { return window.katex ? katex.renderToString(s, { throwOnError: false, displayMode: true }) : srsEsc(s); } catch (e) { return srsEsc(s); } };
        return `<div class="srs-ov">${K(m.latex)}</div>${m.where ? `<div class="srs-sub">${srsEsc(m.where)}</div>` : ""}${m.use ? `<div class="srs-sub">${srsEsc(m.use)}</div>` : ""}<div class="ot-row"><a class="ot-link srs-open" data-l="${srsEsc(m.page + "#" + m.name)}">Open in ${srsEsc(m.page)} ›</a></div>`;
      }
      if (it.deck === "r") {
        const r = it.r;
        return `<div class="srs-sub">${srsEsc(r.def)}</div><div class="ot-row"><a class="ot-link srs-open" data-l="${srsEsc(r.link)}">Open in definitions ›</a></div>`;
      }""", regex=True)
    P.rep("srs/view.js", "// Spaced review beyond flashcards: mechanisms, reagents and every question you got wrong, on one SM-2 style schedule.", "// Spaced review beyond flashcards: formulae, definitions and every question you got wrong, on one SM-2 style schedule.")
    P.rep("srs/view.js", '<a class="ot-link" data-l="Draw the Mechanism">Draw a mechanism ›</a>', '<a class="ot-link" data-l="Build the Proof">Build a proof ›</a>')
    # ---------- countdown and revision stats: Draw the Mechanism -> Build the Derivation
    derive_rd = 'rj("_Data/tr-results.json", {}).then(r => r["t-derive"] || {})'
    P.rep("countdown/view.js", 'rj("_Data/drawmech.json", {})', derive_rd)
    P.rep("countdown/view.js", '{ ok: dmToday >= 3, l: "Draw the Mechanism", t: `Draw 3 mechanism steps (${Math.min(3, dmToday)}/3)`, i: "✍️" }', '{ ok: dmToday >= 3, l: "Build the Proof", t: `Build 3 proofs (${Math.min(3, dmToday)}/3)`, i: "✍️" }')
    P.rep("revstats/view.js", 'rj("_Data/drawmech.json", {})', derive_rd + '.then(o => { const r = {}; for (const [k, v] of Object.entries(o)) r[k] = { best: v.last_s }; return r; })')
    P.rep("revstats/view.js", 'a.k === "drawmech"', 'a.k === "t-derive"')
    P.rep("revstats/view.js", '["srs", "drawmech", "mock"]', '["srs", "t-derive", "mock"]')
    nd = counts.get("derivs", 1)
    P.rep("revstats/view.js", '${tile("Draw the Mechanism", "✍️", "Draw the mechanism", `${dmv.length}<small> steps</small>`, `${dmv.filter(r => r.best >= 1).length} perfect${dacc != null ? ` · ${dacc}% average` : ""} · of 1,197 steps`, `<div class="rs-pb"><i style="width:${(100 * dmv.length / 1197).toFixed(1)}%"></i></div>`)}',
          '${tile("Build the Proof", "✍️", "Build the proof", `${dmv.length}<small> proofs</small>`, `${dmv.filter(r => r.best >= 1).length} perfect${dacc != null ? ` · ${dacc}% average` : ""} · of ' + str(nd) + '`, `<div class="rs-pb"><i style="width:${(100 * dmv.length / ' + str(nd) + ').toFixed(1)}%"></i></div>`)}')
    P.rep("revstats/view.js", "// Progress panel for the newer tools: exam countdown, spaced review, draw the mechanism, mock exams.", "// Progress panel for the newer tools: exam countdown, spaced review, build the proof, mock exams.")
    # ---------- landing, exam prep, spec, chapter questions, mini papers
    P.rep("landing/view.js", "OCR A-level · Organic Chemistry", "Maths · A-level to university Year 3")
    P.rep("exam-prep/view.js", r"const EP_MODULES = \[.*?\];", """const EP_MODULES = [
  { code: "AL", name: "A-level Mathematics papers", short: "A-level", icon: "AL", color: "#60a5fa", pre: ["AP"] },
  { code: "FM", name: "Further Mathematics papers", short: "Further", icon: "FM", color: "#a78bfa", pre: ["FM"] },
  { code: "U1", name: "University Year 1 papers", short: "Year 1", icon: "Y1", color: "#34d399", pre: ["Y1"] },
  { code: "U2", name: "University Year 2 papers", short: "Year 2", icon: "Y2", color: "#2dd4bf", pre: ["Y2"] },
  { code: "U3", name: "University Year 3 papers", short: "Year 3", icon: "Y3", color: "#f472b6", pre: ["Y3"] },
  { code: "CA", name: "Chapter papers · A-level (ch 1–27)", short: "Ch 1–27", icon: "A", color: "#f5c542", ch: [1, 27] },
  { code: "CF", name: "Chapter papers · Further (ch 28–36)", short: "Ch 28–36", icon: "F", color: "#fb923c", ch: [28, 36] },
  { code: "CU", name: "Chapter papers · University (ch 37–62)", short: "Ch 37–62", icon: "U", color: "#fb7185", ch: [37, 62] },
  { code: "SYN", name: "Other papers", short: "Other", icon: "…", color: "#94a3b8" },
];""", regex=True)
    P.rep("exam-prep/view.js", 'EP_MODULES.find(m => m.code === "SYN");\n    if (!g) continue;', 'EP_MODULES.find(m => m.pre && m.pre.some(x => p.code.startsWith(x))) || EP_MODULES.find(m => m.code === "SYN");\n    if (!g) continue;')
    P.rep("exam-prep/view.js", "// Exam prep trackers for the Organic Chemistry vault", "// Exam prep trackers for the Maths vault")
    P.rep("spec/view.js", '[["ocr", "OCR spec", T.ocr.flatMap(itemsOf).length], ["book", "Book spec", T.book.flatMap(itemsOf).length]]', '[["ocr", "Course spec", T.ocr.flatMap(itemsOf).length], ["book", "Notes spec", T.book.flatMap(itemsOf).length]]')
    P.rep("spec/view.js", "Paraphrased from the OCR H432 specification. Check the exact wording against the official document.", "Learning outcomes written for this site, following the OCR A-level Mathematics and Further Mathematics specifications and typical UK university courses.")
    P.rep("qflip/view.js", '["in", "In-text"], ["end", "End of chapter"]', '["in", "Written"], ["end", "Worked questions"]')
    P.rep("qflip/view.js", 'q.k === "in" ? "in-text" : "end of chapter"', 'q.k === "in" ? "written" : "worked question"')
    P.rep("qflip/view.js", 'R.kind === "book" ? "Book answer" : "Worked solution (the book gives no answer)"', 'R.kind === "book" ? "Answer" : "Worked answer / mark scheme"')
    P.rep("mini/view.js", "30 marks from across all 31 chapters", "30 marks from one level: A-level, Further or university")
    # ---------- mini papers: 50 fixed, written papers (Paper 1-50) instead of random draws
    P.rep("mini/view.js", '  const build = seed => { // ~6 one-mark MCQs first', '  const MPX = await rj("_Data/minipapers.json", []);\n  if (MPX.length) { var buildFixed = seed => (MPX[(seed - 1) % MPX.length] || MPX[0]).qs; }\n  const buildRand = seed => { // ~6 one-mark MCQs first')
    P.rep("mini/view.js", '    return out;\n  };\n', '    return out;\n  };\n  const build = seed => (typeof buildFixed === "function" ? buildFixed(seed) : buildRand(seed));\n')
    P.rep("mini/view.js", 'nb.onclick = () => { let s = 1; while (R[s]) s++; st = { seed: s, start: Date.now(), ans: {}, marks: {}, done: false }; save(); draw(); };',
          'nb.textContent = "▶ Start the next unsat paper";\n      nb.onclick = () => { let s = 1; while (R[s] && s < (MPX.length || 1e9)) s++; st = { seed: s, start: Date.now(), ans: {}, marks: {}, done: false }; save(); draw(); };\n'
          '      if (MPX.length) { const gr = lob.createDiv({ cls: "ot-panel mp-grid" }); gr.innerHTML = `<div class="ot-k">All ${MPX.length} mini-papers · ${Object.keys(R).filter(k => Number(k) <= MPX.length).length} sat</div><div class="mp-gb">${MPX.map((x, i) => { const r = R[i + 1]; return `<button data-s="${i + 1}" class="${r ? "is-sat" : ""}" title="${r ? r.got + "/" + r.of : "not sat yet"}"><b>${i + 1}</b>${r ? `<small>${Math.round(100 * r.got / r.of)}%</small>` : ""}</button>`; }).join("")}</div>`;\n'
          '        gr.querySelectorAll("button[data-s]").forEach(b => b.onclick = () => { st = { seed: Number(b.dataset.s), start: Date.now(), ans: {}, marks: {}, done: false }; save(); draw(); }); }')
    P.rep("mini/view.js", "Mixed mini-paper</b><span>", "250 mini-papers</b><span>")
    with open(os.path.join(dst, "mini/view.css"), "a", encoding="utf-8") as f:
        f.write("\n.mp-grid { margin-top: 14px; } .mp-gb { display: grid; grid-template-columns: repeat(auto-fill, minmax(64px, 1fr)); gap: 8px; margin-top: 10px; }\n"
                ".mp-gb button { display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 8px 4px; border-radius: 10px; border: 1px solid var(--background-modifier-border); background: var(--background-secondary); cursor: pointer; }\n"
                ".mp-gb button b { font-size: 1.05em; } .mp-gb button small { font-size: .72em; color: var(--text-muted); } .mp-gb button.is-sat { border-color: var(--interactive-accent); background: color-mix(in srgb, var(--interactive-accent) 14%, transparent); }\n")

    # ---------- maths-aware marking: LaTeX mark points are matched by value, a final answer is checked properly (chk),
    #            and a correct final answer implies the method marks. ocMath (mathcheck) is loaded with the marker.
    P.rep("automark/view.js", "(() => {", 'if (typeof dv !== "undefined" && typeof window !== "undefined" && !window.ocMath) { try { await dv.view("_Scripts/mathcheck"); } catch (e) {} }\n(() => {')
    P.rep("automark/view.js", "  const mark = (answer, points, opt) => {", "  const mark0 = (answer, points, opt) => {")
    P.rep("automark/view.js", "  const sameName = (ans, ref) => {", r"""  const mark = (answer, points, opt) => {
    opt = opt || {};
    const base = mark0(answer, points, opt), OM = typeof window !== "undefined" ? window.ocMath : null;
    if (!OM || !points.length) return base;
    const txt = String(answer || ""), fix = t => String(t).replace(/\\\|/g, "|").replace(/\\[lr]?[vV]ert\b/g, "|");
    let res = points.map((p, i) => {
      let keys = []; try { keys = OM.keysOfPoint(fix(p.t)); } catch (e) {}
      if (!keys.length) return base[i];
      let hit = false; try { hit = !!txt.trim() && OM.inText(txt, keys); } catch (e) {}
      const words = fix(p.t).replace(/\$[^$]*\$/g, " ").replace(/\b(answer|so|hence|correct|method|and|the)\b|✓/gi, " ");
      return Object.assign({}, base[i], { ok: hit || (base[i].ok && /[a-z]{5,}.*[a-z]{5,}/i.test(words)), math: hit });
    });
    let final = false;
    if (opt.chk && txt.trim()) {
      const lines = txt.split(/\n/).map(s => s.trim()).filter(Boolean), cands = [];
      if (lines.length) {
        const L = lines[lines.length - 1].replace(/^(?:answer|ans|final answer|so|hence|therefore|thus|∴)\s*[:=]?\s*/i, "");
        cands.push(L);
        const eq = L.split(/(?<![<>!])=(?![^(]*\))/);
        if (eq.length > 1) cands.push(eq.slice(1).join("=").trim(), eq[eq.length - 1].trim());
      }
      cands.push(txt.trim());
      for (const c of cands) { try { if (c && OM.check(c, opt.chk).ok) { final = true; break; } } catch (e) {} }
    } else final = !!(res.length && res[res.length - 1].math);
    if (final) res = res.map((r, i) => Object.assign({}, r, { ok: true, implied: !r.ok }));
    if (!final && opt.chk && txt.trim() && OM.diagnose) { try { const L = txt.split(/\n/).map(s => s.trim()).filter(Boolean).pop().replace(/^(?:answer|ans|final answer|so|hence|therefore|thus|∴)\s*[:=]?\s*/i, ""); res.hint = OM.diagnose(L, opt.chk, opt.q) || ""; } catch (e) {} }
    return res;
  };
  const sameName = (ans, ref) => {""")
    P.rep("automark/view.js", "res = mark(txt, pts, { q: o.q });", "res = mark(txt, pts, { q: o.q, chk: o.chk });")
    P.rep("automark/view.js", '${!getTxt().trim() && mode === "auto" ? " <i>(no answer typed)</i>" : ""}</div>', '${!getTxt().trim() && mode === "auto" ? " <i>(no answer typed)</i>" : ""}${mode === "auto" && res && res.hint ? `<div class="am-hint">💡 ${res.hint}</div>` : ""}</div>')
    P.rep("mini/view.js", "return { ticks: r.map(x => x.ok), got:", "return { hint: r.hint || \"\", ticks: r.map(x => x.ok), got:")
    P.rep("mini/view.js", "st.am[q.id] = a.ticks;", "st.am[q.id] = a.ticks; (st.hint = st.hint || {})[q.id] = a.hint;")
    P.rep("mini/view.js", "ta.oninput = () => { st.ans[q.id] = ta.value; save(); };", "ta.oninput = () => { st.ans[q.id] = ta.value; save(); }; if (st.done && st.hint && st.hint[q.id]) card.createDiv({ cls: \"am-hint\", text: \"💡 \" + st.hint[q.id] });")
    P.rep("mock/view.js", "const ticks = r.map(x => !!x.ok);", "const ticks = r.map(x => !!x.ok); const hint = r.hint || \"\";")
    P.rep("mock/view.js", "run.m[q.id] = { auto: got, ticks, adj: 0, mode: \"auto\",", "run.m[q.id] = { hint, auto: got, ticks, adj: 0, mode: \"auto\",")
    P.rep("mock/view.js", '<div class="mke-pts">${P.map((p, j) =>', '${run.m[q.id] && run.m[q.id].hint ? `<div class="am-hint">💡 ${mkEsc(run.m[q.id].hint)}</div>` : ""}<div class="mke-pts">${P.map((p, j) =>')
    P.rep("mini/view.js", "window.ocMark.mark(st.ans[q.id] || \"\", P, { q: q.q })", "window.ocMark.mark(st.ans[q.id] || \"\", P, { q: q.q, chk: q.chk })")
    P.rep("mock/view.js", "window.ocMark.mark(a, P, { q: q.q })", "window.ocMark.mark(a, P, { q: q.q, chk: q.chk })")
    P.rep("qbank/view.js", 'key: "oc-qb-a-" + q.id,', 'key: "oc-qb-a-" + q.id, chk: q.chk,')
    P.rep("qbank/view.js", 'placeholder: q.type === "calc" ? "Show your working and give the final answer with units."', 'placeholder: q.type === "calc" ? "Show your working, one step per line, and put the final answer on the last line (e.g. x = 3/2)."')
    P.rep("qflip/view.js", 'key: "oc-qf-a-" + q.id,', 'key: "oc-qf-a-" + q.id, chk: q.chk,')
    P.rep("xmark/view.js", "return (cache[path] = { code, rows: parse(txt) });",
          'const rows = parse(txt); try { if (!window.__pchk) window.__pchk = JSON.parse(await ad.read("_Data/pchk.json")); const CK = window.__pchk[code] || {}; for (const r of rows) if (CK[r.key]) r.chk = CK[r.key]; } catch (e) {}\n      return (cache[path] = { code, rows });')
    P.rep("xmark/view.js", "auto: T2.auto, parts:", "auto: T2.auto, secs: (() => { try { const s = JSON.parse(localStorage.getItem(\"oc-tm-\" + code) || \"{}\"); return Math.round(((s.acc || 0) + (s.run ? Date.now() - s.t0 : 0)) / 1000) || null; } catch (e) { return null; } })(), exam: localStorage.getItem(\"oc-exdone-\" + code) ? 1 : 0, parts:")
    P.rep("xmark/view.js", "window.ocMark.mark(t, row.points.map(p => ({ t: p.t, m: p.m })))", "window.ocMark.mark(t, row.points.map(p => ({ t: p.t, m: p.m })), { chk: row.chk })")
    return P
