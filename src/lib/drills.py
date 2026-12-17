"""The drill pool: up to PER unique generated questions for every question type in every chapter (tens of thousands).
Generation takes about a minute, so the result is cached in src/.cache keyed on the generator source code."""
import os, sys, json, hashlib, glob
from multiprocessing import Pool

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PER = 150          # tries per question type; duplicates are dropped
CACHE = os.path.join(HERE, ".cache")


def _key():
    h = hashlib.sha1(str(PER).encode())
    for p in sorted(glob.glob(os.path.join(HERE, "lib", "mgen", "*.py"))):
        h.update(open(p, "rb").read())
    return h.hexdigest()[:12]


def _slim(it):
    """What the browser needs for one drill item."""
    if it.get("kind") == "mcq":
        return {"k": "mcq", "q": it["q"], "opts": it["opts"], "ans": it["ans"], "ex": it.get("ex", ""), "tag": it["topic"]}
    return {"q": it["q"], "ans": it["ans"], "chk": it["chk"], "work": it["work"], "mk": it["marks"], "tag": it["topic"], "hint": it.get("hint")}


def _chapter(ch):
    sys.path.insert(0, os.path.join(HERE, "lib"))
    import mgen
    from mgen.core import make_from
    out, seen = [], set()
    for f, topic, w in mgen.GENS[ch]:
        for i in range(PER):
            try:
                it = make_from(f, f"d{i}")
            except Exception:
                continue
            if it["q"] in seen:
                continue
            seen.add(it["q"])
            out.append(_slim(it))
    return ch, out


def build(chapters):
    """{chapter: [items]} for the given chapters (cached)."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"drill-{_key()}.json")
    if os.path.exists(path):
        D = {int(k): v for k, v in json.load(open(path, encoding="utf-8")).items()}
        if all(c in D for c in chapters):
            return {c: D[c] for c in chapters}
    for old in glob.glob(os.path.join(CACHE, "drill-*.json")):
        os.remove(old)
    with Pool(min(8, os.cpu_count() or 2)) as p:
        D = dict(p.map(_chapter, sorted(chapters)))
    json.dump(D, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    return D
