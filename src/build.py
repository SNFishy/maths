#!/usr/bin/env python3
"""Build the Maths website.  usage: build.py <out dir>
Content: content/chNN.md (one per chapter). Engine: OrgChem's _Scripts (engine-scripts/) retargeted by lib/engine.py.
Shell: shell-app/ + shell-root/. Output: a static site (index.html, app/, v/ vault with _manifest.json)."""
import sys, os, json, hashlib, shutil, re, time, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import theme, content, challenges, chapters as CH, engine, hubs, trdata, papers, refpages, drills, texfix
import mgen
from mgen.core import make_from
from registry import TRAINERS
from pagekit import j

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "maths-site")
OUT = os.path.abspath(OUT)
V = os.path.join(OUT, "v")
BUILT = time.strftime("%Y-%m-%d %H%M", time.gmtime())
PARTS = [["A-level Pure Mathematics", 1, 19], ["A-level Statistics", 20, 23], ["A-level Mechanics", 24, 27], ["A-level Further Mathematics", 28, 36], ["University Year 1", 37, 46], ["University Year 2", 47, 55], ["University Year 3", 56, 62]]

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(V)
FILES = {}


def put(rel, text):
    if isinstance(text, str) and rel.endswith(".md"):
        text = texfix.fix_md(text)
    FILES[rel] = text if isinstance(text, (bytes, bytearray)) else text.encode("utf-8")


def putj(rel, obj):
    put(rel, json.dumps(texfix.fix_obj(obj), ensure_ascii=False, separators=(",", ":")))


# ------------------------------------------------------------------ chapters
def course_map():
    out = []
    for name, a, b in PARTS:
        rows = []
        for n in range(a, b + 1):
            if n not in CHS:
                continue
            C = CHS[n]
            needs = [int(x) for x in re.findall(r"\d+", C["meta"].get("needs", "")) if int(x) in CHS]
            rows.append(f"| [[{n:02d} Source Notes\\|{n} · {C['title']}]] | {C['meta'].get('oneline', '')} | " + ", ".join(f"[[{m:02d} Source Notes\\|{m}]]" for m in needs) + " |")
        out.append(f"## {name} (chapters {a}–{b})\n| Chapter | In one line | Builds on |\n|---|---|---|\n" + "\n".join(rows))
    return "\n\n".join(out)


CHS = {}
for p in sorted(glob.glob(os.path.join(HERE, "content", "ch*.md"))):
    C = content.parse(p)
    CHS[C["n"]] = C
for C in CHS.values():
    C.setdefault("thm", []); C.setdefault("walk", []); C.setdefault("explain", [])
for p in sorted(glob.glob(os.path.join(HERE, "content", "deep", "*.md"))):
    for n, D in content.parse_deep(p).items():
        content.merge_deep(CHS[n], D)
# longer simple notes: '@@ N' blocks in content/simple/*.md go after the one-line summary, before the quick bullets
for p in sorted(glob.glob(os.path.join(HERE, "content", "simple", "*.md"))):
    parts = re.split(r"^@@ (\d+)\s*$", open(p, encoding="utf-8").read(), flags=re.M)[1:]
    for i in range(0, len(parts), 2):
        C, extra = CHS[int(parts[i])], parts[i + 1].strip("\n")
        m = re.search(r"^## ", C["simple"], flags=re.M)
        cut = m.start() if m else len(C["simple"])
        C["simple"] = C["simple"][:cut].rstrip("\n") + "\n\n" + extra + "\n\n## Quick summary\n\n" + C["simple"][cut:].replace("\n## ", "\n### ").replace("## ", "### ", 1)
for p in sorted(glob.glob(os.path.join(HERE, "content", "extras", "*.md"))):
    for n, X in content.parse_extras(p).items():
        for k, v in X.items():
            CHS[n][k] += v
N = len(CHS)
TOTAL = max(CHS)
chapters_json, glossary, equations, qfiles, book_spec, spec_modules, cards_by_ch = {}, [], [], {}, [], [], {}
nums_all = []
n_cards = n_q = n_derivs = 0
for n, C in sorted(CHS.items()):
    nn = f"{n:02d}"
    folder = CH.folder(C)
    nums = [it for it in (make_from(f, f"pq{n}-{k}") for k, (f, t, w) in enumerate((mgen.GENS[n] * 3)[:16])) if it.get("kind") != "mcq"][:14]
    nums_all += nums
    Q = CH.practice_questions(C, nums)
    qfiles[n] = Q
    put(f"{folder}/{nn} Source Notes.md", CH.source_page(C, TOTAL))
    put(f"{folder}/{nn} Simple Notes.md", CH.simple_page(C, TOTAL))
    put(f"{folder}/{nn} Derivations.md", CH.deriv_page(C, TOTAL))
    fc, cnt = CH.flashcards_page(C, TOTAL)
    put(f"{folder}/{nn} Flashcards.md", fc)
    put(f"{folder}/{nn} Practice Questions.md", CH.practice_page(C, TOTAL, Q))
    put(f"02 Definitions/{nn} Definitions.md", CH.defs_page(C, TOTAL))
    put(f"03 Equations/{nn} Equations.md", CH.eqns_page(C, TOTAL))
    cards_by_ch[n] = [(t, q, a) for t, tag, cs in CH.flashcard_sections(C) for q, a in cs]
    n_cards += cnt
    n_q += len(Q)
    n_derivs += len(C["derivs"])
    chapters_json[str(n)] = {"title": C["title"], "folder": folder, "mechanisms": len(C["derivs"]), "cards": cnt, "questions": len(Q), "book_answers": 0, "my_solutions": len(Q),
                             "definitions": len(C["defs"]), "equations": len(C["eqns"]), "paper": True, "simple": True, "built": BUILT,
                             "sections": len(re.findall(r"^## \d+\.\d+ ", C["source"], flags=re.M))}
    for t, d in C["defs"]:
        glossary.append({"id": f"{nn}-{re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')}", "chapter": n, "term": t, "def": d, "full": d, "link": f"{nn} Definitions#{t}"})
    for e in C["eqns"]:
        equations.append({"name": e["name"], "chapter": n, "latex": e["latex"], "where": e["where"], "use": e["use"], "page": f"{nn} Equations"})
    secs = []
    for sid, st in CH.sections(C):
        body = re.search(rf"^## {re.escape(sid)} .+?$(.*?)(?=^## |\Z)", C["source"], flags=re.S | re.M).group(1)
        pts = [re.sub(r"\*\*", "", re.sub(r"^\s*[-*]\s+", "", x)).strip() for x in body.split("\n") if re.match(r"^\s*[-*]\s+", x)]
        if not pts:
            pts = [x.strip() for x in re.split(r"(?<=\.)\s+", re.sub(r"\s+", " ", re.sub(r"^>.*$", "", body, flags=re.M))) if len(x.strip()) > 30][:4]
        secs.append({"id": sid, "t": st, "items": [{"t": texfix.trunc(x, 60), "d": x, "id": f"{sid}.{i+1}"} for i, x in enumerate(pts[:8])]})
    book_spec.append({"n": n, "t": C["title"], "secs": secs, "src": f"{nn} Source Notes", "simple": f"{nn} Simple Notes"})
    for gi, (g, pts) in enumerate((x["t"], x["pts"]) for x in C["spec"]):
        spec_modules.append({"id": f"{n}.{gi+1}", "title": f"Chapter {n} · {g}", "points": [{"id": f"{n}.{gi+1}.{k+1}", "text": p, "chapters": [n], "links": [{"ch": n, "t": C["title"]}]} for k, p in enumerate(pts)]})

for n, Q in qfiles.items():
    putj(f"_Data/q/{n:02d}.json", Q)
putj("_Data/chapters.json", chapters_json)
putj("_Data/glossary.json", glossary)
putj("_Data/equations.json", equations)
putj("_Data/book-spec.json", {"chapters": book_spec})
putj("_Data/spec.json", {"source": "Learning outcomes written for this site, following the OCR A-level Mathematics (H240) and Further Mathematics (H245) specifications and typical UK university courses", "verified": BUILT, "modules": spec_modules})

# ------------------------------------------------------------------ question bank, papers, mini papers
QB = papers.qbank(CHS)
putj("_Data/qbank.json", QB)
PAPERS, paper_pages, minis, PCHK = papers.build(CHS, TOTAL)
putj("_Data/pchk.json", PCHK)
for rel, txt in paper_pages.items():
    put(rel, txt)
putj("_Data/papers.json", PAPERS)
putj("_Data/minipapers.json", minis)

# ------------------------------------------------------------------ trainers
DR = drills.build(sorted(CHS))
for n, items in DR.items():
    putj(f"_Data/drill/{n:02d}.json", items)
n_drill = sum(len(v) for v in DR.values())
TR = trdata.build(CHS, cards_by_ch, DR)
for k, t in TR.items():
    putj(f"_Data/tr/{k}.json", t)
tr_counts = {k: t.get("n") or len(t["items"]) for k, t in TR.items()}
WALK = [{"id": f"w{n:02d}-{i}", "c": n, "title": CHS[n]["title"], **w} for n in sorted(CHS) for i, w in enumerate(CHS[n]["walk"])]
putj("_Data/walk.json", WALK)
# ------------------------------------------------------------------ challenges: 25 topics x 500 new questions
avoid = [it["q"] for v in DR.values() for it in v] + [q["q"] for q in QB] + [q.get("md", "") for v in qfiles.values() for q in v] + [it["q"] for it in nums_all]
CH_TOPICS, CHAL = challenges.build(avoid)
CH_IDX = []
for key, title, icon, rc, blurb in CH_TOPICS:
    page = f"{title} Challenge"
    putj(f"_Data/challenge/{key}.json", {"key": key, "title": title, "items": CHAL[key]})
    CH_IDX.append({"key": key, "title": title, "icon": icon, "c": rc, "blurb": blurb, "page": page, "n": len(CHAL[key])})
putj("_Data/challenge.json", CH_IDX)
n_chal = sum(t["n"] for t in CH_IDX)
pool = {"walk": len(WALK), "qbank": len(QB), "chq": n_q, "daily": None, "mini": len(minis), "mock": len(QB), "paper": len(PAPERS), "srs": len(equations) + len(glossary), "redo": None, "glossary": len(glossary)}
putj("_Data/trainers.json", [{"k": k, "i": i, "t": page, "p": page, "d": d, "g": g, "n": tr_counts.get(k, pool.get(k))} for k, page, i, d, g, s in TRAINERS])
putj("_Data/home.json", {"mechs": n_derivs, "mols": n_drill, "tables": 0, "tablesOk": 0, "chal": n_chal, "trainers": len(TRAINERS)})
putj("_Data/explore.json", refpages.explore_json(CHS))

# ------------------------------------------------------------------ hubs, tools, reference pages
S = {"chapters": N, "cards": n_cards, "parts": [p for p in PARTS if p[1] <= TOTAL], "defs": len(glossary), "eqns": len(equations), "derivs": n_derivs, "qbank": len(QB), "chq": n_q,
     "papers": len(PAPERS), "minis": len(minis), "spec": sum(len(m["points"]) for m in spec_modules), "tr_counts": tr_counts, "tr_about": {k: t["about"] for k, t in TR.items()},
     "paper_list": papers.list_block(PAPERS), "drill": n_drill, "challenges": CH_IDX, "n_chal": n_chal, "course_map": course_map()}
for rel, txt in hubs.pages(S).items():
    put(rel, txt)
for rel, txt in refpages.pages(CHS, S).items():
    put(rel, txt)

# ------------------------------------------------------------------ engine scripts
SCR = os.path.join(OUT, "_scripts_tmp")
engine.build(SCR, {"derivs": n_derivs})
icons = json.load(open(os.path.join(SCR, "icons", "icons.json"), encoding="utf-8"))
import tricons
icons["icons"].update(tricons.NEW)
for k, page, i, d, g, s in TRAINERS:
    icons["pages"][page] = tricons.TRAINER_ICONS.get(page) or icons["pages"].get(page) or {"Recall": "zap", "Understanding": "sparkles", "Calculation": "calculator", "Exam Practice": "file-text"}[g]
assert all(v in icons["icons"] for v in icons["pages"].values() if v), [v for v in icons["pages"].values() if v not in icons["icons"]]
for page, ic in [("Formula Book", "book"), ("Statistical Tables", "clipboard"), ("Proof Index", "trending"), ("Practice Papers", "file-text"), ("Course Map", "map")]:
    icons["pages"][page] = ic
json.dump(icons, open(os.path.join(SCR, "icons", "icons.json"), "w", encoding="utf-8"), ensure_ascii=False)
for root, dirs, fs in os.walk(SCR):
    for f in fs:
        full = os.path.join(root, f)
        put("_Scripts/" + os.path.relpath(full, SCR).replace(os.sep, "/"), open(full, "rb").read())
shutil.rmtree(SCR)

# ------------------------------------------------------------------ write vault + manifest
def fm_of(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    out = {}
    for line in text[4:end].split("\n"):
        m = re.match(r'^([A-Za-z0-9_-]+):\s*(.*)$', line)
        if m:
            try:
                out[m.group(1)] = json.loads(m.group(2))
            except Exception:
                out[m.group(1)] = m.group(2).strip('"')
    return out


files, hashes, fms = [], {}, {}
for rel in sorted(FILES):
    data = theme.remap_bytes(rel, FILES[rel])
    dst = os.path.join(V, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "wb").write(data)
    files.append(rel)
    hashes[rel] = hashlib.sha1(data).hexdigest()[:8]
    if rel.endswith(".md"):
        f = fm_of(data.decode("utf-8"))
        if f:
            fms[rel] = f
shutil.copytree(os.path.join(HERE, "shell-app"), os.path.join(OUT, "app"))
for r_, d_, fs_ in os.walk(os.path.join(OUT, "app")):
    for f_ in fs_:
        p_ = os.path.join(r_, f_)
        rel_ = os.path.relpath(p_, OUT).replace(os.sep, "/")
        b_ = open(p_, "rb").read(); nb_ = theme.remap_bytes(rel_, b_)
        if nb_ != b_:
            open(p_, "wb").write(nb_)
ver = hashlib.sha1(json.dumps(hashes, sort_keys=True).encode()).hexdigest()[:10]
appver = hashlib.sha1(b"".join(open(os.path.join(r, f), "rb").read() for r, d, fs in sorted(os.walk(os.path.join(OUT, "app"))) for f in sorted(fs))).hexdigest()[:10]
man = {"v": ver, "app": appver, "built": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "files": files, "h": [hashes[f] for f in files], "fm": fms}
open(os.path.join(V, "_manifest.json"), "w", encoding="utf-8").write(json.dumps(man, ensure_ascii=False, separators=(",", ":")))
for top in ("index.html", "sw.js", "manifest.webmanifest", "404.html"):
    p = os.path.join(HERE, "shell-root", top)
    if os.path.exists(p):
        open(os.path.join(OUT, top), "w", encoding="utf-8").write(open(p, encoding="utf-8").read().replace("__VER__", ver + "-" + appver) if not top.endswith((".html", ".webmanifest")) else theme.remap(open(p, encoding="utf-8").read().replace("__VER__", ver + "-" + appver)))
shutil.copytree(os.path.join(HERE, "shell-root", "icons"), os.path.join(OUT, "icons"))
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print(f"challenges {n_chal} in {len(CH_IDX)} topics")
print(f"chapters {N} · flashcards {n_cards} · practice questions {n_q} · drill {n_drill} · qbank {len(QB)} · papers {len(PAPERS)} · minis {len(minis)} · defs {len(glossary)} · eqns {len(equations)} · derivs {n_derivs}")
print("trainers", {k: v for k, v in tr_counts.items()})
print("files", len(files), "ver", ver, appver)
