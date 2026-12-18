"""Challenges: 25 topics x 500 new questions (100 at each difficulty 1-5).
Generation plus auto-marker validation takes a few minutes, so the validated pool is cached in src/.cache
keyed on the challenge templates and the answer checker. Anything whose question text appears elsewhere on
the site (drills, question bank, chapter questions, papers) is dropped before the 100 per level are taken."""
import os, sys, json, hashlib, glob, subprocess, warnings, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(HERE, ".cache")
PER, SPARE = 100, 20
CHECKER = os.path.join(HERE, "engine-new", "mathcheck", "view.js")


def _key(avoid):
    h = hashlib.sha1(f"{PER}|{SPARE}".encode())
    h.update("\n".join(sorted(avoid)).encode())
    for p in sorted(glob.glob(os.path.join(HERE, "lib", "challenge", "*.py"))) + [CHECKER]:
        h.update(open(p, "rb").read())
    return h.hexdigest()[:12]


def _norm(q):
    return re.sub(r"\s+", " ", q).strip().lower()


def _validate(items):
    """Indices of items whose own model answer fails the site's auto-marker."""
    tmp = os.path.join(CACHE, "ch-validate.json")
    json.dump([{"a": it["a"], "chk": it["chk"]} for it in items], open(tmp, "w", encoding="utf-8"))
    js = ("const M=require(process.argv[1]);const A=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));"
          "const bad=[];A.forEach((it,i)=>{let ok=false;try{ok=M.check(it.a,it.chk).ok}catch(e){}if(!ok)bad.push(i)});console.log(JSON.stringify(bad))")
    out = subprocess.run(["node", "-e", js, CHECKER, tmp], capture_output=True, text=True, check=True).stdout
    os.remove(tmp)
    return set(json.loads(out))


def _pool(avoid):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"challenge-{_key(avoid)}.json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    for old in glob.glob(os.path.join(CACHE, "challenge-*.json")):
        os.remove(old)
    sys.path.insert(0, os.path.join(HERE, "lib"))
    warnings.filterwarnings("ignore")
    import challenge
    raw = challenge.build(per_level=PER + SPARE, avoid=frozenset(avoid))
    flat = [(k, it) for k, v in raw.items() for it in v]
    bad = _validate([it for _, it in flat])
    D = {}
    for i, (k, it) in enumerate(flat):
        if i in bad:
            continue
        D.setdefault(k, []).append({"q": it["q"], "ans": it["ans"], "chk": it["chk"], "a": it["a"], "work": it["work"], "mk": it["marks"], "lvl": it["lvl"], "gen": it["gen"]})
    json.dump(D, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"challenges: generated {len(flat)}, {len(bad)} failed the auto-marker check and were dropped")
    return D


def build(avoid_texts):
    """(topics, {key: [items]}) with PER items per level, none sharing question text with avoid_texts."""
    sys.path.insert(0, os.path.join(HERE, "lib"))
    from challenge.base import TOPICS
    avoid = {_norm(t) for t in avoid_texts if t}
    pool = _pool(avoid)
    out = {}
    for key, *_ in TOPICS:
        items = []
        for lvl in range(1, 6):
            got = [it for it in pool.get(key, []) if it["lvl"] == lvl and _norm(it["q"]) not in avoid][:PER]
            assert len(got) == PER, f"challenge {key} level {lvl}: only {len(got)} questions"
            for i, it in enumerate(got):
                items.append({"id": f"{key}-{lvl}-{i + 1}", **{k: v for k, v in it.items() if k not in ("gen", "a")}})
        out[key] = items
    return TOPICS, out
