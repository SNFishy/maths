"""Question Bank, practice papers (100 full papers + one per chapter) with OCR-style mark schemes, and 250 mini papers.
Every calculation is a generated question with a typed-answer check (chk), so papers mark the final answer properly
and award the method marks from the working. Fixed seeds: every build gives the same papers."""
import random, re, math
from pagekit import fm, site, dv, back, pagefoot, join, j
import chapters as CH
import mgen
from mgen.core import make_from

LET = "ABCD"


def _marks(q, default=2):
    m = re.search(r"\[(\d+)\]\s*$", q.strip())
    return int(m.group(1)) if m else default


def cell(t):
    """Text safe inside a markdown table cell: LaTeX bars become \\vert."""
    t = re.sub(r"\\\|", r"\\Vert ", str(t))
    return t.replace("|", "\\vert ")


def item_ms(it):
    """Mark points for a generated item, with the final answer point written so the marker can check it."""
    pts = list(it["ms"])
    if it["chk"].get("t") == "text":
        pts[-1] = f"Answer: {it['a']} ✓"
    return pts


def mark_types(it):
    n = len(item_ms(it))
    return " ".join(["M1"] * (n - 1) + ["A1"]) if n > 1 else "B1"


def gen_item(ch, seed, avoid=(), maxm=6, written=True):
    """A generated (non-multiple-choice) question from chapter ch, avoiding the generator names in `avoid`."""
    G = [f for f, t, w in mgen.GENS[ch]]
    r = random.Random(seed)
    order = G[:]
    r.shuffle(order)
    for f in order + order:
        if f.__name__ in avoid:
            continue
        it = make_from(f, f"{seed}|{f.__name__}")
        if it.get("kind") == "mcq" or it["marks"] > maxm:
            continue
        return it
    it = make_from(order[0], f"{seed}|x")
    return it if it.get("kind") != "mcq" else None


def gen_mcq(ch, seed):
    G = [f for f, t, w in mgen.GENS[ch]]
    r = random.Random(seed)
    order = G[:]
    r.shuffle(order)
    for f in order:
        for k in range(3):
            it = make_from(f, f"{seed}|{k}")
            if it.get("kind") == "mcq":
                return it
    return None


# ------------------------------------------------------------------ Question Bank
def qbank(CHS, per=40):
    out = []
    for n, C in sorted(CHS.items()):
        r = random.Random(f"qb{n}")
        k = 0

        def add(**kw):
            nonlocal k
            k += 1
            kw.setdefault("tags", [kw.get("topic", "")])
            out.append(dict(id=f"q{n:02d}-{k:02d}", chapter=n, title=C["title"], mech=None, **kw))
        short = C["meta"].get("short", C["title"])
        for m in C["mcq"][:6]:
            order = list(range(4))
            r.shuffle(order)
            add(topic=short, type="mcq", level=1, marks=1, q=m["q"] + " [1]", options=[m["opts"][i] for i in order], answer=LET[order.index(m["ans"])], ms=[m["ex"] or m["opts"][m["ans"]]], guidance="")
        for s in C["short"][:6]:
            mk = _marks(s["q"])
            add(topic=short, type="explain" if re.match(r"(Explain|Prove|Show|Justify|Describe)", s["q"]) else "short", level=2 if mk <= 3 else 3, marks=mk, q=s["q"], options=None, answer=None, ms=s["ms"], guidance=s["g"] or "")
        for e in C.get("explain", []):
            add(topic="Explain and interpret", type="explain", level=3, marks=e["marks"], q=e["q"], options=None, answer=None, ms=e["ms"], guidance="One mark for each point, in any order and any wording that means the same.")
        used = {}
        i = 0
        while k < per and i < 400:
            i += 1
            it = gen_item(n, f"qb{n}-{i}", maxm=8)
            if not it or used.get(it["gen"], 0) >= max(2, per // max(1, len(mgen.GENS[n])) + 1):
                continue
            used[it["gen"]] = used.get(it["gen"], 0) + 1
            add(topic=it["topic"], type="calc", level=it["lvl"], marks=it["marks"], q=f"{it['q']} [{it['marks']}]", options=None, answer=None, ms=item_ms(it), chk=it["chk"],
                guidance=f"Final answer ${it['ans']}$. Correct final answer with no wrong working implies the method marks.", ans=it["ans"])
    return out


# ------------------------------------------------------------------ papers
INTRO = ("> **Instructions**\n> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].\n"
         "> - Show your working: method marks are awarded for correct working even if the final answer is wrong.\n"
         "> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.\n"
         "> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.\n"
         "> - Put your final answer on the last line of each box.")


def _question(n, seed, target, title):
    """One structured question about chapter n: parts [(text, marks, ms_points, types, guidance, chk)] adding to about `target` marks."""
    parts, avoid, tot, tries = [], set(), 0, 0
    while tot < target and tries < 12 and len(parts) < 5:
        tries += 1
        it = gen_item(n, f"{seed}-{tries}", avoid, maxm=min(6, max(2, target - tot + 1)))
        if not it:
            continue
        avoid.add(it["gen"])
        parts.append((it["q"], it["marks"], item_ms(it), mark_types(it), f"Final answer ${it['ans']}$. Correct answer from correct working implies earlier M marks. ecf for later parts.", it["chk"], it["topic"]))
        tot += it["marks"]
    return parts


def _explain_q(C, i=0):
    """The chapter's long 'explain and interpret' question as a one-part paper question."""
    ex = C.get("explain") or []
    if not ex:
        return None
    e = ex[i % len(ex)]
    txt = re.sub(r"\s*\[\d+\]\s*$", "", e["q"])
    pts = [m if "✓" in m else m + " ✓" for m in e["ms"]]
    return ("This question asks you to **explain and interpret**. Write in full sentences.", C["n"],
            [(txt, e["marks"], pts, " ".join(["B1"] * e["marks"]), "Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question.", None, "Explain and interpret")])


def _paper_md(code, title, lead, qs, paper_path, ms_path, mins, tabs_md, crumbs, n_for_fm, tabs_ms, chapters_in, hub):
    total = sum(p[1] for _, _, parts in qs for p in parts)
    qs_list = [[k + 1, sum(p[1] for p in parts)] for k, (_, _, parts) in enumerate(qs)]
    hdr = fm(["oc-paper", "oc-site", "oc-exam", "oc-xpaper"], ["oc/paper"] + ([f"oc/ch{n_for_fm:02d}"] if n_for_fm else []),
             **({"chapter": n_for_fm} if n_for_fm else {}), page="paper", paper=code, marks=total, type="paper", markscheme=ms_path.split("/")[-1][:-3], chapters=chapters_in)
    body = [hdr, site(hub), crumbs, tabs_md or "",
            dv("openx", {"items": [[ms_path, "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"}),
            f"> [!paper] {code} · {lead}\n> **{title}**\n> Time allowed: **{mins // 60} hour{'s' if mins >= 120 else ''}{f' {mins % 60} minutes' if mins % 60 else ''}** · Total: **{total} marks**\n>\n" + INTRO +
            f"\n>\n> When you finish, mark it with [[{ms_path.split('/')[-1][:-3]}]] and log your score and mistakes in [[Exam Prep]].",
            dv("timer", {"paper": paper_path, "code": code, "mins": mins, "qs": qs_list}),
            dv("grades", {"code": code, "paper": paper_path, "marks": total, "mins": mins, **({"chapter": n_for_fm} if n_for_fm else {})}),
            dv("photo", {"code": code, "where": "paper", "marks": total, "ms": ms_path}),
            dv("xmark", {"paper": paper_path, "ms": ms_path, "code": code, "marks": total})]
    ms = [fm(["oc-paper", "oc-site", "oc-exam", "oc-xpaper"], ["oc/markscheme"], **({"chapter": n_for_fm} if n_for_fm else {}), page="markscheme", paper=code, type="markscheme"),
          site(hub), crumbs, tabs_ms or "",
          dv("openx", {"items": [[paper_path, "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"}),
          dv("photo", {"code": code, "where": "ms", "marks": total}),
          f"> [!ms] {code} Mark Scheme · {title}\n> Maximum mark **{total}**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.\n"
          "> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.\n"
          "> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted."]
    chk = {}
    for k, (stem, _, parts) in enumerate(qs):
        qn = k + 1
        body.append(f'<span class="xq">{qn}</span> {stem}\n')
        tab = [f"### Question {qn}\n| Question | Answer | Marks | AO | Guidance |\n|---|---|---|---|---|"]
        for pi, (txt, mk, pts, types, guide, c, topic) in enumerate(parts):
            L = "abcdefgh"[pi]
            lines = 2 if mk <= 2 else 4 if mk <= 4 else 6
            body.append(f'<span class="xp">({L})</span> {txt} <span class="xm">[{mk}]</span>\n\n> [!answerlines|{lines}]\n>\n')
            tab.append(f"| {qn} ({L}) | {cell(' <br> '.join(pts))} | {mk} | {types} | {cell(guide)} |")
            chk[f"{qn} ({L})"] = c
        ms.append("\n".join(tab))
    foot = pagefoot([("Practice Papers", "← Back to Practice Papers"), ("00 Home", "⌂ Home")])
    return join(*body, foot), join(*ms, foot), total, chk


# (code prefix, count, title, chapters, marks, minutes, lead)
FULL = [
    ("AP1", 10, "A-level Paper 1 · Pure Mathematics", list(range(1, 20)), 100, 120, "A-level Mathematics practice paper (OCR style)"),
    ("AP2", 10, "A-level Paper 2 · Pure Mathematics and Statistics", list(range(1, 24)), 100, 120, "A-level Mathematics practice paper (OCR style)"),
    ("AP3", 10, "A-level Paper 3 · Pure Mathematics and Mechanics", list(range(1, 20)) + list(range(24, 28)), 100, 120, "A-level Mathematics practice paper (OCR style)"),
    ("FM", 15, "Further Mathematics · Core Pure", list(range(28, 37)), 75, 90, "A-level Further Mathematics practice paper (OCR style)"),
    ("Y1", 20, "University Year 1 examination", list(range(37, 47)), 80, 120, "University mathematics, first year"),
    ("Y2", 20, "University Year 2 examination", list(range(47, 56)), 80, 120, "University mathematics, second year"),
    ("Y3", 15, "University Year 3 examination", list(range(56, 63)), 80, 120, "University mathematics, third year"),
]


def build(CHS, TOTAL):
    chs = sorted(CHS)
    papers, pages, chk_all = [], {}, {}
    # chapter papers: 5 questions, about 50 marks, 1 hour
    for n in chs:
        C = CHS[n]
        nn = f"{n:02d}"
        code = f"CH{nn}"
        folder = CH.folder(C)
        pp, mp = f"{folder}/{nn} Exam Paper.md", f"{folder}/{nn} Mark Scheme.md"
        qs = []
        for k in range(5):
            parts = _question(n, f"{code}-{k}", 10, C["title"])
            qs.append((f"This question is about **{parts[0][6].lower() if parts else C['title'].lower()}**.", n, parts))
        xq = _explain_q(C)
        if xq:
            qs.append(xq)
        t0 = CH.tabs(C, "Paper", TOTAL, "Exam Paper")
        tabs = t0.replace("**Paper**", "**Paper** [[" + nn + " Mark Scheme|Mark scheme]]")
        tabs_ms = t0.replace("**Paper**", "[[" + nn + " Exam Paper|Paper]] **Mark scheme**")
        pmd, mmd, tot, ck = _paper_md(code, f"Chapter {n}: {C['title']}", "Chapter paper", qs, pp, mp, 60, tabs, CH.crumbs(C), n, tabs_ms, [n], "Chapters")
        pages[pp], pages[mp] = pmd, mmd
        chk_all[code] = ck
        papers.append({"code": code, "paper": pp, "ms": mp, "title": f"Chapter {n}: {C['title']}", "chapter": n, "marks": tot, "chapters": [n], "set": "Chapter papers"})
    # 100 full practice papers
    for pre, count, title, pool, target, mins, lead in FULL:
        pool = [c for c in pool if c in CHS]
        if not pool:
            continue
        for p in range(1, count + 1):
            code = f"{pre}-{p:02d}"
            r = random.Random(f"full-{code}")
            pp, mp = f"06 Exam Prep/Practice Papers/{code} Paper.md", f"06 Exam Prep/Practice Papers/{code} Mark Scheme.md"
            if pre in ("AP2", "AP3"):     # OCR papers 2 and 3: about half pure, half applied
                applied = [c for c in pool if c >= 20]
                pure = [c for c in pool if c < 20]
                seq = r.sample(pure, 5) + r.sample(applied, min(len(applied), 4)) + r.sample(applied, min(len(applied), 3))
            else:
                seq = pool[:]
                r.shuffle(seq)
                seq = (seq * 3)[:max(8, len(pool))]
            xpool = [c for c in pool if CHS[c].get("explain")]
            xq = _explain_q(CHS[r.choice(xpool)], p) if xpool else None
            full_target = target
            target = target - (xq[2][0][1] if xq else 0)
            qs, tot, k = [], 0, 0
            while tot < target and k < len(seq) * 2:
                n = seq[k % len(seq)]
                k += 1
                want = min(14, max(4, target - tot))
                parts = _question(n, f"{code}-{k}", r.choice([6, 8, 10, 12]) if want > 12 else want, CHS[n]["title"])
                if not parts:
                    continue
                qs.append((f"This question is about **{CHS[n]['title'].lower()}**.", n, parts))
                tot += sum(x[1] for x in parts)
            over = tot - target                                       # trim to the exact total where a part of the right size exists
            for q in reversed(qs):
                if over <= 0:
                    break
                for i, part in enumerate(q[2]):
                    if part[1] == over and len(q[2]) > 1:
                        q[2].pop(i)
                        tot -= over
                        over = 0
                        break
            qs.sort(key=lambda x: sum(p[1] for p in x[2]))           # easier (shorter) questions first, as in real papers
            if xq:
                qs.append(xq)                                         # the long written question goes last
                tot += xq[2][0][1]
            target = full_target
            crumbs = back([["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [None, code]])
            used = sorted({x[1] for x in qs})
            pmd, mmd, tot, ck = _paper_md(code, f"{title} · Paper {p}", lead, qs, pp, mp, mins, None, crumbs, None, None, used, "Exam Prep")
            pages[pp], pages[mp] = pmd, mmd
            chk_all[code] = ck
            papers.append({"code": code, "paper": pp, "ms": mp, "title": f"{title} · Paper {p}", "chapter": None, "marks": tot, "chapters": used, "set": title})
    # 250 mini papers: 30 marks, 30 minutes, one level band each
    BANDS = [("A-level Pure", list(range(1, 20)), 70), ("A-level Statistics and Mechanics", list(range(20, 28)), 30), ("Further Maths", list(range(28, 37)), 40),
             ("Year 1", list(range(37, 47)), 40), ("Year 2", list(range(47, 56)), 40), ("Year 3", list(range(56, 63)), 30)]
    minis, s = [], 0
    for band, pool, count in BANDS:
        pool = [c for c in pool if c in CHS]
        if not pool:
            continue
        for b in range(1, count + 1):
            s += 1
            r = random.Random(f"mini{s}")
            qs, m, per, k = [], 0, {}, 0
            order = pool[:]
            r.shuffle(order)
            # two quick multiple-choice questions first when the band has them
            for n in order:
                if len(qs) >= 2:
                    break
                mq = gen_mcq(n, f"mini{s}-mc{n}")
                if mq:
                    k += 1
                    qs.append({"id": f"mp{s}-{k}", "chapter": n, "type": "mcq", "marks": 1, "q": mq["q"], "options": mq["opts"], "answer": LET[mq["ans"]], "ms": [mq.get("ex") or mq["opts"][mq["ans"]]], "guidance": ""})
                    m += 1
            oi = 0
            while m < 30 and oi < 80:
                n = order[oi % len(order)]
                oi += 1
                if per.get(n, 0) >= 2:
                    continue
                it = gen_item(n, f"mini{s}-{oi}", maxm=min(6, 30 - m))
                if not it:
                    continue
                k += 1
                qs.append({"id": f"mp{s}-{k}", "chapter": n, "type": "calc", "marks": it["marks"], "q": f"{it['q']} [{it['marks']}]", "ms": item_ms(it), "chk": it["chk"],
                           "guidance": f"Final answer ${it['ans']}$. A correct answer implies the method marks.", "options": None, "answer": None})
                per[n] = per.get(n, 0) + 1
                m += it["marks"]
            minis.append({"n": s, "title": f"Mini Paper {s} · {band}", "band": band, "marks": m, "qs": qs})
    return papers, pages, minis, chk_all


def list_block(PAPERS):
    rows = []
    sets = []
    for p in PAPERS:
        if p["set"] not in sets:
            sets.append(p["set"])
    for st in [x for x in sets if x != "Chapter papers"] + ["Chapter papers"]:
        ps = [p for p in PAPERS if p["set"] == st]
        rows += [f"## {st}", "| Paper | Marks | Chapters | Mark scheme |", "|---|---|---|---|"]
        rows += [f"| [[{p['paper'][:-3]}\\|{p['code']} · {p['title']}]] | {p['marks']} | {', '.join(map(str, p['chapters']))} | [[{p['ms'][:-3]}\\|Mark scheme]] |" for p in ps]
        rows.append("")
    return dv("exam-prep", {"papers": "all"}) + "\n" + "\n".join(rows)
