"""University Year 3 generators: chapters 56-62."""
import math
import sympy as sp
from scipy import stats as SS
from .core import *


def _ord(n):
    return f"{n}" + ("th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def _mc(it):
    it["kind"] = "mcq"
    return it


def _yesno(cond):
    return ("yes", "true") if cond else ("no", "false")


# ================================================================== 56 Metric spaces & topology
@gen(56, "Metrics on R^n")
def g_metrics(r):
    n = r.choice([2, 3])
    P = [r.randint(-5, 5) for _ in range(n)]
    Qp = [r.randint(-5, 5) for _ in range(n)]
    if P == Qp:
        return None
    d = [abs(a_ - b_) for a_, b_ in zip(P, Qp)]
    which = r.choice(["d_1", "d_2", "d_\\infty"])
    v_ = {"d_1": sp.Integer(sum(d)), "d_2": sp.sqrt(sum(e_ ** 2 for e_ in d)), "d_\\infty": sp.Integer(max(d))}[which]
    nm = {"d_1": "taxicab", "d_2": "Euclidean", "d_\\infty": "sup"}[which]
    pt = lambda v0: "(" + ", ".join(map(str, v0)) + ")"
    return Q(f"Find ${which}(\\mathbf p, \\mathbf q)$ (the {nm} metric) for $\\mathbf p = {pt(P)}$ and $\\mathbf q = {pt(Qp)}$.", L(v_), exact_num(v_), C(v_),
             [f"Coordinate differences: {', '.join(map(str, d))}", f"${which} = {L(v_)}$"], marks=2)


@gen(56, "Sup metric on functions")
def g_supnorm(r):
    a_ = r.randint(1, 4)
    kind = r.choice(["lin", "quad"])
    if kind == "lin":
        f, g_ = a_ * x, x ** 2
        h = sp.Abs(f - g_)
        cands = [0, 1, sp.Rational(a_, 2)]
    else:
        f, g_ = x ** 2, a_ * x ** 3
        cands = [0, 1, sp.Rational(2, 3 * a_)]
    h = sp.Abs(f - g_)
    v_ = max((h.subs(x, c0) for c0 in cands if 0 <= c0 <= 1), key=lambda e_: float(e_))
    return Q(f"Find $d_\\infty(f, g) = \\sup_{{x \\in [0, 1]}} |f(x) - g(x)|$ for $f(x) = {L(f)}$ and $g(x) = {L(g_)}$.", L(v_), exact_num(v_), C(v_),
             [f"$|f - g| = {L(h)}$", "Check endpoints and stationary points in $[0, 1]$", f"$\\sup = {L(v_)}$"], marks=3)


@gen(56, "Contraction mapping theorem")
def g_contraction(r):
    k = sp.Rational(r.choice([1, 1, 2, 1, 3]), r.choice([2, 3, 4, 5]))
    if k >= 1:
        return None
    b_ = nz(r, -6, 6)
    fx = k * x + b_
    fix = sp.Rational(b_) / (1 - k)
    return Q(f"$T(x) = {L(fx)}$ is a contraction on $\\mathbb R$. Find its unique fixed point.", L(fix), exact_num(fix), C(fix),
             [f"Lipschitz constant ${L(k)} < 1$, so Banach's theorem applies", f"Solve $x = {L(fx)}$", f"$x = {L(fix)}$"], marks=2)


@gen(56, "Open and closed sets")
def g_openclosed(r):
    S = [("(0, 1)", "open, not closed"), ("[0, 1]", "closed, not open"), ("[0, 1)", "neither open nor closed"), ("\\mathbb R", "both open and closed"),
         ("\\mathbb Z", "closed, not open"), ("\\mathbb Q", "neither open nor closed"), ("\\{1/n : n \\in \\mathbb N\\}", "neither open nor closed"), ("(0, \\infty)", "open, not closed"), ("\\emptyset", "both open and closed")]
    s, ans = r.choice(S)
    opts = ["Open, not closed", "Closed, not open", "Neither open nor closed", "Both open and closed"]
    return _mc(mcq(f"In $\\mathbb R$ with the usual metric, the set ${s}$ is:", ans[0].upper() + ans[1:], [o for o in opts if o.lower() != ans], "Check whether every point has a ball inside the set (open) and whether limits of sequences in the set stay in it (closed).", r))


@gen(56, "Closure and interior")
def g_closure(r):
    a_, b_ = sorted(r.sample(range(-6, 7), 2))
    kind = r.choice(["closure", "interior"])
    S = r.choice([f"[{a_}, {b_})", f"({a_}, {b_}]", f"({a_}, {b_}) \\cup \\{{{b_ + 2}\\}}"])
    if kind == "closure":
        ansL = (b_ - a_) + (0 if "cup" not in S else 0)
        q = f"Find the length (Lebesgue measure) of the closure of $S = {S}$ in $\\mathbb R$."
        v_ = sp.Integer(b_ - a_)
        w = [f"$\\overline S = [{a_}, {b_}]" + (f" \\cup \\{{{b_ + 2}\\}}" if "cup" in S else "") + "$", f"Length $= {b_ - a_}$"]
    else:
        q = f"The interior of $S = {S}$ is an open interval $(p, q)$. Find $p + q$."
        v_ = sp.Integer(a_ + b_)
        w = [f"$S^\\circ = ({a_}, {b_})$", f"$p + q = {a_ + b_}$"]
    return Q(q, L(v_), exact_num(v_), C(v_), w, marks=2)


@gen(56, "Compactness and completeness")
def g_compact(r):
    S = [("$[0, 1]$", "Compact", "closed and bounded in $\\mathbb R$ (Heine–Borel)"), ("$(0, 1)$", "Not compact", "not closed: $1/n \\to 0 \\notin (0,1)$"),
         ("$[0, \\infty)$", "Not compact", "unbounded"), ("$\\{0\\} \\cup \\{1/n\\}$", "Compact", "closed and bounded"), ("$\\mathbb Z$", "Not compact", "unbounded"),
         ("the unit circle in $\\mathbb R^2$", "Compact", "closed and bounded in $\\mathbb R^2$")]
    s, ans, why = r.choice(S)
    return _mc(mcq(f"Is {s} (usual metric) compact?", ans, ["Compact" if ans != "Compact" else "Not compact", "Only sequentially compact", "Only complete"], f"It is {why}.", r))


# ================================================================== 57 Measure & integration
@gen(57, "Lebesgue measure of sets")
def g_lebesgue(r):
    pts = sorted(r.sample(range(-8, 9), 4))
    a_, b_, c_, d_ = pts
    extra = r.choice(["", " \\cup \\mathbb Q", " \\cup \\{0, 1, 2\\}", " \\setminus \\mathbb Q"])
    v_ = sp.Integer(b_ - a_ + d_ - c_)
    return Q(f"Find the Lebesgue measure of $[{a_}, {b_}] \\cup ({c_}, {d_}){extra}$.", L(v_), exact_num(v_), C(v_),
             ["Countable sets have measure $0$" if extra else "Disjoint intervals: add lengths", f"$\\lambda = {b_ - a_} + {d_ - c_} = {v_}$"], marks=2)


@gen(57, "The Cantor set")
def g_cantor(r):
    n = r.randint(2, 6)
    v_ = sp.Rational(2, 3) ** n
    kind = r.choice(["len", "rem"])
    if kind == "len":
        return Q(f"After ${n}$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains?", L(v_), exact_num(v_), C(v_),
                 ["Each step keeps $\\frac{2}{3}$ of the length", f"$\\left(\\frac{{2}}{{3}}\\right)^{{{n}}} = {L(v_)}$"], marks=2)
    return Q(f"After ${n}$ steps of the middle-thirds Cantor construction on $[0, 1]$, how many closed intervals remain?", str(2 ** n), num(2 ** n), str(2 ** n),
             ["Each interval splits into 2", f"$2^{{{n}}} = {2 ** n}$"], marks=1)


@gen(57, "Integrals of simple functions")
def g_simple(r):
    k = r.randint(2, 3)
    cuts = sorted(r.sample(range(1, 10), k))
    pts = [0] + cuts
    vals = [r.randint(-3, 5) for _ in range(k)]
    v_ = sum(vals[i] * (pts[i + 1] - pts[i]) for i in range(k))
    desc = " + ".join(f"{vals[i]}\\,\\mathbf 1_{{[{pts[i]}, {pts[i + 1]})}}" for i in range(k)).replace("+ -", "- ")
    return Q(f"Find $\\displaystyle\\int \\phi\\,d\\lambda$ for the simple function $\\phi = {desc}$.", str(v_), num(v_), str(v_),
             ["$\\int \\sum a_i \\mathbf 1_{A_i} = \\sum a_i \\lambda(A_i)$", f"$= {v_}$"], marks=2)


@gen(57, "Convergence theorems")
def g_dct(r):
    S = [("\\int_0^1 x^n\\,dx", "0", 0, "$x^n \\to 0$ a.e., dominated by $1$ (DCT)"),
         ("\\int_0^1 \\frac{n x}{1 + n x}\\,dx", "1", 1, "integrand $\\to 1$ a.e., dominated by $1$"),
         ("\\int_0^\\infty e^{-x}\\cos(x/n)\\,dx", "1", 1, "integrand $\\to e^{-x}$, dominated by $e^{-x}$"),
         ("\\int_0^1 \\left(1 - \\frac{x}{n}\\right)^n dx", "1 - e^{-1}", 1 - math.exp(-1), "integrand $\\uparrow e^{-x}$ (MCT)"),
         ("\\int_0^\\pi \\sin^n x\\,dx", "0", 0, "$\\sin^n x \\to 0$ except at $\\pi/2$, dominated by $1$"),
         ("\\int_0^{1} \\frac{1}{1 + x^n}\\,dx", "1", 1, "integrand $\\to 1$ on $[0,1)$, dominated by $1$")]
    e_, ans, v_, why = r.choice(S)
    return Q(f"Find $\\displaystyle\\lim_{{n \\to \\infty}} {e_}$.", ans, num(v_), ans.replace("e^{-1}", "e^-1"),
             [f"Pointwise limit: {why}", f"Limit $= {ans}$"], marks=3)


@gen(57, "L^p norms")
def g_lp(r):
    k = r.randint(2, 5)
    p_ = r.choice([1, 2])
    v_ = sp.Rational(1, k * p_ + 1) ** sp.Rational(1, p_)
    return Q(f"Find $\\|f\\|_{{{p_}}}$ on $[0, 1]$ for $f(x) = x^{{{k}}}$.", L(v_), exact_num(v_), C(v_),
             [f"$\\|f\\|_{p_}^{p_} = \\int_0^1 x^{{{k * p_}}}\\,dx = \\frac{{1}}{{{k * p_ + 1}}}$", f"$\\|f\\|_{{{p_}}} = {L(v_)}$"], marks=2)


@gen(57, "Null sets")
def g_null(r):
    S = [("$\\mathbb Q$", "Measure zero", "countable"), ("the Cantor set", "Measure zero", "$(2/3)^n \\to 0$"), ("$[0, 1] \\setminus \\mathbb Q$", "Measure 1", "$\\lambda([0,1]) - \\lambda(\\mathbb Q \\cap [0,1]) = 1$"),
         ("$\\mathbb Z \\times \\mathbb R \\subset \\mathbb R^2$", "Measure zero", "countable union of lines, each null in $\\mathbb R^2$"), ("the set of algebraic numbers", "Measure zero", "countable")]
    s, ans, why = r.choice(S)
    return _mc(mcq(f"What is the Lebesgue measure of {s}?", ans, [o for o in ["Measure zero", "Measure 1", "Infinite measure", "Not measurable"] if o != ans], f"Because it is {why}.", r))


# ================================================================== 58 Galois theory
def _sqfree(r):
    return r.choice([2, 3, 5, 6, 7, 10, 11, 13])


@gen(58, "Degrees of field extensions")
def g_degree(r):
    a_, b_ = r.sample([2, 3, 5, 7, 11], 2)
    kind = r.choice(["two", "cube", "mixed", "same"])
    if kind == "two":
        v_, f = 4, f"\\mathbb Q(\\sqrt{{{a_}}}, \\sqrt{{{b_}}})"
        w = [f"$\\sqrt{{{b_}}} \\notin \\mathbb Q(\\sqrt{{{a_}}})$", "Tower law: $2 \\times 2 = 4$"]
    elif kind == "cube":
        v_, f = 3, f"\\mathbb Q(\\sqrt[3]{{{a_}}})"
        w = [f"$x^3 - {a_}$ is irreducible (Eisenstein at ${a_}$)", "Degree $3$"]
    elif kind == "mixed":
        v_, f = 6, f"\\mathbb Q(\\sqrt{{{a_}}}, \\sqrt[3]{{{b_}}})"
        w = ["Degrees $2$ and $3$ are coprime, both divide the total", "Tower law: $6$"]
    else:
        v_, f = 2, f"\\mathbb Q(\\sqrt{{{a_}}}, \\sqrt{{{4 * a_}}})"
        w = [f"$\\sqrt{{{4 * a_}}} = 2\\sqrt{{{a_}}}$", "Degree $2$"]
    return Q(f"Find $[{f} : \\mathbb Q]$.", str(v_), num(v_), str(v_), w, marks=2)


@gen(58, "Minimal polynomials")
def g_minpoly(r):
    a_, b_ = r.sample([2, 3, 5, 7], 2)
    kind = r.choice(["sum", "single", "cube"])
    if kind == "sum":
        al = sp.sqrt(a_) + sp.sqrt(b_)
    elif kind == "single":
        c_ = nz(r, -3, 3)
        al = c_ + sp.sqrt(a_)
    else:
        al = sp.cbrt(a_) + r.randint(0, 2)
    mp = sp.minimal_polynomial(al, x)
    return Q(f"Find the minimal polynomial of ${L(al)}$ over $\\mathbb Q$.", L(mp), expr(mp), C(mp),
             [f"Let $x = {L(al)}$ and isolate/square the surds", f"$m(x) = {L(mp)}$ (monic, irreducible)"], marks=3)


@gen(58, "Galois groups")
def g_galgroup(r):
    S = [("x^2 - 2", 2), ("x^3 - 2", 6), ("x^4 - 2", 8), ("(x^2 - 2)(x^2 - 3)", 4), ("x^5 - 2", 20), ("x^3 - 3", 6), ("x^4 - 1", 2), ("x^2 + x + 1", 2), ("x^4 + x^3 + x^2 + x + 1", 4), ("x^4 - 5x^2 + 6", 4)]
    p, v_ = r.choice(S)
    return Q(f"Find the order of the Galois group of the splitting field of ${p}$ over $\\mathbb Q$.", str(v_), num(v_), str(v_),
             ["$|\\mathrm{Gal}(L/\\mathbb Q)| = [L : \\mathbb Q]$ for a splitting field", f"$= {v_}$"], marks=3)


@gen(58, "Cyclotomic fields")
def g_cyclo(r):
    n = r.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16])
    v_ = int(sp.totient(n))
    return Q(f"Find $[\\mathbb Q(\\zeta_{{{n}}}) : \\mathbb Q]$, where $\\zeta_{{{n}}}$ is a primitive {_ord(n)} root of unity.", str(v_), num(v_), str(v_),
             ["Degree $= \\varphi(n)$ (the cyclotomic polynomial is irreducible)", f"$\\varphi({n}) = {v_}$"], marks=2)


@gen(58, "Eisenstein's criterion")
def g_eisen(r):
    p_ = r.choice([2, 3, 5, 7])
    n = r.randint(3, 5)
    cs = [p_ * nz(r, -3, 3) for _ in range(n - 1)]
    const = p_ * r.choice([1, -1, 2, -2, 3])
    if r.random() < 0.3:
        const = p_ * p_ * r.choice([1, -1])
    f = x ** n + sum(cs[i] * x ** (i + 1) for i in range(n - 1)) + const
    ok = const % (p_ * p_) != 0
    ans = "yes" if ok else "no"
    return Q(f"Does Eisenstein's criterion at $p = {p_}$ apply directly to ${L(f)}$?", f"\\text{{{ans}}}", text(ans, "applies" if ok else "does not apply"), ans,
             [f"All non-leading coefficients divisible by ${p_}$; leading coefficient $1$", f"Constant term ${const}$ {'is not' if ok else 'is'} divisible by ${p_ * p_}$", f"So {'it applies' if ok else 'it does not apply'}."], marks=2)


@gen(58, "Finite fields and subfields")
def g_finfield(r):
    p_ = r.choice([2, 3, 5])
    n = r.choice([2, 3, 4, 6, 8, 12])
    kind = r.choice(["sub", "mult"])
    if kind == "sub":
        v_ = len(sp.divisors(n))
        return Q(f"How many subfields does $\\mathbb F_{{{p_}^{{{n}}}}}$ have?", str(v_), num(v_), str(v_),
                 [f"Subfields are $\\mathbb F_{{{p_}^d}}$ for each $d \\mid {n}$", f"$d \\in \\{{{', '.join(map(str, sp.divisors(n)))}\\}}$: {v_} subfields"], marks=2)
    if p_ ** n > 10 ** 6:
        return None
    v_ = p_ ** n - 1
    return Q(f"What is the order of the multiplicative group $\\mathbb F_{{{p_}^{{{n}}}}}^\\times$?", str(v_), num(v_), str(v_),
             ["Every non-zero element is a unit", f"${p_}^{{{n}}} - 1 = {v_}$"], marks=1)


# ================================================================== 59 Likelihood theory
@gen(59, "MLE for standard models")
def g_mle3(r):
    kind = r.choice(["exp", "bern", "geom"])
    n = r.randint(5, 8)
    if kind == "exp":
        data = [round(r.uniform(0.2, 4), 1) for _ in range(n)]
        v_ = n / sum(data)
        q = f"Data from an exponential distribution with rate $\\lambda$: {', '.join(map(str, data))}. Find the MLE $\\hat\\lambda$ (3 s.f.)."
        w = ["$\\ell(\\lambda) = n\\ln\\lambda - \\lambda\\sum x_i$", f"$\\hat\\lambda = n/\\sum x_i = {n}/{round(sum(data), 2)}$"]
    elif kind == "bern":
        data = [r.randint(0, 1) for _ in range(n + 5)]
        if sum(data) in (0, len(data)):
            return None
        v_ = sum(data) / len(data)
        q = f"Bernoulli($p$) data: {', '.join(map(str, data))}. Find the MLE $\\hat p$ (3 s.f.)."
        w = ["$\\ell(p) = k\\ln p + (n - k)\\ln(1 - p)$", f"$\\hat p = k/n = {sum(data)}/{len(data)}$"]
    else:
        data = [r.randint(1, 6) for _ in range(n)]
        v_ = n / sum(data)
        q = f"Geometric data (number of trials to first success, parameter $p$): {', '.join(map(str, data))}. Find the MLE $\\hat p$ (3 s.f.)."
        w = ["$\\ell(p) = n\\ln p + (\\sum x_i - n)\\ln(1 - p)$", f"$\\hat p = n/\\sum x_i = {n}/{sum(data)}$"]
    return Q(q, fmt(v_), num(v_), fmt(v_), w + [f"$= {fmt(v_)}$"], marks=3)


@gen(59, "Fisher information")
def g_fisher(r):
    kind = r.choice(["bern", "pois", "norm", "exp"])
    n = r.choice([1, 10, 20, 50, 100])
    if kind == "bern":
        p_ = sp.Rational(r.choice([1, 1, 2, 3]), r.choice([4, 5, 10]))
        I1 = 1 / (p_ * (1 - p_))
        mdl, par = f"Bernoulli($p$) at $p = {L(p_)}$", "p(1 - p)"
    elif kind == "pois":
        lam = r.randint(1, 8)
        I1 = sp.Rational(1, lam)
        mdl, par = f"Poisson($\\lambda$) at $\\lambda = {lam}$", "\\lambda"
    elif kind == "norm":
        s2 = r.choice([1, 2, 4, 9])
        I1 = sp.Rational(1, s2)
        mdl, par = f"$N(\\mu, {s2})$ (for $\\mu$, variance known)", "\\sigma^2"
    else:
        lam = r.randint(1, 5)
        I1 = sp.Rational(1, lam ** 2)
        mdl, par = f"Exponential($\\lambda$) at $\\lambda = {lam}$", "\\lambda^2"
    v_ = n * I1
    return Q(f"Find the Fisher information $I_n$ in a sample of $n = {n}$ from {mdl}.", L(v_), exact_num(v_), C(v_),
             [f"$I_1 = 1/{par} = {L(I1)}$", f"$I_n = n I_1 = {L(v_)}$"], marks=2)


@gen(59, "Cramér-Rao lower bound")
def g_crlb(r):
    n = r.choice([10, 20, 25, 50, 100])
    kind = r.choice(["pois", "bern"])
    if kind == "pois":
        lam = r.randint(1, 9)
        v_ = sp.Rational(lam, n)
        q = f"Find the Cramér–Rao lower bound for the variance of an unbiased estimator of $\\lambda$ from $n = {n}$ Poisson observations with $\\lambda = {lam}$."
        w = ["$I_1(\\lambda) = 1/\\lambda$", f"CRLB $= \\lambda/n = {L(v_)}$"]
    else:
        p_ = sp.Rational(r.choice([1, 3]), r.choice([4, 5, 10]))
        v_ = p_ * (1 - p_) / n
        q = f"Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = {n}$ Bernoulli trials with $p = {L(p_)}$."
        w = ["$I_1(p) = \\frac{1}{p(1-p)}$", f"CRLB $= \\frac{{p(1-p)}}{{n}} = {L(v_)}$"]
    return Q(q, L(v_), exact_num(v_), C(v_), w, marks=2)


@gen(59, "Likelihood ratio tests")
def g_lrt(r):
    n = r.choice([10, 20, 30])
    lam0 = r.randint(2, 5)
    xbar = round(lam0 + r.choice([-1, 1]) * r.uniform(0.3, 1.5), 1)
    if xbar <= 0:
        return None
    s_ = n * xbar
    v_ = 2 * (s_ * math.log(xbar / lam0) - n * (xbar - lam0))
    return Q(f"$n = {n}$ Poisson observations have $\\bar x = {xbar}$. Find the likelihood ratio statistic $-2\\ln\\Lambda$ for $H_0: \\lambda = {lam0}$ (3 s.f.).", fmt(v_), num(v_), fmt(v_),
             ["$-2\\ln\\Lambda = 2[\\ell(\\hat\\lambda) - \\ell(\\lambda_0)]$, $\\hat\\lambda = \\bar x$", f"$= 2\\left[n\\bar x\\ln\\frac{{\\bar x}}{{\\lambda_0}} - n(\\bar x - \\lambda_0)\\right]$", f"$= {fmt(v_)}$"], marks=4)


@gen(59, "Wald confidence intervals")
def g_wald(r):
    n = r.choice([50, 100, 200, 400])
    k = r.randint(int(n * 0.2), int(n * 0.8))
    ph = k / n
    z = 1.96
    se = math.sqrt(ph * (1 - ph) / n)
    lo, hi = ph - z * se, ph + z * se
    return Q(f"In $n = {n}$ trials there are ${k}$ successes. Find an approximate $95\\%$ Wald interval for $p$ (3 s.f.). Type lower, upper.", f"({fmt(lo)}, {fmt(hi)})", tup([num(lo, tol=0.002), num(hi, tol=0.002)]), f"{fmt(lo)}, {fmt(hi)}",
             [f"$\\hat p = {fmt(ph, 4)}$, $\\mathrm{{SE}} = \\sqrt{{\\hat p(1-\\hat p)/n}} = {fmt(se)}$", f"$\\hat p \\pm 1.96\\,\\mathrm{{SE}}$", f"$({fmt(lo)}, {fmt(hi)})$"], marks=3)


@gen(59, "Score functions")
def g_score(r):
    n = r.choice([5, 10, 20])
    lam0 = r.randint(1, 5)
    s_ = r.randint(n, 6 * n)
    v_ = sp.Rational(s_, lam0) - n
    return Q(f"$n = {n}$ Poisson observations have $\\sum x_i = {s_}$. Evaluate the score $U(\\lambda) = \\ell'(\\lambda)$ at $\\lambda = {lam0}$.", L(v_), exact_num(v_), C(v_),
             ["$\\ell(\\lambda) = \\sum x_i \\ln\\lambda - n\\lambda + \\text{const}$", "$U(\\lambda) = \\frac{\\sum x_i}{\\lambda} - n$", f"$U({lam0}) = {L(v_)}$"], marks=2)


# ================================================================== 60 Bayesian statistics
@gen(60, "Beta-binomial updating")
def g_betabin(r):
    a_, b_ = r.randint(1, 5), r.randint(1, 5)
    n = r.randint(5, 30)
    k = r.randint(0, n)
    kind = r.choice(["mean", "params", "map", "pred"])
    A, B = a_ + k, b_ + n - k
    if kind == "mean":
        v_ = sp.Rational(A, A + B)
        return Q(f"Prior $p \\sim \\mathrm{{Beta}}({a_}, {b_})$. You observe ${k}$ successes in ${n}$ trials. Find the posterior mean of $p$.", L(v_), exact_num(v_), C(v_),
                 [f"Posterior $\\mathrm{{Beta}}({A}, {B})$", f"Mean $= \\frac{{{A}}}{{{A + B}}} = {L(v_)}$"], marks=3)
    if kind == "params":
        return Q(f"Prior $p \\sim \\mathrm{{Beta}}({a_}, {b_})$. You observe ${k}$ successes in ${n}$ trials. The posterior is $\\mathrm{{Beta}}(\\alpha, \\beta)$. Find $(\\alpha, \\beta)$.", f"({A}, {B})", tup([A, B]), f"({A}, {B})",
                 ["Conjugacy: add successes to $\\alpha$, failures to $\\beta$", f"$({a_} + {k}, {b_} + {n - k}) = ({A}, {B})$"], marks=2)
    if kind == "map":
        if A + B <= 2 or A < 1 or B < 1:
            return None
        v_ = sp.Rational(A - 1, A + B - 2)
        return Q(f"Prior $p \\sim \\mathrm{{Beta}}({a_}, {b_})$, data ${k}$ successes in ${n}$ trials. Find the posterior mode (MAP estimate) of $p$.", L(v_), exact_num(v_), C(v_),
                 [f"Posterior $\\mathrm{{Beta}}({A}, {B})$", f"Mode $= \\frac{{\\alpha - 1}}{{\\alpha + \\beta - 2}} = {L(v_)}$"], marks=3)
    v_ = sp.Rational(A, A + B)
    return Q(f"Prior $p \\sim \\mathrm{{Beta}}({a_}, {b_})$, data ${k}$ successes in ${n}$ trials. Find the posterior predictive probability that the next trial is a success.", L(v_), exact_num(v_), C(v_),
             [f"Posterior $\\mathrm{{Beta}}({A}, {B})$", f"$P(\\text{{success}}) = E[p \\mid \\text{{data}}] = {L(v_)}$"], marks=3)


@gen(60, "Normal-normal updating")
def g_normnorm(r):
    m0 = r.randint(0, 20)
    t0 = r.choice([1, 4, 9, 16])
    s2 = r.choice([1, 4, 9, 16, 25])
    n = r.choice([1, 4, 5, 10, 25])
    xbar = m0 + r.randint(-6, 6)
    prec = sp.Rational(1, t0) + sp.Rational(n, s2)
    mn = (sp.Rational(m0, t0) + sp.Rational(n * xbar, s2)) / prec
    kind = r.choice(["mean", "var"])
    q0 = f"Prior $\\mu \\sim N({m0}, {t0})$; data: $n = {n}$ observations from $N(\\mu, {s2})$ with $\\bar x = {xbar}$."
    if kind == "mean":
        return Q(q0 + " Find the posterior mean of $\\mu$.", L(mn), exact_num(mn), C(mn),
                 [f"Posterior precision $= \\frac{{1}}{{{t0}}} + \\frac{{{n}}}{{{s2}}} = {L(prec)}$", "Posterior mean = precision-weighted average of prior mean and $\\bar x$", f"$= {L(mn)}$"], marks=3)
    v_ = 1 / prec
    return Q(q0 + " Find the posterior variance of $\\mu$.", L(v_), exact_num(v_), C(v_),
             [f"Posterior precision $= \\frac{{1}}{{{t0}}} + \\frac{{{n}}}{{{s2}}} = {L(prec)}$", f"Variance $= {L(v_)}$"], marks=2)


@gen(60, "Gamma-Poisson updating")
def g_gampois(r):
    a_, b_ = r.randint(1, 6), r.randint(1, 4)
    n = r.randint(3, 10)
    s_ = r.randint(0, 5 * n)
    A, B = a_ + s_, b_ + n
    v_ = sp.Rational(A, B)
    return Q(f"Prior $\\lambda \\sim \\mathrm{{Gamma}}({a_}, {b_})$ (shape, rate). Poisson data: $n = {n}$, $\\sum x_i = {s_}$. Find the posterior mean of $\\lambda$.", L(v_), exact_num(v_), C(v_),
             [f"Posterior $\\mathrm{{Gamma}}({a_} + {s_}, {b_} + {n}) = \\mathrm{{Gamma}}({A}, {B})$", f"Mean $= {A}/{B} = {L(v_)}$"], marks=3)


@gen(60, "Bayes factors")
def g_bayesf(r):
    n = r.randint(5, 12)
    k = r.randint(0, n)
    p0, p1 = r.sample([sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(1, 3), sp.Rational(2, 3)], 2)
    BF = (p1 ** k * (1 - p1) ** (n - k)) / (p0 ** k * (1 - p0) ** (n - k))
    v_ = float(BF)
    return Q(f"Data: ${k}$ successes in ${n}$ Bernoulli trials. Find the Bayes factor $B_{{10}}$ for $H_1: p = {L(p1)}$ against $H_0: p = {L(p0)}$ (3 s.f.).", fmt(v_), num(v_), fmt(v_),
             ["$B_{10} = \\frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel)", f"$= \\frac{{({L(p1)})^{{{k}}}({L(1 - p1)})^{{{n - k}}}}}{{({L(p0)})^{{{k}}}({L(1 - p0)})^{{{n - k}}}}}$", f"$= {fmt(v_)}$"], marks=3)


@gen(60, "Discrete Bayes' theorem")
def g_discbayes(r):
    prev = sp.Rational(r.choice([1, 2, 5, 10]), r.choice([100, 1000]))
    sens = sp.Rational(r.choice([90, 95, 99]), 100)
    spec = sp.Rational(r.choice([90, 95, 98, 99]), 100)
    v_ = sens * prev / (sens * prev + (1 - spec) * (1 - prev))
    return Q(f"A condition has prevalence ${L(prev)}$. A test has sensitivity ${L(sens)}$ and specificity ${L(spec)}$. Find $P(\\text{{condition}} \\mid +)$ (3 s.f.).", fmt(float(v_)), num(float(v_)), fmt(float(v_)),
             ["$P(+) = P(+\\mid D)P(D) + P(+\\mid D^c)P(D^c)$", "$P(D\\mid +) = \\frac{P(+\\mid D)P(D)}{P(+)}$", f"$= {fmt(float(v_))}$"], marks=3)


@gen(60, "Conjugate priors")
def g_conj(r):
    S = [("Binomial", "Beta"), ("Poisson", "Gamma"), ("Normal (known variance), for the mean", "Normal"), ("Exponential", "Gamma"), ("Geometric", "Beta"), ("Multinomial", "Dirichlet")]
    lik, pri = r.choice(S)
    return _mc(mcq(f"Which family of priors is conjugate to the {lik} likelihood?", pri, [o for o in ["Beta", "Gamma", "Normal", "Dirichlet", "Uniform"] if o != pri], "The posterior stays in the same family as the prior.", r))


# ================================================================== 61 Linear models
def _xy(r):
    n = r.randint(5, 7)
    xs = sorted(r.sample(range(0, 15), n))
    b0, b1 = r.randint(-5, 10), r.choice([-2, -1.5, -1, 0.5, 1, 1.5, 2, 3])
    ys = [round(b0 + b1 * xi + r.randint(-3, 3), 0) for xi in xs]
    return xs, [int(v0) for v0 in ys]


def _fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((a_ - mx) ** 2 for a_ in xs)
    sxy = sum((a_ - mx) * (b_ - my) for a_, b_ in zip(xs, ys))
    syy = sum((b_ - my) ** 2 for b_ in ys)
    b1 = sxy / sxx
    return mx, my, sxx, sxy, syy, b1, my - b1 * mx


@gen(61, "Least-squares estimates")
def g_ls(r):
    xs, ys = _xy(r)
    mx, my, sxx, sxy, syy, b1, b0 = _fit(xs, ys)
    which = r.choice(["slope", "int"])
    v_ = b1 if which == "slope" else b0
    pts = ", ".join(f"({a_}, {b_})" for a_, b_ in zip(xs, ys))
    nm = "\\hat\\beta_1" if which == "slope" else "\\hat\\beta_0"
    return Q(f"Fit $y = \\beta_0 + \\beta_1 x$ by least squares to {pts}. Find ${nm}$ (3 s.f.).", fmt(v_), num(v_, tol=max(0.002, abs(v_) * 0.002)), fmt(v_),
             [f"$S_{{xx}} = {fmt(sxx, 4)}$, $S_{{xy}} = {fmt(sxy, 4)}$", f"$\\hat\\beta_1 = S_{{xy}}/S_{{xx}} = {fmt(b1)}$", f"$\\hat\\beta_0 = \\bar y - \\hat\\beta_1\\bar x = {fmt(b0)}$", f"${nm} = {fmt(v_)}$"], marks=4)


@gen(61, "Coefficient of determination")
def g_r2(r):
    sst = r.randint(50, 500)
    sse = r.randint(5, sst - 5)
    v_ = 1 - sse / sst
    return Q(f"A regression has total sum of squares ${sst}$ and residual sum of squares ${sse}$. Find $R^2$ (3 s.f.).", fmt(v_), num(v_), fmt(v_),
             ["$R^2 = 1 - \\mathrm{SSE}/\\mathrm{SST}$", f"$= 1 - {sse}/{sst} = {fmt(v_)}$"], marks=2)


@gen(61, "Residuals and fitted values")
def g_resid(r):
    b0, b1 = r.randint(-5, 10), r.choice([-2, -1, 0.5, 1, 1.5, 2, 3])
    x0 = r.randint(0, 12)
    y0 = round(b0 + b1 * x0 + r.randint(-4, 4), 1)
    fit = b0 + b1 * x0
    kind = r.choice(["fit", "res"])
    v_ = fit if kind == "fit" else y0 - fit
    q = f"The fitted line is $\\hat y = {b0} {'+' if b1 >= 0 else '-'} {'' if abs(b1) == 1 else abs(b1)}x$. " + (f"Find the fitted value at $x = {x0}$." if kind == "fit" else f"Find the residual for the point $({x0}, {y0})$.")
    return Q(q, fmt(v_, 4), num(v_), fmt(v_, 4), [f"$\\hat y = {fmt(fit, 4)}$", ("Residual $= y - \\hat y$" if kind == "res" else "Substitute"), f"$= {fmt(v_, 4)}$"], marks=2)


@gen(61, "Degrees of freedom and the hat matrix")
def g_df(r):
    n = r.randint(15, 60)
    p_ = r.randint(2, 6)
    kind = r.choice(["df", "trace", "s2"])
    if kind == "df":
        v_ = n - p_
        return Q(f"A linear model with ${p_}$ parameters (including the intercept) is fitted to $n = {n}$ observations. How many residual degrees of freedom are there?", str(v_), num(v_), str(v_), ["Residual df $= n - p$", f"$= {v_}$"], marks=1)
    if kind == "trace":
        v_ = p_
        return Q(f"For a full-rank design matrix $X$ ($n = {n}$, ${p_}$ columns), find $\\mathrm{{tr}}(H)$ where $H = X(X^TX)^{{-1}}X^T$.", str(v_), num(v_), str(v_), ["$\\mathrm{tr}(H) = \\mathrm{tr}((X^TX)^{-1}X^TX) = \\mathrm{tr}(I_p)$", f"$= {v_}$"], marks=2)
    sse = r.randint(20, 400)
    v_ = sse / (n - p_)
    return Q(f"A model with ${p_}$ parameters fitted to $n = {n}$ points has RSS $= {sse}$. Find the unbiased estimate $s^2$ of $\\sigma^2$ (3 s.f.).", fmt(v_), num(v_), fmt(v_), ["$s^2 = \\mathrm{RSS}/(n - p)$", f"$= {sse}/{n - p_} = {fmt(v_)}$"], marks=2)


@gen(61, "Inference for the slope")
def g_slope_t(r):
    b1 = round(r.uniform(-3, 3), 2)
    if abs(b1) < 0.1:
        return None
    s_ = round(r.uniform(0.5, 4), 2)
    sxx = r.randint(20, 400)
    se = s_ / math.sqrt(sxx)
    kind = r.choice(["se", "t"])
    v_ = se if kind == "se" else b1 / se
    return Q(f"In simple linear regression, $\\hat\\beta_1 = {b1}$, $s = {s_}$ and $S_{{xx}} = {sxx}$. Find the " + ("standard error of $\\hat\\beta_1$" if kind == "se" else "$t$-statistic for $H_0: \\beta_1 = 0$") + " (3 s.f.).",
             fmt(v_), num(v_), fmt(v_), [f"$\\mathrm{{SE}}(\\hat\\beta_1) = s/\\sqrt{{S_{{xx}}}} = {fmt(se)}$", ("$t = \\hat\\beta_1/\\mathrm{SE}$" if kind == "t" else "Done"), f"$= {fmt(v_)}$"], marks=2)


@gen(61, "Normal equations")
def g_normal_eq(r):
    X = sp.Matrix([[1, a_] for a_ in sorted(r.sample(range(-3, 6), 3))])
    yv = sp.Matrix([r.randint(-4, 8) for _ in range(3)])
    XtX = X.T * X
    if XtX.det() == 0:
        return None
    beta = XtX.inv() * X.T * yv
    return Q(f"Solve the normal equations $X^TX\\boldsymbol\\beta = X^T\\mathbf y$ for $X = {L(X)}$, $\\mathbf y = {L(yv)}$. Type $(\\beta_0, \\beta_1)$.", f"({L(beta[0])}, {L(beta[1])})", tup([exact_num(beta[0]), exact_num(beta[1])]), f"({C(beta[0])}, {C(beta[1])})",
             [f"$X^TX = {L(XtX)}$, $X^T\\mathbf y = {L(X.T * yv)}$", f"$\\hat{{\\boldsymbol\\beta}} = ({L(beta[0])}, {L(beta[1])})$"], marks=4)


# ================================================================== 62 Markov chains & stochastic processes
def _P2(r):
    p_ = sp.Rational(r.randint(1, 9), 10)
    q_ = sp.Rational(r.randint(1, 9), 10)
    return p_, q_, sp.Matrix([[1 - p_, p_], [q_, 1 - q_]])


@gen(62, "Stationary distributions")
def g_stationary(r):
    p_, q_, P = _P2(r)
    pi = (q_ / (p_ + q_), p_ / (p_ + q_))
    return Q(f"Find the stationary distribution $(\\pi_1, \\pi_2)$ of the Markov chain with transition matrix $P = {L(P)}$.", f"\\left({L(pi[0])}, {L(pi[1])}\\right)", tup([exact_num(pi[0]), exact_num(pi[1])]), f"({C(pi[0])}, {C(pi[1])})",
             [f"Balance: ${L(p_)}\\pi_1 = {L(q_)}\\pi_2$", "$\\pi_1 + \\pi_2 = 1$", f"$\\pi = \\left({L(pi[0])}, {L(pi[1])}\\right)$"], marks=3)


@gen(62, "n-step transition probabilities")
def g_nstep(r):
    p_, q_, P = _P2(r)
    n = r.choice([2, 2, 3])
    i, j = r.randint(1, 2), r.randint(1, 2)
    v_ = (P ** n)[i - 1, j - 1]
    return Q(f"For $P = {L(P)}$, find $P(X_{{{n}}} = {j} \\mid X_0 = {i})$.", L(v_), exact_num(v_), C(v_),
             [f"Compute $P^{{{n}}}$", f"Entry $({i}, {j})$: ${L(v_)}$"], marks=3)


@gen(62, "Gambler's ruin")
def g_ruin(r):
    N = r.randint(4, 10)
    k = r.randint(1, N - 1)
    p_ = sp.Rational(r.choice([1, 2, 2, 3, 4]), 5) if r.random() < 0.7 else sp.Rational(1, 2)
    if p_ == sp.Rational(1, 2):
        v_ = sp.Rational(k, N)
        w = ["Fair game: $P(\\text{reach } N) = k/N$", f"$= {L(v_)}$"]
    else:
        rho = (1 - p_) / p_
        v_ = (1 - rho ** k) / (1 - rho ** N)
        w = [f"$\\rho = q/p = {L(rho)}$", "$P = \\frac{1 - \\rho^k}{1 - \\rho^N}$", f"$= {fmt(float(v_))}$"]
    return Q(f"A gambler starts with £${k}$ and bets £1 at a time, winning each bet with probability ${L(p_)}$. Find the probability of reaching £${N}$ before £0 (3 s.f. if not exact).", L(v_) if p_ == sp.Rational(1, 2) else fmt(float(v_)), exact_num(v_), C(v_) if p_ == sp.Rational(1, 2) else fmt(float(v_)), w, marks=3)


@gen(62, "Mean return times")
def g_return(r):
    p_, q_, P = _P2(r)
    st = r.randint(1, 2)
    pi = q_ / (p_ + q_) if st == 1 else p_ / (p_ + q_)
    v_ = 1 / pi
    return Q(f"For the irreducible chain with $P = {L(P)}$, find the mean return time to state ${st}$.", L(v_), exact_num(v_), C(v_),
             [f"$\\pi_{st} = {L(pi)}$", f"$m_{st} = 1/\\pi_{st} = {L(v_)}$"], marks=3)


@gen(62, "Poisson processes")
def g_poisproc(r):
    lam = r.choice([0.5, 1, 1.5, 2, 3, 4])
    t_ = r.choice([1, 2, 3, 0.5])
    kind = r.choice(["pk", "wait", "mean"])
    mu = lam * t_
    if kind == "pk":
        k = r.randint(0, 5)
        v_ = SS.poisson.pmf(k, mu)
        return Q(f"Events occur as a Poisson process of rate ${lam}$ per hour. Find $P(N({t_}) = {k})$ (3 s.f.).", fmt(v_), num(v_), fmt(v_),
                 [f"$N({t_}) \\sim \\mathrm{{Po}}({fmt(mu, 3)})$", f"$P = e^{{-{fmt(mu, 3)}}}\\frac{{{fmt(mu, 3)}^{{{k}}}}}{{{k}!}} = {fmt(v_)}$"], marks=2)
    if kind == "wait":
        v_ = math.exp(-lam * t_)
        return Q(f"Events occur as a Poisson process of rate ${lam}$ per hour. Find the probability that the first event happens after time ${t_}$ hours (3 s.f.).", fmt(v_), num(v_), fmt(v_),
                 ["Inter-arrival times are $\\mathrm{Exp}(\\lambda)$", f"$P(T > t) = e^{{-\\lambda t}} = {fmt(v_)}$"], marks=2)
    k = r.randint(2, 6)
    v_ = sp.nsimplify(k / lam)
    return Q(f"Events occur as a Poisson process of rate ${lam}$ per hour. Find the expected time until the {_ord(k)} event (hours).", L(v_), exact_num(v_), C(v_),
             [f"$T_{k} \\sim \\mathrm{{Gamma}}({k}, \\lambda)$", f"$E[T_{k}] = {k}/\\lambda = {L(v_)}$"], marks=2)


@gen(62, "Absorption probabilities")
def g_absorb(r):
    a_ = sp.Rational(r.randint(1, 5), 10)
    b_ = sp.Rational(r.randint(1, 5), 10)
    c_ = 1 - a_ - b_
    if c_ < 0:
        return None
    # states 0 (absorbing), 1 (transient), 2 (absorbing): from 1 go to 0 w.p. a, to 2 w.p. b, stay w.p. c
    v_ = a_ / (a_ + b_)
    kind = r.choice(["prob", "time"])
    if kind == "prob":
        return Q(f"From state 1 a chain moves to absorbing state 0 with probability ${L(a_)}$, to absorbing state 2 with probability ${L(b_)}$, and stays at 1 otherwise. Find the probability it is absorbed at 0.", L(v_), exact_num(v_), C(v_),
                 [f"$h_1 = {L(a_)} + {L(c_)}h_1$", f"$h_1 = {L(v_)}$"], marks=2)
    v_ = 1 / (a_ + b_)
    return Q(f"From state 1 a chain moves to absorbing state 0 with probability ${L(a_)}$, to absorbing state 2 with probability ${L(b_)}$, and stays at 1 otherwise. Find the expected time to absorption.", L(v_), exact_num(v_), C(v_),
             [f"$k_1 = 1 + {L(c_)}k_1$", f"$k_1 = {L(v_)}$"], marks=2)
