import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mgen.core import *          # L, C, fmt, num, expr, eqn, sset, tup, ineq, cplx, mat, nz, Q, sp symbols

# key, title, icon, representative chapter (for Weak Spots), blurb
TOPICS = [
    ("algebra", "Algebra and surds", "🧮", 2, "Indices, surds, rearranging and hidden quadratics"),
    ("quadratics", "Quadratics and inequalities", "📈", 3, "Roots, discriminants, completing the square, inequalities"),
    ("polynomials", "Polynomials and partial fractions", "🧩", 5, "Factor theorem, division, roots, partial fractions"),
    ("coordgeom", "Coordinate geometry and circles", "📐", 7, "Lines, circles, tangents, loci"),
    ("functions", "Functions and modulus", "🔀", 14, "Composites, inverses, modulus, ranges"),
    ("sequences", "Sequences and series", "🔢", 15, "Arithmetic, geometric, sigma notation, recurrences"),
    ("binomial", "Binomial expansion", "🎯", 8, "Coefficients, approximations, negative and fractional powers"),
    ("trig", "Trigonometry", "📏", 16, "Equations, identities, harmonic form, triangles"),
    ("explog", "Exponentials and logarithms", "🌱", 10, "Log laws, exponential equations, models"),
    ("differentiation", "Differentiation", "∂", 17, "Rules, tangents, stationary points, rates"),
    ("integration", "Integration", "∫", 18, "Techniques, definite integrals, areas, volumes"),
    ("diffeq", "Differential equations", "🌊", 36, "Separable, linear first order, second order"),
    ("vectors", "Vectors", "➡️", 31, "Magnitudes, angles, lines, planes, distances"),
    ("complex", "Complex numbers", "🌀", 28, "Arithmetic, modulus-argument, roots, loci"),
    ("matrices", "Matrices and linear algebra", "🔲", 43, "Determinants, inverses, eigenvalues, systems"),
    ("numbertheory", "Proof and number theory", "🔑", 1, "Divisibility, primes, modular arithmetic, induction"),
    ("probability", "Probability and counting", "🎲", 21, "Counting, conditional probability, expectation"),
    ("distributions", "Probability distributions", "🔔", 23, "Binomial, Poisson, normal, continuous random variables"),
    ("statistics", "Statistical inference", "📊", 53, "Estimation, confidence intervals, tests"),
    ("kinematics", "Kinematics and projectiles", "🚀", 24, "suvat, variable acceleration, projectiles"),
    ("forces", "Forces and moments", "⚖️", 27, "Newton's laws, friction, slopes, moments"),
    ("limits", "Limits and convergence", "♾️", 38, "Limits, series tests, sums"),
    ("multivar", "Multivariable calculus", "🗻", 47, "Partial derivatives, gradients, double integrals"),
    ("groups", "Groups and abstract algebra", "🔷", 46, "Orders, cyclic groups, permutations, rings"),
    ("numerical", "Numerical methods", "🖩", 55, "Iteration, Newton's method, quadrature, errors"),
]
T = {}   # key -> {level: [fn]}


def ch(key, lvl):
    def deco(f):
        T.setdefault(key, {}).setdefault(lvl, []).append(f)
        f.key, f.lvl = key, lvl
        return f
    return deco


import re as _re


def _tidy(chk, q):
    """Rounding rules for the auto-marker: answers are marked to the accuracy the question asks for
    (the checker's own decimal rule), so drop template tolerances and set dp / sf from the wording."""
    if not isinstance(chk, dict): return
    if chk.get("t") == "num":
        chk.pop("tol", None)
        m = _re.search(r"(\d) d\.p\.", q)
        if m: chk["dp"] = int(m.group(1))
        m = _re.search(r"(\d) s\.f\.", q)
        if m and int(m.group(1)) > 3: chk["sf"] = int(m.group(1))
    for k in ("items",):
        for c in chk.get(k, []) or []:
            _tidy(c, q)


def build(per_level=100, avoid=frozenset()):
    """{key: [items]} with up to per_level unique questions at each level."""
    out = {}
    for key, *_ in TOPICS:
        items, seen = [], set()
        for lvl in range(1, 6):
            fs = T.get(key, {}).get(lvl, [])
            got, i, fails = 0, 0, 0
            while got < per_level and fs and i < per_level * 60:
                f = fs[i % len(fs)]
                i += 1
                try:
                    it = f(random.Random(f"ch|{key}|{lvl}|{i}"))
                except Exception:
                    fails += 1
                    continue
                nq = _re.sub(r"\s+", " ", it["q"]).strip().lower() if it else None
                if not it or nq in seen or nq in avoid:
                    continue
                seen.add(nq)
                it.update(lvl=lvl, gen=f.__name__)
                _tidy(it["chk"], it["q"])
                items.append(it)
                got += 1
        out[key] = items
    return out
