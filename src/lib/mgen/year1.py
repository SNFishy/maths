"""University Year 1 generators: chapters 37-46."""
import math, itertools
import sympy as sp
from scipy import stats as SS
from .core import *

lam = sp.Symbol("lambda")


def vt(vv):
    return "\\begin{pmatrix}" + " \\\\ ".join(L(e_) for e_ in vv) + "\\end{pmatrix}"


# ================================================================== 37 Logic, sets and proof
@gen(37, "Counting with sets")
def g_inclusion_exclusion(r):
    A, B, AB = r.randint(20, 80), r.randint(20, 80), 0
    AB = r.randint(3, min(A, B) - 2)
    kind = r.choice(["union", "only"])
    v_ = A + B - AB if kind == "union" else A - AB
    return Q(f"$|A| = {A}$, $|B| = {B}$ and $|A \\cap B| = {AB}$. Find {'$|A \\cup B|$' if kind == 'union' else '$|A \\setminus B|$'}.", str(v_), num(v_), str(v_),
             ["Inclusion–exclusion: $|A\\cup B| = |A| + |B| - |A\\cap B|$" if kind == "union" else "$|A\\setminus B| = |A| - |A\\cap B|$", f"$= {v_}$"], marks=1)


@gen(37, "Power sets and functions")
def g_count_functions(r):
    m_, n_ = r.randint(2, 6), r.randint(2, 6)
    kind = r.choice(["power", "functions", "injections", "relations"])
    if kind == "injections" and m_ > n_:
        m_, n_ = n_, m_
    v_ = {"power": 2 ** m_, "functions": n_ ** m_, "injections": math.perm(n_, m_), "relations": 2 ** (m_ * m_)}[kind]
    q = {"power": f"How many subsets does a set with ${m_}$ elements have?", "functions": f"How many functions are there from a set of size ${m_}$ to a set of size ${n_}$?",
         "injections": f"How many injective functions are there from a set of size ${m_}$ to a set of size ${n_}$?", "relations": f"How many relations are there on a set of size ${m_}$?"}[kind]
    return Q(q, str(v_), num(v_), str(v_), [{"power": "$|\\mathcal P(A)| = 2^{|A|}$", "functions": "$n^m$: each element has $n$ choices", "injections": "$n(n-1)\\cdots(n-m+1)$", "relations": "Subsets of $A\\times A$: $2^{m^2}$"}[kind], f"$= {v_}$"], marks=1)


@gen(37, "Euclid's algorithm")
def g_gcd(r):
    g0 = r.randint(2, 30)
    a_, b_ = g0 * r.randint(3, 40), g0 * r.randint(3, 40)
    g_ = math.gcd(a_, b_)
    return Q(f"Use Euclid's algorithm to find $\\gcd({a_}, {b_})$.", str(g_), num(g_), str(g_), ["Repeatedly replace the larger number by its remainder on division by the smaller.", f"$\\gcd = {g_}$"], marks=2)


@gen(37, "Modular inverses")
def g_mod_inverse(r):
    p_ = r.choice([7, 11, 13, 17, 19, 23, 29, 31])
    a_ = r.randint(2, p_ - 1)
    inv = pow(a_, -1, p_)
    return Q(f"Find the inverse of ${a_}$ modulo ${p_}$ (an integer from $1$ to ${p_ - 1}$).", str(inv), num(inv), str(inv), ["Use the extended Euclidean algorithm (or trial).", f"${a_}\\times {inv} = {a_ * inv} \\equiv 1 \\pmod{{{p_}}}$"], marks=2)


@gen(37, "Negating statements")
def g_negation(r):
    S = [("$\\forall x\\ (x > 0 \\Rightarrow x^2 > 0)$", "$\\exists x\\ (x > 0 \\wedge x^2 \\le 0)$", ["$\\forall x\\ (x \\le 0 \\Rightarrow x^2 \\le 0)$", "$\\exists x\\ (x \\le 0 \\wedge x^2 > 0)$", "$\\forall x\\ (x > 0 \\wedge x^2 \\le 0)$"]),
         ("$\\exists n\\ \\forall m\\ (m \\le n)$", "$\\forall n\\ \\exists m\\ (m > n)$", ["$\\exists n\\ \\forall m\\ (m > n)$", "$\\forall n\\ \\forall m\\ (m > n)$", "$\\exists n\\ \\exists m\\ (m > n)$"]),
         ("$\\forall \\varepsilon > 0\\ \\exists N\\ \\forall n \\ge N\\ |a_n| < \\varepsilon$", "$\\exists \\varepsilon > 0\\ \\forall N\\ \\exists n \\ge N\\ |a_n| \\ge \\varepsilon$",
          ["$\\forall \\varepsilon > 0\\ \\forall N\\ \\exists n \\ge N\\ |a_n| \\ge \\varepsilon$", "$\\exists \\varepsilon > 0\\ \\exists N\\ \\forall n \\ge N\\ |a_n| \\ge \\varepsilon$", "$\\exists \\varepsilon > 0\\ \\forall N\\ \\forall n \\ge N\\ |a_n| > \\varepsilon$"]),
         ("$P \\Rightarrow Q$", "$P \\wedge \\neg Q$", ["$\\neg P \\Rightarrow \\neg Q$", "$Q \\Rightarrow P$", "$\\neg P \\wedge Q$"]),
         ("$P \\vee Q$", "$\\neg P \\wedge \\neg Q$", ["$\\neg P \\vee \\neg Q$", "$P \\wedge \\neg Q$", "$\\neg P \\vee Q$"])]
    s0, right, wrong = r.choice(S)
    it = mcq(f"Which is the negation of {s0}?", right, wrong, "Swap ∀ and ∃, and negate the inner statement; ¬(P ⇒ Q) is P ∧ ¬Q.", r)
    it["kind"] = "mcq"
    return it


@gen(37, "Truth tables")
def g_truth_rows(r):
    forms = [("P \\Rightarrow Q", lambda P_, Q_: (not P_) or Q_), ("P \\wedge \\neg Q", lambda P_, Q_: P_ and not Q_), ("P \\Leftrightarrow Q", lambda P_, Q_: P_ == Q_),
             ("\\neg(P \\vee Q)", lambda P_, Q_: not (P_ or Q_)), ("(P \\Rightarrow Q) \\wedge (Q \\Rightarrow P)", lambda P_, Q_: P_ == Q_), ("P \\vee \\neg Q", lambda P_, Q_: P_ or not Q_)]
    tx, f = r.choice(forms)
    v_ = sum(1 for P_ in (0, 1) for Q_ in (0, 1) if f(P_, Q_))
    return Q(f"In how many of the four rows of its truth table is ${tx}$ true?", str(v_), num(v_), str(v_), ["Work through the rows TT, TF, FT, FF.", f"$= {v_}$"], marks=1)


# ================================================================== 38 Sequences and limits
@gen(38, "Limits of rational sequences")
def g_seq_limit(r):
    a_, b_, c_, d_ = nz(r, -6, 6), r.randint(-9, 9), nz(r, -6, 6), r.randint(-9, 9)
    pw = r.choice([1, 2])
    nu, de = a_ * n ** pw + b_, c_ * n ** pw + d_ * n
    lim = sp.limit(nu / de, n, sp.oo)
    return Q(f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\frac{{{L(nu)}}}{{{L(de)}}}$.", L(lim), exact_num(lim), C(lim), ["Divide top and bottom by the highest power of $n$.", f"$= {L(lim)}$"], marks=2)


@gen(38, "Standard limits")
def g_std_limit(r):
    a_ = r.randint(1, 5)
    kind = r.choice(["e", "root", "ratio", "sqrt"])
    if kind == "e":
        an, lim = (1 + sp.Integer(a_) / n) ** n, sp.exp(a_)
    elif kind == "root":
        an, lim = (a_ * n) ** (1 / n), 1
    elif kind == "ratio":
        an, lim = n ** a_ / 2 ** n, 0
    else:
        an, lim = sp.sqrt(n ** 2 + a_ * n) - n, sp.Rational(a_, 2)
    return Q(f"Find $\\displaystyle\\lim_{{n\\to\\infty}} {L(an)}$.", L(lim), exact_num(lim), C(lim),
             [{"e": "$\\left(1 + \\frac{a}{n}\\right)^n \\to e^a$", "root": "$n^{1/n} \\to 1$ and $a^{1/n} \\to 1$", "ratio": "Exponentials beat powers.", "sqrt": "Multiply by the conjugate."}[kind], f"$= {L(lim)}$"], marks=2)


@gen(38, "Epsilon-N")
def g_epsilon_N(r):
    a_ = r.randint(1, 6)
    eps = r.choice([0.1, 0.01, 0.05, 0.001, 0.02])
    # |a/n| < eps  -> n > a/eps
    N = math.floor(a_ / eps) + 1
    return Q(f"For $a_n = \\dfrac{{{a_}}}{{n}}$, find the smallest $N$ such that $|a_n - 0| < {eps}$ for all $n \\ge N$.", str(N), num(N), str(N), [f"$\\dfrac{{{a_}}}{{n}} < {eps} \\iff n > {fmt(a_ / eps, 5)}$", f"$N = {N}$"], marks=2)


@gen(38, "Limits of recursive sequences")
def g_rec_limit(r):
    a_ = r.choice([2, 3, 5, 6, 7, 12])
    kind = r.choice(["sqrt", "frac"])
    if kind == "sqrt":
        lim = (1 + sp.sqrt(1 + 4 * a_)) / 2
        return Q(f"$a_1 = 1$ and $a_{{n+1}} = \\sqrt{{{a_} + a_n}}$. Assuming the sequence converges, find its limit.", L(lim), exact_num(lim), C(lim),
                 [f"$\\ell = \\sqrt{{{a_} + \\ell}}$, so $\\ell^2 - \\ell - {a_} = 0$", f"$\\ell = {L(lim)}$ (positive root)"], marks=3)
    lim = sp.sqrt(a_)
    return Q(f"$a_1 = 1$ and $a_{{n+1}} = \\dfrac12\\left(a_n + \\dfrac{{{a_}}}{{a_n}}\\right)$. Find the limit.", L(lim), exact_num(lim), C(lim), [f"$\\ell = \\tfrac12(\\ell + {a_}/\\ell)$ gives $\\ell^2 = {a_}$", f"$\\ell = {L(lim)}$"], marks=3)


# ================================================================== 39 Series and convergence
@gen(39, "Telescoping and geometric sums")
def g_series_sum(r):
    kind = r.choice(["geo", "tel", "tel2"])
    if kind == "geo":
        rr = r.choice([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(2, 3), -sp.Rational(1, 2), sp.Rational(1, 4)])
        st = r.randint(0, 2)
        v_ = rr ** st / (1 - rr)
        return Q(f"Find $\\displaystyle\\sum_{{n={st}}}^{{\\infty}} \\left({L(rr)}\\right)^n$.", L(v_), exact_num(v_), C(v_), [f"Geometric, first term ${L(rr ** st)}$, ratio ${L(rr)}$", f"$= {L(v_)}$"], marks=2)
    a_ = r.choice([1, 2, 3])
    v_ = sum(sp.Rational(1, a_ * k0) for k0 in range(1, a_ + 1)) if kind == "tel" else sp.Rational(1, 2)
    if kind == "tel":
        return Q(f"Find $\\displaystyle\\sum_{{n=1}}^{{\\infty}} \\dfrac{{1}}{{n(n + {a_})}}$.", L(v_), exact_num(v_), C(v_),
                 [f"$\\dfrac{{1}}{{n(n+{a_})}} = \\dfrac{{1}}{{{a_}}}\\left(\\dfrac1n - \\dfrac{{1}}{{n+{a_}}}\\right)$", f"Telescopes to $\\dfrac{{1}}{{{a_}}}\\left(1 + \\cdots + \\dfrac{{1}}{{{a_}}}\\right) = {L(v_)}$"], marks=3)
    return Q("Find $\\displaystyle\\sum_{n=1}^{\\infty} \\dfrac{1}{(2n-1)(2n+1)}$.", "\\frac{1}{2}", exact_num(sp.Rational(1, 2)), "1/2", ["$\\dfrac{1}{(2n-1)(2n+1)} = \\tfrac12\\left(\\dfrac{1}{2n-1} - \\dfrac{1}{2n+1}\\right)$", "$= \\tfrac12$"], marks=3)


@gen(39, "Convergence tests")
def g_conv_test(r):
    S = [("\\sum \\frac{1}{n^2}", "converges", "p-series with $p = 2 > 1$."), ("\\sum \\frac{1}{n}", "diverges", "Harmonic series."), ("\\sum \\frac{1}{\\sqrt n}", "diverges", "p-series with $p = \\tfrac12 \\le 1$."),
         ("\\sum \\frac{(-1)^n}{n}", "converges", "Alternating series test (conditionally convergent)."), ("\\sum \\frac{n}{2^n}", "converges", "Ratio test: limit $\\tfrac12 < 1$."),
         ("\\sum \\frac{n!}{n^n}", "converges", "Ratio test: limit $1/e < 1$."), ("\\sum \\frac{2^n}{n^3}", "diverges", "Terms do not tend to zero."), ("\\sum \\frac{1}{n\\ln n}", "diverges", "Integral test: $\\ln\\ln n \\to \\infty$."),
         ("\\sum \\frac{1}{n(\\ln n)^2}", "converges", "Integral test."), ("\\sum \\sin\\frac{1}{n}", "diverges", "Limit comparison with $\\sum 1/n$."), ("\\sum \\frac{n^2 + 1}{n^4 + 3}", "converges", "Limit comparison with $\\sum 1/n^2$."),
         ("\\sum \\frac{n}{n + 1}", "diverges", "Terms tend to 1, not 0."), ("\\sum \\frac{(-1)^n}{\\sqrt n}", "converges", "Alternating series test."), ("\\sum \\frac{3^n}{n!}", "converges", "Ratio test: limit 0.")]
    s0, ans, why = r.choice(S)
    return Q(f"Does ${s0}$ (from $n = 2$) converge or diverge?", f"\\text{{{ans}}}", text(ans, ans[:-1] if ans.endswith("s") else ans, "convergent" if ans == "converges" else "divergent"), ans, [why, f"It {ans}."], marks=2)


@gen(39, "Radius of convergence")
def g_radius(r):
    kind = r.choice(["geo", "fact", "pow"])
    a_ = r.choice([2, 3, 4, 5, sp.Rational(1, 2)])
    if kind == "geo":
        term, R = f"\\dfrac{{x^n}}{{{L(a_)}^n}}", a_
    elif kind == "pow":
        k0 = r.randint(1, 3)
        term, R = f"\\dfrac{{{L(a_)}^n x^n}}{{n^{k0}}}", 1 / sp.Rational(a_)
    else:
        term, R = "\\dfrac{x^n}{n!}", sp.oo
    if R == sp.oo:
        return Q(f"Find the radius of convergence of $\\displaystyle\\sum {term}$.", "\\infty", text("infinity", "inf", "∞", "infinite"), "infinity", ["Ratio test: $\\left|\\dfrac{x}{n+1}\\right| \\to 0$ for every $x$.", "$R = \\infty$"], marks=2)
    return Q(f"Find the radius of convergence of $\\displaystyle\\sum_{{n\\ge1}} {term}$.", L(R), exact_num(R), C(R), ["Ratio test: $\\lim\\left|\\dfrac{a_{n+1}}{a_n}\\right| < 1$", f"$R = {L(R)}$"], marks=3)


@gen(39, "Partial sums")
def g_partial_sum(r):
    N = r.randint(3, 8)
    an = r.choice([1 / sp.factorial(n), sp.Rational(1, 1) / n ** 2, sp.Integer(1) / 2 ** n])
    v_ = sum(an.subs(n, k0) for k0 in range(1, N + 1))
    return Q(f"Find the partial sum $S_{{{N}}} = \\displaystyle\\sum_{{n=1}}^{{{N}}} {L(an)}$ as a fraction.", L(v_), exact_num(v_), C(v_), [f"Add the first {N} terms.", f"$= {L(v_)}$"], marks=2)


# ================================================================== 40 Continuity, differentiation and the MVT
@gen(40, "L'Hôpital's rule")
def g_lhopital(r):
    a_, b_ = r.randint(2, 5), r.randint(1, 5)
    f = r.choice([(sp.exp(a_ * x) - 1 - a_ * x) / x ** 2, (x - sp.sin(x)) / x ** 3, sp.log(1 + a_ * x) / sp.sin(b_ * x), (sp.tan(a_ * x) - a_ * x) / x ** 3, (x ** a_ - 1) / (x - 1)])
    pt = 1 if f.has(x - 1) else 0
    lim = sp.limit(f, x, pt)
    return Q(f"Find $\\displaystyle\\lim_{{x\\to {pt}}} {L(f)}$.", L(lim), exact_num(lim), C(lim), ["$\\tfrac00$ form: differentiate top and bottom (repeat if needed).", f"$= {L(lim)}$"], marks=3)


@gen(40, "The mean value theorem")
def g_mvt(r):
    a0, b0 = 0, r.randint(1, 4)
    f = r.choice([x ** 2, x ** 3, x ** 2 + 3 * x])
    slope = (f.subs(x, b0) - f.subs(x, a0)) / (b0 - a0)
    cs = [c0 for c0 in sp.solve(sp.diff(f, x) - slope, x) if c0.is_real and a0 < c0 < b0]
    c0 = cs[0]
    return Q(f"Find the value $c \\in ({a0}, {b0})$ given by the mean value theorem for $f(x) = {L(f)}$ on $[{a0}, {b0}]$.", L(c0), exact_num(c0), C(c0),
             [f"$f'(c) = \\dfrac{{f({b0}) - f({a0})}}{{{b0} - {a0}}} = {L(slope)}$", f"$c = {L(c0)}$"], marks=3)


@gen(40, "Continuity of piecewise functions")
def g_piecewise_k(r):
    a0, m_, c_ = r.randint(-3, 3), nz(r, -4, 4), r.randint(-5, 5)
    left = x ** 2 + c_
    kk = left.subs(x, a0) - m_ * a0
    return Q(f"$f(x) = {L(left)}$ for $x < {a0}$ and $f(x) = {L(m_ * x)} + k$ for $x \\ge {a0}$. Find $k$ so that $f$ is continuous.", str(kk), num(kk), str(kk),
             [f"Left limit at ${a0}$: ${left.subs(x, a0)}$", f"Right value: ${m_ * a0} + k$", f"$k = {kk}$"], marks=2)


@gen(40, "Taylor polynomials")
def g_taylor(r):
    a0 = r.choice([1, 2, 4, sp.pi / 2, 0])
    f = r.choice([sp.sqrt(x), sp.log(x), 1 / x, sp.exp(x), sp.sin(x)])
    if a0 == 0 and f in (sp.sqrt(x), sp.log(x), 1 / x):
        a0 = 1
    T2 = sum(sp.diff(f, x, k0).subs(x, a0) / sp.factorial(k0) * (x - a0) ** k0 for k0 in range(3))
    return Q(f"Find the degree-2 Taylor polynomial of $f(x) = {L(f)}$ about $x = {L(a0)}$.", L(T2), expr(T2), C(T2), ["$T_2 = f(a) + f'(a)(x - a) + \\tfrac12 f''(a)(x - a)^2$", f"$= {L(T2)}$"], marks=3)


@gen(40, "Derivatives from the definition")
def g_deriv_def(r):
    a0 = r.randint(1, 4)
    f = r.choice([1 / x, sp.sqrt(x), x ** 3])
    d = sp.diff(f, x).subs(x, a0)
    return Q(f"Use $f'(a) = \\displaystyle\\lim_{{h\\to0}}\\frac{{f(a + h) - f(a)}}{{h}}$ to find $f'({a0})$ for $f(x) = {L(f)}$.", L(d), exact_num(d), C(d),
             [f"$\\dfrac{{f({a0} + h) - f({a0})}}{{h}} = {L(sp.simplify((f.subs(x, a0 + h) - f.subs(x, a0)) / h))}$", f"Let $h \\to 0$: ${L(d)}$"], marks=3)


# ================================================================== 41 Integration techniques and applications
@gen(41, "Trigonometric substitution")
def g_trig_sub(r):
    a_ = r.randint(2, 5)
    kind = r.choice(["sqrt", "frac"])
    if kind == "sqrt":
        V = sp.integrate(sp.sqrt(a_ ** 2 - x ** 2), (x, 0, a_))
        return Q(f"Use $x = {a_}\\sin\\theta$ to evaluate $\\displaystyle\\int_0^{{{a_}}} \\sqrt{{{a_ * a_} - x^2}}\\,dx$.", L(V), exact_num(V), C(V), [f"$dx = {a_}\\cos\\theta\\,d\\theta$", f"${a_ * a_}\\displaystyle\\int_0^{{\\pi/2}}\\cos^2\\theta\\,d\\theta$", f"$= {L(V)}$"], marks=4)
    V = sp.integrate(1 / (x ** 2 + a_ ** 2) ** sp.Rational(3, 2), (x, 0, a_))
    return Q(f"Use $x = {a_}\\tan\\theta$ to evaluate $\\displaystyle\\int_0^{{{a_}}} \\frac{{dx}}{{(x^2 + {a_ * a_})^{{3/2}}}}$.", L(sp.radsimp(V)), exact_num(V), C(V), ["$dx = a\\sec^2\\theta\\,d\\theta$", "Integrand becomes $\\frac{1}{a^2}\\cos\\theta$", f"$= {L(sp.radsimp(V))}$"], marks=4)


@gen(41, "Arc length")
def g_arc_length(r):
    kind = r.choice(["line", "cosh", "pow"])
    if kind == "line":
        m_, b0 = r.randint(1, 5), r.randint(1, 6)
        V = sp.sqrt(1 + m_ * m_) * b0
        f = m_ * x
    elif kind == "cosh":
        b0 = r.choice([1, 2])
        V = sp.sinh(b0)
        f = sp.cosh(x)
    else:
        b0 = r.choice([1, 2, 3])
        f = sp.Rational(2, 3) * x ** sp.Rational(3, 2)
        V = sp.Rational(2, 3) * ((1 + b0) ** sp.Rational(3, 2) - 1)
    return Q(f"Find the arc length of $y = {L(f)}$ from $x = 0$ to $x = {b0}$.", L(V), exact_num(V), C(V), ["$s = \\displaystyle\\int \\sqrt{1 + (y')^2}\\,dx$", f"$= {L(V)}$"], marks=4)


@gen(41, "Simpson's rule")
def g_simpson(r):
    f = r.choice([sp.exp(-x ** 2), 1 / (1 + x ** 2), sp.sqrt(1 + x ** 3), sp.sin(x ** 2)])
    b0, N = r.choice([1, 2]), r.choice([2, 4])
    hh = b0 / N
    ys = [float(f.subs(x, i * hh)) for i in range(N + 1)]
    S = hh / 3 * (ys[0] + ys[-1] + 4 * sum(ys[1:-1:2]) + 2 * sum(ys[2:-1:2]))
    return Q(f"Use Simpson's rule with ${N}$ strips to estimate $\\displaystyle\\int_0^{{{b0}}} {L(f)}\\,dx$, to 4 d.p.", f"{S:.4f}", num(S, dpl=4), f"{S:.4f}",
             [f"$h = {fmt(hh)}$", "$\\dfrac h3[y_0 + 4(y_1 + y_3 + \\cdots) + 2(y_2 + \\cdots) + y_n]$", f"$\\approx {S:.4f}$"], marks=3)


@gen(41, "Partial fractions with an irreducible quadratic")
def g_pf_quad(r):
    a_, b_, c_ = nz(r, -4, 4), r.randint(-4, 4), r.randint(1, 4)
    e = sp.Integer(a_) / (x - 1) + (b_ * x + c_) / (x ** 2 + 1)
    num_ = sp.expand(sp.cancel(e * (x - 1) * (x ** 2 + 1)))
    return Q(f"Express $\\dfrac{{{L(num_)}}}{{(x - 1)(x^2 + 1)}}$ in partial fractions.", L(e), expr(e), C(e), ["$\\dfrac{A}{x-1} + \\dfrac{Bx + C}{x^2 + 1}$", f"$A = {a_}$, $B = {b_}$, $C = {c_}$"], marks=4)


@gen(41, "Integration by parts (definite)")
def g_parts_def(r):
    f = r.choice([x * sp.exp(x), x * sp.sin(x), x ** 2 * sp.exp(x), sp.log(x), x * sp.log(x), sp.exp(x) * sp.sin(x)])
    lo, hi = (1, sp.E) if f.has(sp.log) else (0, sp.pi if f.has(sp.sin) else 1)
    V = sp.simplify(sp.integrate(f, (x, lo, hi)))
    return Q(f"Evaluate $\\displaystyle\\int_{{{L(lo)}}}^{{{L(hi)}}} {L(f)}\\,dx$.", L(V), exact_num(V), C(V), ["Integrate by parts (twice if needed).", f"$= {L(V)}$"], marks=4)


@gen(41, "Convergence of improper integrals")
def g_improper_p(r):
    p_ = sp.nsimplify(r.choice([sp.Rational(1, 2), 2, 3, sp.Rational(3, 2), 4]))
    V = 1 / (p_ - 1) if p_ > 1 else None
    if V is None:
        return Q(f"Does $\\displaystyle\\int_1^\\infty \\frac{{dx}}{{x^{{{L(p_)}}}}}$ converge? If so give its value; otherwise type diverges.", "\\text{diverges}", text("diverges", "divergent", "infinity", "does not converge"), "diverges", ["$p \\le 1$: diverges."], marks=2)
    return Q(f"Does $\\displaystyle\\int_1^\\infty \\frac{{dx}}{{x^{{{L(p_)}}}}}$ converge? If so give its value; otherwise type diverges.", L(V), exact_num(V), C(V), [f"$p = {L(p_)} > 1$", f"$= \\dfrac{{1}}{{p - 1}} = {L(V)}$"], marks=2)


# ================================================================== 42 Linear algebra: systems and vector spaces
def _rank_mat(r):
    m_, n_ = 3, r.choice([3, 4])
    rk = r.randint(1, 3)
    B = sp.Matrix(m_, rk, lambda i, j: r.randint(-3, 3))
    Cm = sp.Matrix(rk, n_, lambda i, j: r.randint(-3, 3))
    return B * Cm


@gen(42, "Rank")
def g_rank(r):
    A = _rank_mat(r)
    if A.is_zero_matrix:
        return None
    rk = A.rank()
    return Q(f"Find the rank of ${L(A)}$.", str(rk), num(rk), str(rk), ["Row reduce and count the non-zero rows.", f"rank $= {rk}$"], marks=2)


@gen(42, "Nullity and rank-nullity")
def g_nullity(r):
    A = _rank_mat(r)
    if A.is_zero_matrix:
        return None
    nl = A.shape[1] - A.rank()
    return Q(f"Find the dimension of the null space of ${L(A)}$.", str(nl), num(nl), str(nl), [f"rank $= {A.rank()}$", f"Rank–nullity: nullity $= {A.shape[1]} - {A.rank()} = {nl}$"], marks=2)


@gen(42, "Linear independence")
def g_lin_indep(r):
    vs = [sp.Matrix([r.randint(-3, 3) for _ in range(3)]) for _ in range(2)]
    if r.random() < 0.5:
        vs.append(r.randint(-2, 2) * vs[0] + r.randint(-2, 2) * vs[1])
    else:
        vs.append(sp.Matrix([r.randint(-3, 3) for _ in range(3)]))
    M = sp.Matrix.hstack(*vs)
    ind = M.det() != 0
    ans = "independent" if ind else "dependent"
    return Q(f"Are ${vt(vs[0])}$, ${vt(vs[1])}$, ${vt(vs[2])}$ linearly independent or dependent?", f"\\text{{{ans}}}", text(ans, "linearly " + ans), ans, [f"$\\det = {M.det()}$", f"{'Non-zero' if ind else 'Zero'}, so linearly {ans}."], marks=2)


@gen(42, "Coordinates in a basis")
def g_coords(r):
    B = sp.Matrix(2, 2, lambda i, j: r.randint(-3, 3))
    if B.det() == 0:
        return None
    c0 = sp.Matrix([r.randint(-3, 3), r.randint(-3, 3)])
    v0 = B * c0
    return Q(f"Find the coordinates of ${vt(v0)}$ with respect to the basis $\\left\\{{{vt(B[:, 0])}, {vt(B[:, 1])}\\right\\}}$.", f"({c0[0]}, {c0[1]})", tup(list(c0)), f"({c0[0]}, {c0[1]})", ["Solve $a\\mathbf b_1 + b\\mathbf b_2 = \\mathbf v$.", f"$({c0[0]}, {c0[1]})$"], marks=2)


@gen(42, "Determinant of a 3×3 matrix")
def g_det3(r):
    A = sp.Matrix(3, 3, lambda i, j: r.randint(-4, 4))
    d = A.det()
    return Q(f"Find $\\det {L(A)}$.", str(d), num(d), str(d), ["Cofactor expansion along a row with zeros if possible.", f"$= {d}$"], marks=3)


# ================================================================== 43 Eigenvalues and diagonalisation
def _diag_mat(r, n_=2):
    while True:
        P = sp.Matrix(n_, n_, lambda i, j: r.randint(-2, 2))
        if P.det() in (1, -1):
            break
    ev = r.sample(range(-4, 6), n_)
    return P * sp.diag(*ev) * P.inv(), ev, P


@gen(43, "Eigenvalues")
def g_eigvals(r):
    A, ev, P = _diag_mat(r, r.choice([2, 2, 3]))
    return Q(f"Find the eigenvalues of ${L(A)}$.", ", ".join(map(str, sorted(ev))), sset(ev), ", ".join(map(str, ev)), [f"$\\det(\\mathbf A - \\lambda\\mathbf I) = {L(sp.factor((A - lam * sp.eye(A.shape[0])).det()))} = 0$", f"$\\lambda = {', '.join(map(str, sorted(ev)))}$"], marks=3)


@gen(43, "Eigenvectors")
def g_eigvec(r):
    A, ev, P = _diag_mat(r)
    i = r.randint(0, 1)
    vec = P[:, i]
    return Q(f"Find an eigenvector of ${L(A)}$ for the eigenvalue $\\lambda = {ev[i]}$. (Any non-zero multiple is fine.)", vt(vec), direc(list(vec)), f"({vec[0]}, {vec[1]})", [f"Solve $(\\mathbf A - {ev[i]}\\mathbf I)\\mathbf v = \\mathbf 0$", f"$\\mathbf v = {vt(vec)}$"], marks=3)


@gen(43, "Characteristic polynomial")
def g_charpoly(r):
    A = sp.Matrix(2, 2, lambda i, j: r.randint(-5, 5))
    cp = sp.expand((A - lam * sp.eye(2)).det())
    return Q(f"Find the characteristic polynomial $\\det(\\mathbf A - \\lambda\\mathbf I)$ of $\\mathbf A = {L(A)}$, in terms of $\\lambda$.", L(cp), expr(cp), C(cp), [f"$\\lambda^2 - (\\text{{tr}}\\,\\mathbf A)\\lambda + \\det\\mathbf A$, with tr $= {A.trace()}$ and det $= {A.det()}$", f"$= {L(cp)}$"], marks=2)


@gen(43, "Powers by diagonalisation")
def g_mat_power(r):
    A, ev, P = _diag_mat(r)
    N = r.randint(3, 8)
    An = (P * sp.diag(*[e_ ** N for e_ in ev]) * P.inv())
    i, j = r.randint(0, 1), r.randint(0, 1)
    v_ = An[i, j]
    return Q(f"$\\mathbf A = {L(A)}$. Use diagonalisation to find the $({i + 1}, {j + 1})$ entry of $\\mathbf A^{{{N}}}$.", str(v_), num(v_), str(v_),
             [f"$\\mathbf A = \\mathbf P\\mathbf D\\mathbf P^{{-1}}$ with $\\mathbf D = \\mathrm{{diag}}({ev[0]}, {ev[1]})$", f"$\\mathbf A^{{{N}}} = \\mathbf P\\mathbf D^{{{N}}}\\mathbf P^{{-1}} = {L(An)}$", f"Entry $= {v_}$"], marks=4)


@gen(43, "Trace and determinant from eigenvalues")
def g_trace_det(r):
    ev = [r.randint(-5, 6) for _ in range(3)]
    kind = r.choice(["trace", "det"])
    v_ = sum(ev) if kind == "trace" else ev[0] * ev[1] * ev[2]
    return Q(f"A $3\\times3$ matrix has eigenvalues ${ev[0]}, {ev[1]}, {ev[2]}$. Find its {'trace' if kind == 'trace' else 'determinant'}.", str(v_), num(v_), str(v_), [f"{'Trace = sum' if kind == 'trace' else 'Determinant = product'} of the eigenvalues", f"$= {v_}$"], marks=1)


# ================================================================== 44 Ordinary differential equations
@gen(44, "First-order linear ODEs")
def g_ode_linear(r):
    p_, q2, Y0 = r.choice([1, 2, -1, sp.Rational(1, 1) / x]), r.randint(1, 5), r.randint(0, 4)
    yy = sp.Function("y")
    if p_ == 1 / x:
        sol = sp.dsolve(sp.Eq(yy(x).diff(x) + yy(x) / x, q2 * x), yy(x), ics={yy(1): Y0}).rhs
        return Q(f"Solve $y' + \\dfrac{{y}}{{x}} = {q2}x$ for $x > 0$ with $y(1) = {Y0}$.", f"y = {L(sp.simplify(sol))}", expr(sol), C(sol), ["Integrating factor $x$", "$(xy)' = " + str(q2) + "x^2$", f"$y = {L(sp.simplify(sol))}$"], marks=4)
    sol = sp.dsolve(sp.Eq(yy(x).diff(x) + p_ * yy(x), q2 * x), yy(x), ics={yy(0): Y0}).rhs
    return Q(f"Solve $y' {sgn(p_)}y = {q2}x$ with $y(0) = {Y0}$.".replace(" + 1y", " + y").replace(" - 1y", " - y"), f"y = {L(sp.expand(sol))}", expr(sol), C(sol), [f"Integrating factor $e^{{{p_}x}}$", f"$y = {L(sp.expand(sol))}$"], marks=5)


@gen(44, "Euler's method")
def g_euler(r):
    f = r.choice([x + y, x * y, x ** 2 - y, y - x, x + 2 * y])
    h0, Y0, N = r.choice([0.1, 0.2, 0.5]), r.randint(1, 3), r.choice([2, 3])
    xv, yv = 0.0, float(Y0)
    for _ in range(N):
        yv += h0 * float(f.subs({x: xv, y: yv}))
        xv += h0
    return Q(f"Use Euler's method with step $h = {h0}$ to estimate $y({fmt(N * h0)})$ for $y' = {L(f)}$, $y(0) = {Y0}$. Give 4 d.p.", f"{yv:.4f}", num(yv, dpl=4), f"{yv:.4f}", ["$y_{n+1} = y_n + h f(x_n, y_n)$", f"After {N} steps: ${yv:.4f}$"], marks=3)


@gen(44, "Second-order linear ODEs")
def g_ode2(r):
    m1, m2 = r.sample(range(-3, 4), 2)
    b_, c_ = -(m1 + m2), m1 * m2
    k0 = r.randint(1, 9)
    pi = sp.Rational(k0, c_) if c_ != 0 else None
    if pi is None:
        return None
    gsol = f"y = Ae^{{{m1}x}} + Be^{{{m2}x}} + {L(pi)}"
    return Q(f"Find the particular solution of $y'' {sgn(b_)}y' {sgn(c_)}y = {k0}$ that is constant.".replace(" + 1y", " + y").replace(" - 1y", " - y").replace(" + 0y'", ""), f"y = {L(pi)}", expr(pi), C(pi), [f"Try $y = k$: ${c_}k = {k0}$", f"General solution ${gsol}$"], marks=2)


@gen(44, "Exponential models")
def g_newton_cool(r):
    Ta, T0, T1, t1 = r.randint(15, 25), r.randint(70, 100), 0, r.randint(5, 20)
    T1 = r.randint(Ta + 10, T0 - 5)
    kk = -math.log((T1 - Ta) / (T0 - Ta)) / t1
    Tt = r.randint(Ta + 3, T1 - 2)
    tt = -math.log((Tt - Ta) / (T0 - Ta)) / kk
    return Q(f"By Newton's law of cooling, $\\dfrac{{dT}}{{dt}} = -k(T - {Ta})$. A drink cools from ${T0}$°C to ${T1}$°C in ${t1}$ minutes. How long from the start until it reaches ${Tt}$°C? (3 s.f.)", fmt(tt), num(tt), fmt(tt),
             [f"$T = {Ta} + {T0 - Ta}e^{{-kt}}$", f"$k = {fmt(kk, 4)}$", f"$t = {fmt(tt)}$ min"], marks=4)


# ================================================================== 45 Probability and random variables
@gen(45, "Discrete expectation and variance")
def g_discrete_ev(r):
    xs = sorted(r.sample(range(-3, 8), 4))
    ws = [r.randint(1, 6) for _ in xs]
    tot = sum(ws)
    ps = [sp.Rational(w_, tot) for w_ in ws]
    E = sum(p0 * x0 for p0, x0 in zip(ps, xs))
    V = sum(p0 * x0 * x0 for p0, x0 in zip(ps, xs)) - E ** 2
    kind = r.choice(["E", "V"])
    v_ = E if kind == "E" else V
    table = ", ".join(f"$P(X = {x0}) = {L(p0)}$" for x0, p0 in zip(xs, ps))
    return Q(f"{table}. Find $\\mathrm{{{'E' if kind == 'E' else 'Var'}}}(X)$.", L(v_), exact_num(v_), C(v_), [f"$E(X) = \\sum xP(X = x) = {L(E)}$", *([f"$E(X^2) = {L(E ** 2 + V)}$", "$\\mathrm{Var}(X) = E(X^2) - E(X)^2$"] if kind == "V" else []), f"$= {L(v_)}$"], marks=2 if kind == "E" else 3)


@gen(45, "Poisson probabilities")
def g_poisson(r):
    lm, k0 = r.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6]), r.randint(0, 6)
    kind = r.choice(["eq", "le"])
    v_ = SS.poisson.pmf(k0, lm) if kind == "eq" else SS.poisson.cdf(k0, lm)
    return Q(f"$X \\sim \\mathrm{{Po}}({lm})$. Find $P(X {'=' if kind == 'eq' else '\\le'} {k0})$ to 4 d.p.", f"{v_:.4f}", num(v_, dpl=4, tol=0.0003 / max(v_, 1e-9)), f"{v_:.4f}",
             [f"$P(X = k) = \\dfrac{{e^{{-\\lambda}}\\lambda^k}}{{k!}}$", f"$= {v_:.4f}$"], marks=2)


@gen(45, "Continuous random variables")
def g_pdf_k(r):
    kind = r.choice(["k", "E", "median"])
    b0 = r.choice([1, 2, 3, 4])
    f0 = r.choice([x, x ** 2, b0 - x, x * (b0 - x)])
    kk = 1 / sp.integrate(f0, (x, 0, b0))
    if kind == "k":
        return Q(f"$X$ has pdf $f(x) = k{L(f0) if f0 == x or f0 == x ** 2 else '(' + L(f0) + ')'}$ for $0 \\le x \\le {b0}$. Find $k$.", L(kk), exact_num(kk), C(kk), ["$\\displaystyle\\int f(x)\\,dx = 1$", f"$k = {L(kk)}$"], marks=2)
    if kind == "E":
        E = sp.integrate(x * kk * f0, (x, 0, b0))
        return Q(f"$X$ has pdf $f(x) = {L(kk * f0)}$ for $0 \\le x \\le {b0}$. Find $E(X)$.", L(E), exact_num(E), C(E), ["$E(X) = \\displaystyle\\int x f(x)\\,dx$", f"$= {L(E)}$"], marks=2)
    F = sp.integrate(kk * f0, (x, 0, x))
    meds = [m0 for m0 in sp.solve(F - sp.Rational(1, 2), x) if m0.is_real and 0 <= m0 <= b0]
    if not meds:
        return None
    return Q(f"$X$ has pdf $f(x) = {L(kk * f0)}$ for $0 \\le x \\le {b0}$. Find the median.", L(meds[0]), exact_num(meds[0]), C(meds[0]), [f"$F(m) = {L(F.subs(x, sp.Symbol('m')))} = \\tfrac12$", f"$m = {L(meds[0])}$"], marks=3)


@gen(45, "Exponential distribution")
def g_exponential(r):
    lm, a0 = r.choice([0.5, 1, 2, 0.2, 0.25, 3]), r.choice([0.5, 1, 2, 3, 4])
    kind = r.choice([">", "<"])
    v_ = math.exp(-lm * a0) if kind == ">" else 1 - math.exp(-lm * a0)
    return Q(f"$T \\sim \\mathrm{{Exp}}({lm})$. Find $P(T {kind} {a0})$ to 4 d.p.", f"{v_:.4f}", num(v_, dpl=4), f"{v_:.4f}", [f"$P(T > t) = e^{{-\\lambda t}}$", f"$= {v_:.4f}$"], marks=2)


@gen(45, "Counting and probability")
def g_combinatorics(r):
    N, K, Rr = r.randint(8, 15), 0, 0
    Rr = r.randint(3, N - 3)
    K = r.randint(2, min(5, N - 1))
    j = r.randint(1, min(K, Rr))
    v_ = sp.Rational(sp.binomial(Rr, j) * sp.binomial(N - Rr, K - j), sp.binomial(N, K))
    return Q(f"From ${N}$ students, ${Rr}$ of whom are in year 1, a committee of ${K}$ is chosen at random. Find the probability that exactly ${j}$ are in year 1.", L(v_), exact_num(v_), C(v_),
             [f"$\\dfrac{{\\binom{{{Rr}}}{{{j}}}\\binom{{{N - Rr}}}{{{K - j}}}}}{{\\binom{{{N}}}{{{K}}}}}$", f"$= {L(v_)}$"], marks=3)


# ================================================================== 46 Groups
@gen(46, "Order of an element in Zn")
def g_order_zn(r):
    n_ = r.randint(6, 40)
    a_ = r.randint(1, n_ - 1)
    o = n_ // math.gcd(a_, n_)
    return Q(f"Find the order of ${a_}$ in the group $(\\mathbb Z_{{{n_}}}, +)$.", str(o), num(o), str(o), [f"Order $= \\dfrac{{n}}{{\\gcd(a, n)}} = \\dfrac{{{n_}}}{{{math.gcd(a_, n_)}}}$", f"$= {o}$"], marks=2)


@gen(46, "Order of a permutation")
def g_perm_order(r):
    n_ = r.randint(5, 9)
    perm = list(range(1, n_ + 1))
    r.shuffle(perm)
    seen, cycles = set(), []
    for i in range(1, n_ + 1):
        if i not in seen:
            c0, j = [], i
            while j not in seen:
                seen.add(j)
                c0.append(j)
                j = perm[j - 1]
            cycles.append(c0)
    o = math.lcm(*[len(c0) for c0 in cycles])
    row = " & ".join(map(str, perm))
    return Q(f"Find the order of the permutation $\\begin{{pmatrix}} {' & '.join(map(str, range(1, n_ + 1)))} \\\\ {row} \\end{{pmatrix}}$.", str(o), num(o), str(o),
             [f"Cycles: {' '.join('(' + ' '.join(map(str, c0)) + ')' for c0 in cycles if len(c0) > 1) or 'identity'}", f"Order = lcm of cycle lengths $= {o}$"], marks=2)


@gen(46, "Sign of a permutation")
def g_perm_sign(r):
    n_ = r.randint(4, 8)
    perm = list(range(1, n_ + 1))
    r.shuffle(perm)
    inv_ = sum(1 for i in range(n_) for j in range(i + 1, n_) if perm[i] > perm[j])
    sg = 1 if inv_ % 2 == 0 else -1
    return Q(f"Find the sign ($+1$ or $-1$) of the permutation sending $1, \\ldots, {n_}$ to ${', '.join(map(str, perm))}$.", str(sg), num(sg), str(sg), [f"Number of inversions $= {inv_}$", f"sign $= (-1)^{{{inv_}}} = {sg}$"], marks=2)


@gen(46, "Lagrange's theorem")
def g_lagrange(r):
    n_ = r.choice([6, 8, 10, 12, 15, 16, 18, 20, 24, 30])
    divs = sp.divisors(n_)
    return Q(f"List every possible order of a subgroup of a group of order ${n_}$.", ", ".join(map(str, divs)), sset(divs), ", ".join(map(str, divs)), ["Lagrange: the order of a subgroup divides the order of the group.", f"Divisors of ${n_}$: {', '.join(map(str, divs))}"], marks=2)


@gen(46, "Generators of cyclic groups")
def g_generators(r):
    n_ = r.randint(5, 40)
    v_ = sp.totient(n_)
    return Q(f"How many elements generate the cyclic group $\\mathbb Z_{{{n_}}}$?", str(v_), num(v_), str(v_), ["$a$ generates iff $\\gcd(a, n) = 1$", f"$\\varphi({n_}) = {v_}$"], marks=2)


@gen(46, "Group tables")
def g_group_units(r):
    n_ = r.choice([5, 7, 8, 9, 10, 12, 15])
    a_ = r.choice([a0 for a0 in range(2, n_) if math.gcd(a0, n_) == 1])
    o = next(k0 for k0 in range(1, n_ + 1) if pow(a_, k0, n_) == 1)
    return Q(f"Find the order of ${a_}$ in the multiplicative group $U({n_}) = (\\mathbb Z_{{{n_}}}^\\times, \\times)$.", str(o), num(o), str(o), [f"Powers of ${a_}$ mod ${n_}$: " + ", ".join(str(pow(a_, k0, n_)) for k0 in range(1, o + 1)), f"Order $= {o}$"], marks=2)
