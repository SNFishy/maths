"""Shared helpers for the maths question generators.

A generator takes a random.Random and returns a question dict made by Q():
  q      the question (markdown with $LaTeX$)
  ans    the answer as LaTeX (shown in mark schemes; the auto-marker reads it too)
  chk    how a typed answer is checked in the browser (mathcheck/view.js):
         {t:"num", v} · {t:"expr", e, c} · {t:"eq", e} · {t:"set"|"tuple", items} · {t:"ineq", e, pts} · {t:"text", alts}
  a      one correct typed answer (calculator syntax); the build checks that it passes chk
  work   worked solution, one step per line (markdown with $LaTeX$)
  ms     mark points (each ends in ✓); the last one is the answer
"""
import math, random, re
from fractions import Fraction
import sympy as sp

x, y, z, t, n, k, s, u, v, w, a, b, c, r_, p, q_, h, m = sp.symbols("x y z t n k s u v w a b c r p q h m")
th = sp.Symbol("theta")
X, Y = sp.symbols("X Y")


# ------------------------------------------------------------------ LaTeX and calculator text
def L(e):
    """LaTeX for a sympy expression or a number."""
    if isinstance(e, str):
        return e
    if isinstance(e, Fraction):
        e = sp.Rational(e.numerator, e.denominator)
    if isinstance(e, float):
        return fmt(e)
    s = sp.latex(e, ln_notation=True, mat_delim="(")
    s = s.replace(r"\operatorname{asin}", r"\arcsin").replace(r"\operatorname{acos}", r"\arccos").replace(r"\operatorname{atan}", r"\arctan")
    s = re.sub(r"\\left\((\w)\s*\\right\)", r"\1", s) if False else s
    return s


def La(e):
    """LaTeX with ascending powers (for series and expansions)."""
    return sp.latex(e, order="rev-lex", ln_notation=True)


def C(e):
    """Calculator text (what a student would type) for a sympy expression or number."""
    if isinstance(e, (int,)):
        return str(e)
    if isinstance(e, float):
        return repr(e)
    if isinstance(e, Fraction):
        return f"{e.numerator}/{e.denominator}" if e.denominator != 1 else str(e.numerator)
    s = sp.sstr(e)
    s = s.replace("**", "^")
    s = re.sub(r"\blog\(", "ln(", s)
    s = re.sub(r"\bAbs\(", "abs(", s)
    s = re.sub(r"\bE\b", "e", s)
    s = re.sub(r"\bfactorial\(", "fact(", s)
    s = re.sub(r"\bI\b", "i", s)
    return s


def fmt(v, sf=3):
    """A number as text to sf significant figures, no trailing junk: 0.0123, 1.23, 12300."""
    if v == 0:
        return "0"
    if isinstance(v, int) or (isinstance(v, float) and v.is_integer() and abs(v) < 1e9):
        return str(int(v))
    d = sf - 1 - int(math.floor(math.log10(abs(v))))
    r = round(v, d)
    if d <= 0:
        return str(int(r))
    out = f"{r:.{d}f}"
    if "." in out:
        st = out.rstrip("0").rstrip(".")
        if abs(float(st) - v) <= 1e-9 * max(1, abs(v)):
            return st
    return out


def dp(v, d):
    return f"{v:.{d}f}"


def frac(p_, q_=1):
    return sp.Rational(p_, q_)


def nz(r, lo, hi, ex=(0,)):
    """Random integer in [lo, hi] avoiding the values in ex."""
    while True:
        v = r.randint(lo, hi)
        if v not in ex:
            return v


def sgn(v):
    """' + 3' / ' - 3' for building expressions as text."""
    return f" + {v}" if v >= 0 else f" - {-v}"


def poly_tex(coeffs, var="x"):
    """coeffs high→low as ints → LaTeX like 3x^{2} - 2x + 5."""
    deg = len(coeffs) - 1
    e = sum(sp.Integer(c_) * sp.Symbol(var) ** (deg - i) for i, c_ in enumerate(coeffs))
    return L(sp.expand(e))


# ------------------------------------------------------------------ answer checks
def num(v, tol=None, dpl=None):
    v = float(v)
    d = {"t": "num", "v": v}
    if tol:
        d["tol"] = tol
    if dpl is not None:
        d["dp"] = dpl
    return d


def expr(e, c_=False):
    d = {"t": "expr", "e": C(e) if not isinstance(e, str) else e}
    if c_:
        d["c"] = True
    return d


def eqn(lhs_minus_rhs):
    return {"t": "eq", "e": C(lhs_minus_rhs) if not isinstance(lhs_minus_rhs, str) else lhs_minus_rhs}


def sset(items):
    return {"t": "set", "items": [i if isinstance(i, dict) else num(i) for i in items]}


def tup(items):
    return {"t": "tuple", "items": [i if isinstance(i, dict) else num(i) for i in items]}


def ineq(e, pts=(), var="x"):
    return {"t": "ineq", "e": e, "pts": [float(p_) for p_ in pts], "v": var}


def cplx(zv):
    zv = complex(sp.N(zv))
    return {"t": "cplx", "re": zv.real, "im": zv.imag}


def cset(vals):
    return {"t": "cset", "items": [{"re": complex(sp.N(v_)).real, "im": complex(sp.N(v_)).imag} for v_ in vals]}


def mat(M_):
    return {"t": "mat", "rows": [[float(sp.N(e_)) for e_ in row] for row in M_.tolist()]}


def matC(M_):
    return "[" + ", ".join("[" + ", ".join(C(e_) for e_ in row) + "]" for row in M_.tolist()) + "]"


def direc(vec):
    return {"t": "dir", "v": [float(sp.N(e_)) for e_ in vec]}


def text(*alts):
    return {"t": "text", "alts": list(alts)}


def exact_num(e):
    """chk for an exact sympy number (accepts the exact form or a decimal to 3 s.f.)."""
    return num(float(sp.N(e, 15)))


# ------------------------------------------------------------------ question builder
def Q(q, ans, chk, a, work, marks=2, ms=None, lvl=None, hint=None):
    """ans: LaTeX of the final answer (without $). a: a typed answer that must pass chk."""
    if ms is None:
        steps = [w_ for w_ in work[:-1] if "$" in w_] or work[:-1]
        need = max(0, marks - 1)
        pts = []
        if need and steps:
            per = max(1, len(steps) // need)
            for i in range(need):
                chunk = steps[i * per:(i + 1) * per] if i < need - 1 else steps[i * per:]
                if chunk:
                    pts.append(chunk[-1] + " ✓")
        while len(pts) < need:
            pts.append("Correct method ✓")
        pts.append(f"Answer: ${ans}$ ✓")
        ms = pts
    return {"q": q, "ans": ans, "chk": chk, "a": a, "work": work, "marks": marks, "ms": ms, "lvl": lvl or (1 if marks <= 2 else 2 if marks <= 4 else 3), "hint": hint}


def mcq(q, right, wrongs, ex="", r=None):
    """A multiple-choice item: options shuffled, ans = index of the right one."""
    opts = [right] + [w_ for w_ in wrongs if w_ != right][:3]
    order = list(range(len(opts)))
    (r or random).shuffle(order)
    return {"q": q, "opts": [opts[i] for i in order], "ans": order.index(0), "ex": ex}


# ------------------------------------------------------------------ registry
GENS = {}    # chapter -> [(fn, topic)]


def gen(ch, topic, weight=1):
    def deco(f):
        GENS.setdefault(ch, []).append((f, topic, weight))
        f.ch, f.topic = ch, topic
        return f
    return deco


def make(ch, i, salt=""):
    """The i-th generated question for chapter ch (deterministic)."""
    G = GENS[ch]
    f, topic, _ = G[i % len(G)]
    for tries in range(40):
        r = random.Random(f"{salt}|{ch}|{i}|{tries}")
        try:
            out = f(r)
        except Exception:
            if tries == 39:
                raise
            continue
        if out:
            out.update(ch=ch, topic=topic, gen=f.__name__)
            return out
    raise RuntimeError(f"generator {f.__name__} failed")


def make_from(f, seed):
    for tries in range(40):
        rr = random.Random(f"{seed}|{tries}")
        try:
            out = f(rr)
        except Exception:
            if tries == 39:
                raise
            continue
        if out:
            out.update(ch=f.ch, topic=f.topic, gen=f.__name__)
            return out
    raise RuntimeError(f"generator {f.__name__} failed")
