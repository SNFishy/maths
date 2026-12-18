"""Parse one hand-written chapter file (content/chNN.md) into a dict.

Sections start with a line '=== name'. Formats:
  meta     key: value lines
  source   markdown; '## N.x Title' headings are sections (each becomes a "Read N.x" block)
  simple   markdown
  defs     'Term :: definition' (one per line)
  eqns     '### Name' blocks: '$$ latex $$', 'where ...', then a 'Use ...' line (optional 'Example ...')
  cards    'Q :: A'
  why      'Q :: model answer :: kw1; kw2a | kw2b; kw3'   (keywords: ';' separates points, '|' alternatives)
  mcq      blocks separated by blank lines: question line, '* right', '- wrong' x3, optional '? explanation'
  tf       'statement :: T|F :: explanation'
  short    blocks: 'Q text [m]' / 'ms: point | point' / 'kw: k1; k2' (optional) / 'g: guidance' (optional)
  derivs   '### Title' then numbered steps '1. ...' and optional 'goal: ...'
  order    '### Title' then '- step' lines in the right order
  oddone   'a; b; c; d :: odd :: reason'  (odd must be one of the four)
  classify '### Title :: cat1; cat2; cat3' then 'item :: cat' lines
  cause    'cause :: effect'
  mistakes 'wrong statement :: correction'
  spec     '- outcome' lines (grouped by '### group' headings)
  recall   (unused; recall checks come from cards)
"""
import re


def parse(path):
    text = open(path, encoding="utf-8").read()
    secs, cur, buf = {}, None, []
    for line in text.split("\n"):
        m = re.match(r"^=== (\w+)\s*$", line)
        if m:
            if cur:
                secs[cur] = "\n".join(buf).strip("\n")
            cur, buf = m.group(1), []
        else:
            buf.append(line)
    if cur:
        secs[cur] = "\n".join(buf).strip("\n")
    C = {"raw": secs}
    meta = {}
    for l in secs.get("meta", "").split("\n"):
        if ":" in l:
            k, v = l.split(":", 1)
            meta[k.strip()] = v.strip()
    C["meta"] = meta
    C["n"] = int(meta["n"])
    C["title"] = meta["title"]
    C["source"] = secs.get("source", "")
    C["simple"] = secs.get("simple", "")
    C["defs"] = [tuple(x.strip() for x in l.split("::", 1)) for l in lines(secs.get("defs"))]
    C["eqns"] = blocks_h3(secs.get("eqns", ""))
    C["cards"] = [tuple(x.strip() for x in l.split("::", 1)) for l in lines(secs.get("cards"))]
    C["why"] = []
    for l in lines(secs.get("why")):
        p = [x.strip() for x in l.split("::")]
        C["why"].append({"q": p[0], "a": p[1], "kw": [[a.strip() for a in k.split("|")] for k in p[2].split(";")] if len(p) > 2 else []})
    C["mcq"] = []
    for blk in re.split(r"\n\s*\n", secs.get("mcq", "").strip()):
        if not blk.strip():
            continue
        L = [x for x in blk.split("\n") if x.strip()]
        q = L[0].strip()
        opts, ans, ex = [], None, ""
        for x in L[1:]:
            x = x.strip()
            if x.startswith("* "):
                ans = len(opts); opts.append(x[2:].strip())
            elif x.startswith("- "):
                opts.append(x[2:].strip())
            elif x.startswith("? "):
                ex = x[2:].strip()
        assert ans is not None and len(opts) == 4, (path, q, opts)
        C["mcq"].append({"q": q, "opts": opts, "ans": ans, "ex": ex})
    C["tf"] = []
    for l in lines(secs.get("tf")):
        p = [x.strip() for x in l.split("::")]
        C["tf"].append({"s": p[0], "t": p[1].upper().startswith("T"), "ex": p[2] if len(p) > 2 else ""})
    C["short"] = []
    for blk in re.split(r"\n\s*\n", secs.get("short", "").strip()):
        if not blk.strip():
            continue
        d = {"q": "", "ms": [], "kw": [], "g": ""}
        for x in blk.split("\n"):
            x = x.strip()
            if x.startswith("ms:"):
                d["ms"] = [y.strip() for y in x[3:].split(" | ")]
            elif x.startswith("kw:"):
                d["kw"] = [[a.strip() for a in k.split("|")] for k in x[3:].split(";")]
            elif x.startswith("g:"):
                d["g"] = x[2:].strip()
            elif x:
                d["q"] = (d["q"] + " " + x).strip()
        m = re.search(r"\[(\d+)\]\s*$", d["q"])
        d["marks"] = int(m.group(1)) if m else len(d["ms"])
        C["short"].append(d)
    C["derivs"] = []
    for name, body in blocks_h3_raw(secs.get("derivs", "")):
        steps, goal, given = [], "", ""
        for x in body.split("\n"):
            x = x.strip()
            mm = re.match(r"^\d+\.\s+(.*)$", x)
            if mm:
                steps.append(mm.group(1))
            elif x.startswith("goal:"):
                goal = x[5:].strip()
            elif x.startswith("start:"):
                given = x[6:].strip()
        C["derivs"].append({"name": name, "steps": steps, "goal": goal, "start": given})
    C["order"] = []
    for name, body in blocks_h3_raw(secs.get("order", "")):
        C["order"].append({"name": name, "steps": [x.strip()[2:].strip() for x in body.split("\n") if x.strip().startswith("- ")]})
    C["oddone"] = []
    for l in lines(secs.get("oddone")):
        p = [x.strip() for x in l.split("::")]
        items = [x.strip() for x in p[0].split(";")]
        assert p[1] in items, (path, l)
        C["oddone"].append({"items": items, "odd": p[1], "why": p[2] if len(p) > 2 else ""})
    C["classify"] = []
    for name, body in blocks_h3_raw(secs.get("classify", "")):
        title, cats = [x.strip() for x in name.split("::")]
        cats = [c.strip() for c in cats.split(";")]
        items = []
        for x in body.split("\n"):
            if "::" in x:
                a, b = [y.strip() for y in x.split("::")]
                assert b in cats, (path, x, cats)
                items.append((a, b))
        C["classify"].append({"name": title, "cats": cats, "items": items})
    C["cause"] = [tuple(x.strip() for x in l.split("::", 1)) for l in lines(secs.get("cause"))]
    C["mistakes"] = [tuple(x.strip() for x in l.split("::", 1)) for l in lines(secs.get("mistakes"))]
    C["spec"] = []
    grp = None
    for l in secs.get("spec", "").split("\n"):
        if l.startswith("### "):
            grp = {"t": l[4:].strip(), "pts": []}
            C["spec"].append(grp)
        elif l.strip().startswith("- ") and grp is not None:
            grp["pts"].append(l.strip()[2:])
    C["teach"] = secs.get("teach", "").strip()
    return C


def lines(s):
    return [l for l in (s or "").split("\n") if l.strip() and not l.strip().startswith("//")]


def blocks_h3_raw(s):
    out = []
    for blk in re.split(r"^### ", s or "", flags=re.M)[1:]:
        nl = blk.find("\n")
        out.append((blk[:nl].strip() if nl >= 0 else blk.strip(), blk[nl + 1:].strip() if nl >= 0 else ""))
    return out


def blocks_h3(s):
    out = []
    for name, body in blocks_h3_raw(s):
        latex = ""
        m = re.search(r"\$\$(.+?)\$\$", body, re.S)
        if m:
            latex = m.group(1).strip()
        where = use = example = ""
        for x in body.split("\n"):
            x = x.strip()
            if x.startswith("where"):
                where = x
            elif x.startswith("Use") or x.startswith("Used"):
                use = x
            elif x.startswith("Example"):
                example = x
        out.append({"name": name, "latex": latex, "where": where, "use": use, "example": example, "md": body})
    return out


def parse_extras(path):
    """content/extras/*.md: '@@ N' starts a chapter; sections '=== thm' ('Name :: statement :: proof idea'),
    '=== walk' ('### Title', 'q: ...', '1. prompt :: working', 'ans: ...') and '=== explain' (blocks like 'short')."""
    out, cur, sec, buf = {}, None, None, []
    def flush():
        if cur is not None and sec:
            out.setdefault(cur, {})[sec] = "\n".join(buf).strip("\n")
    for line in open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"^@@ (\d+)\s*$", line)
        if m:
            flush(); cur, sec, buf = int(m.group(1)), None, []
            continue
        m = re.match(r"^=== (\w+)\s*$", line)
        if m:
            flush(); sec, buf = m.group(1), []
            continue
        buf.append(line)
    flush()
    res = {}
    for n, secs in out.items():
        R = res.setdefault(n, {"thm": [], "walk": [], "explain": []})
        for l in lines(secs.get("thm")):
            p = [x.strip() for x in l.split(" :: ")]
            assert len(p) == 3, (path, l)
            R["thm"].append({"name": p[0], "stmt": p[1], "proof": p[2]})
        for name, body in blocks_h3_raw(secs.get("walk", "")):
            w = {"name": name, "q": "", "steps": [], "ans": ""}
            for x in body.split("\n"):
                x = x.strip()
                mm = re.match(r"^\d+\.\s+(.*)$", x)
                if mm:
                    a, b = [y.strip() for y in mm.group(1).split(" :: ", 1)]
                    w["steps"].append({"p": a, "w": b})
                elif x.startswith("q:"):
                    w["q"] = x[2:].strip()
                elif x.startswith("ans:"):
                    w["ans"] = x[4:].strip()
            assert w["q"] and len(w["steps"]) >= 3, (path, n, name)
            R["walk"].append(w)
        for blk in re.split(r"\n\s*\n", secs.get("explain", "").strip()):
            if not blk.strip():
                continue
            d = {"q": "", "ms": [], "kw": []}
            for x in blk.split("\n"):
                x = x.strip()
                if x.startswith("ms:"):
                    d["ms"] = [y.strip() for y in x[3:].split(" | ")]
                elif x.startswith("kw:"):
                    d["kw"] = [[a.strip() for a in k.split("|")] for k in x[3:].split(";")]
                elif x:
                    d["q"] = (d["q"] + " " + x).strip()
            m = re.search(r"\[(\d+)\]\s*$", d["q"])
            assert m and len(d["ms"]) == int(m.group(1)), (path, n, d["q"][:60], len(d["ms"]))
            d["marks"] = int(m.group(1))
            R["explain"].append(d)
    return res


def parse_deep(path):
    """Longer notes: '@@ N' starts chapter N; an optional '> reading: ...' line names book chapters to read alongside;
    '## N.x' adds its body to the end of existing section N.x, '## N.x Title' with a new number adds a new section."""
    out, n = {}, None
    for block in re.split(r"^@@ (\d+)\s*$", open(path, encoding="utf-8").read(), flags=re.M)[1:]:
        if n is None:
            n = int(block); continue
        D = out.setdefault(n, {"reading": "", "secs": []})
        m = re.search(r"^> reading: (.+)$", block, flags=re.M)
        if m:
            D["reading"] = m.group(1).strip()
            block = block.replace(m.group(0), "")
        parts = re.split(r"^## (\d+\.\d+)(?: (.+))?$", block, flags=re.M)
        for i in range(1, len(parts), 3):
            D["secs"].append((parts[i], (parts[i + 1] or "").strip(), parts[i + 2].strip("\n")))
        n = None
    return out


def merge_deep(C, D):
    src = C["source"]
    for sid, title, body in D["secs"]:
        assert sid.split(".")[0] == str(C["n"]), (C["n"], sid)
        m = re.search(rf"^## {re.escape(sid)} .+$", src, flags=re.M)
        if m:
            nxt = re.search(r"^## \d+\.\d+ ", src[m.end():], flags=re.M)
            at = m.end() + nxt.start() if nxt else len(src)
            src = src[:at].rstrip("\n") + "\n\n" + body.strip() + "\n\n" + src[at:]
        else:
            assert title, f"new section {sid} needs a title"
            src = src.rstrip("\n") + f"\n\n## {sid} {title}\n" + body.strip() + "\n"
    C["source"] = src.rstrip("\n") + "\n"
    C["reading"] = "; ".join(x for x in [C.get("reading", ""), D["reading"]] if x)
