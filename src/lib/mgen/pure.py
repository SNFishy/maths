"""A-level Pure (OCR H240) generators: chapters 1-19."""
import math
import sympy as sp
from .core import *


def deg(v):
    return f"{fmt(v, 4) if abs(v) >= 100 else fmt(v, 3)}°"


# ================================================================== 1 Proof
@gen(1, "Counterexamples")
def g_counter_prime(r):
    while True:
        b, c_ = r.randint(-3, 5), r.choice([5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41])
        vals = [nn * nn + b * nn + c_ for nn in range(1, 60)]
        first = next((i + 1 for i, v_ in enumerate(vals) if not sp.isprime(v_)), None)
        if first and first >= 3:
            break
    f = sp.expand(n ** 2 + b * n + c_)
    v_ = first ** 2 + b * first + c_
    fac = sp.factorint(v_)
    return Q(f"A student claims that ${L(f)}$ is prime for every positive integer $n$. Find the smallest positive integer $n$ that is a counterexample.",
             str(first), num(first), str(first),
             [f"Try $n = 1, 2, 3, \\ldots$ in turn.", f"$n = {first}$: ${L(f)} = {v_} = {' \\times '.join(f'{p_}^{{{e}}}' if e > 1 else str(p_) for p_, e in fac.items())}$, which is not prime.",
              f"So $n = {first}$ is the smallest counterexample."], marks=2)


@gen(1, "Proof by exhaustion")
def g_divides_all(r):
    kind = r.choice([(n ** 3 - n, 6), (n ** 5 - n, 30), (n * (n + 1) * (n + 2), 6), (n ** 2 * (n ** 2 - 1), 12), (n * (n + 1), 2), (n ** 3 + 2 * n, 3)])
    f, d = kind
    return Q(f"Find the largest integer that divides ${L(sp.factor(f))}$ for every integer $n$.", str(d), num(d), str(d),
             [f"Try values: $n=2$ gives ${f.subs(n, 2)}$, $n=3$ gives ${f.subs(n, 3)}$, $n=4$ gives ${f.subs(n, 4)}$.",
              f"The highest common factor of these is ${sp.gcd_list([f.subs(n, i) for i in range(2, 8)])}$.",
              f"Proof: among consecutive integers there is always a multiple of each prime factor of ${d}$, so ${d}$ always divides it."], marks=3)


@gen(1, "Sums of odd and even numbers")
def g_sum_odd(r):
    N = r.randint(8, 60)
    kind = r.choice(["odd", "even"])
    tot = N * N if kind == "odd" else N * (N + 1)
    return Q(f"Find the sum of the first ${N}$ positive {kind} numbers.", str(tot), num(tot), str(tot),
             [f"The first $n$ {kind} numbers sum to ${'n^2' if kind == 'odd' else 'n(n+1)'}$.", f"$= {N}^2$" if kind == "odd" else f"$= {N}\\times{N + 1}$", f"$= {tot}$"], marks=2)


@gen(1, "Logical connectives")
def g_implies(r):
    pairs = [("$x = 3$", "$x^2 = 9$", "⇒"), ("$x^2 = 9$", "$x = 3$", "⇐"), ("$x > 2$", "$x > 1$", "⇒"), ("$x > 1$", "$x > 2$", "⇐"),
             ("$n$ is even", "$n^2$ is even", "⇔"), ("$x^3 = 8$", "$x = 2$", "⇔"), ("$ab = 0$", "$a = 0$ or $b = 0$", "⇔"),
             ("$x = -2$", "$|x| = 2$", "⇒"), ("$\\sqrt{x} = 4$", "$x = 16$", "⇔"), ("$n$ is a multiple of 6", "$n$ is a multiple of 3", "⇒"),
             ("$n$ is prime", "$n$ is odd", "neither"), ("$x^2 > 4$", "$x > 2$", "⇐")]
    A, B, ans = r.choice(pairs)
    ex = {"⇒": "The left statement implies the right one, but not the other way round.", "⇐": "The right statement implies the left one, but not the other way round.",
          "⇔": "Each statement implies the other.", "neither": "Neither implies the other: 2 is prime and even, and 9 is odd but not prime."}[ans]
    it = mcq(f"Which symbol goes in the gap? {A} ☐ {B}", ans, [o for o in ["⇒", "⇐", "⇔", "neither"] if o != ans], ex, r)
    it["kind"] = "mcq"
    return it


@gen(1, "Remainders and parity")
def g_square_mod(r):
    m_ = r.choice([3, 4, 5, 8])
    form = r.choice(["odd", "any"])
    vals = sorted({(i * i) % m_ for i in (range(1, 50, 2) if form == "odd" else range(0, 50))})
    txt = "an odd integer" if form == "odd" else "any integer"
    return Q(f"List every possible remainder when the square of {txt} is divided by ${m_}$.", ", ".join(map(str, vals)), sset(vals), ", ".join(map(str, vals)),
             [f"Write the integer as one of the {m_ if form == 'any' else 'odd'} cases modulo ${m_}$ and square it.",
              f"The squares leave remainders ${', '.join(map(str, vals))}$ only."], marks=2)


# ================================================================== 2 Indices and surds
@gen(2, "Laws of indices")
def g_index_simplify(r):
    p1, p2, p3 = r.randint(2, 9), r.randint(2, 9), r.randint(1, 8)
    c1, c2 = r.randint(2, 6), r.randint(2, 6)
    e = sp.Integer(c1) * x ** p1 * sp.Integer(c2) * x ** p2 / (sp.Integer(c1) * x ** p3)
    ee = sp.simplify(e)
    return Q(f"Simplify $\\dfrac{{{c1}x^{{{p1}}} \\times {c2}x^{{{p2}}}}}{{{c1}x^{{{p3}}}}}$.", L(ee), expr(ee), C(ee),
             [f"Multiply: add powers, $x^{{{p1}+{p2}}} = x^{{{p1 + p2}}}$.", f"Divide: subtract powers, $x^{{{p1 + p2}-{p3}}}$.", f"$= {L(ee)}$"], marks=2)


@gen(2, "Fractional and negative indices")
def g_frac_index(r):
    base = r.choice([4, 8, 9, 16, 25, 27, 32, 36, 49, 64, 81, 100, 125, 216, 243])
    roots = [d for d in (2, 3, 4, 5) if round(base ** (1 / d)) ** d == base]
    d = r.choice(roots)
    nume = r.choice([1, 2, 3]) * r.choice([1, -1])
    val = sp.Integer(base) ** sp.Rational(nume, d)
    rt = round(base ** (1 / d))
    return Q(f"Evaluate ${base}^{{{L(sp.Rational(nume, d))}}}$ exactly.", L(val), exact_num(val), C(val),
             [f"$\\sqrt[{d}]{{{base}}} = {rt}$" if d > 2 else f"$\\sqrt{{{base}}} = {rt}$", f"Raise to the power ${abs(nume)}$: ${rt}^{{{abs(nume)}}} = {rt ** abs(nume)}$.",
              *(["A negative index means the reciprocal."] if nume < 0 else []), f"$= {L(val)}$"], marks=2)


@gen(2, "Simplifying surds")
def g_surd_simplify(r):
    sq, rest = r.choice([4, 9, 16, 25, 36, 49]), r.choice([2, 3, 5, 6, 7, 10])
    a1, a2 = r.randint(1, 4), r.randint(1, 4)
    s1, s2 = sq * rest, r.choice([4, 9, 16]) * rest
    val = a1 * sp.sqrt(s1) + a2 * sp.sqrt(s2)
    return Q(f"Simplify ${a1 if a1 > 1 else ''}\\sqrt{{{s1}}} + {a2 if a2 > 1 else ''}\\sqrt{{{s2}}}$, giving your answer in the form $k\\sqrt{{{rest}}}$.", L(val), exact_num(val), C(val),
             [f"$\\sqrt{{{s1}}} = \\sqrt{{{sq}}}\\sqrt{{{rest}}} = {int(math.isqrt(sq))}\\sqrt{{{rest}}}$", f"$\\sqrt{{{s2}}} = {int(math.isqrt(s2 // rest))}\\sqrt{{{rest}}}$", f"$= {L(val)}$"], marks=2)


@gen(2, "Rationalising the denominator")
def g_rationalise(r):
    a_, b_, c2 = r.randint(1, 9), r.randint(1, 5), r.choice([2, 3, 5, 6, 7])
    sg = r.choice([1, -1])
    if b_ * b_ == c2:
        return None
    den = b_ + sg * sp.sqrt(c2)
    val = sp.radsimp(a_ / den)
    conj = f"{b_} {'-' if sg > 0 else '+'} \\sqrt{{{c2}}}"
    return Q(f"Rationalise the denominator of $\\dfrac{{{a_}}}{{{b_} {'+' if sg > 0 else '-'} \\sqrt{{{c2}}}}}$. Simplify fully.", L(val), exact_num(val), C(val),
             [f"Multiply top and bottom by ${conj}$.", f"Denominator: ${b_}^2 - {c2} = {b_ * b_ - c2}$.", f"$= {L(val)}$"], marks=3)


@gen(2, "Exponential equations")
def g_index_eq(r):
    base = r.choice([2, 3, 5])
    p1, p2 = r.randint(2, 4), r.randint(1, 3)
    a1, b1, b2 = r.randint(1, 4), r.randint(-4, 4), r.randint(-4, 4)
    # base^(a1 x + b1) = (base^p1)^(x + b2)
    sol = sp.solve(sp.Eq(a1 * x + b1, p1 * (x + b2)), x)
    if not sol:
        return None
    X0 = sol[0]
    return Q(f"Solve ${base}^{{{L(a1 * x + b1)}}} = {base ** p1}^{{{L(x + b2)}}}$.", L(X0), exact_num(X0), C(X0),
             [f"Write ${base ** p1} = {base}^{{{p1}}}$, so the right side is ${base}^{{{L(sp.expand(p1 * (x + b2)))}}}$.", f"Equate powers: ${L(a1 * x + b1)} = {L(sp.expand(p1 * (x + b2)))}$.", f"$x = {L(X0)}$"], marks=3)


@gen(2, "Expanding brackets with surds")
def g_surd_expand(r):
    a_, b_, c_, d_, s_ = r.randint(1, 5), r.randint(1, 4), r.randint(1, 5), r.randint(1, 4), r.choice([2, 3, 5, 7])
    e = sp.expand((a_ + b_ * sp.sqrt(s_)) * (c_ - d_ * sp.sqrt(s_)))
    return Q(f"Expand and simplify $({a_} + {b_ if b_ > 1 else ''}\\sqrt{{{s_}}})({c_} - {d_ if d_ > 1 else ''}\\sqrt{{{s_}}})$.", L(e), exact_num(e), C(e),
             [f"Multiply out four terms; $\\sqrt{{{s_}}}\\times\\sqrt{{{s_}}} = {s_}$.", f"$= {L(e)}$"], marks=2)


# ================================================================== 3 Quadratics
@gen(3, "Solving by factorising")
def g_quad_factor(r):
    p1, p2 = nz(r, -9, 9), nz(r, -9, 9)
    a_ = r.choice([1, 1, 1, 2, 3])
    q1 = r.choice([1, a_]) if a_ > 1 else 1
    f = sp.expand((q1 * x - p1) * ((a_ // q1) * x - p2))
    roots = sorted(set(sp.solve(f, x)))
    return Q(f"Solve ${L(f)} = 0$.", " \\text{ or } ".join(f"x = {L(rt)}" for rt in roots), sset([exact_num(rt) for rt in roots]), " or ".join(C(rt) for rt in roots),
             [f"Factorise: ${L(sp.factor(f))} = 0$", f"$x = {' \\text{ or } x = '.join(L(rt) for rt in roots)}$"], marks=2)


@gen(3, "Completing the square")
def g_complete_square(r):
    a_ = r.choice([1, 1, 2, 3, -1])
    p0, q0 = nz(r, -6, 6), r.randint(-12, 12)
    f = sp.expand(a_ * (x + p0) ** 2 + q0)
    form = "(x + p)^2 + q" if a_ == 1 else "a(x + p)^2 + q"
    ans = f"{'' if a_ == 1 else '-' if a_ == -1 else a_}{L((x + p0) ** 2)} {'+' if q0 >= 0 else '-'} {abs(q0)}"
    return Q(f"Write ${L(f)}$ in the form ${form}$. Hence state the coordinates of the turning point of $y = {L(f)}$.", f"{ans};\\ ({-p0}, {q0})", tup([-p0, q0]), f"({-p0}, {q0})",
             [f"{'Take out the factor ' + str(a_) + ': ' if a_ != 1 else ''}half the coefficient of $x$ is ${p0}$.", f"${L(f)} = {ans}$",
              f"The turning point is $({-p0}, {q0})$."], marks=3, ms=[f"${L(f)} = {ans}$ ✓", f"$p = {p0}$ and $q = {q0}$ ✓", f"Turning point $({-p0}, {q0})$ ✓"])


@gen(3, "The discriminant")
def g_discriminant_k(r):
    a_, c_ = r.choice([1, 2, 3, 4]), r.choice([1, 2, 3, 4, 9])
    kind = r.choice(["equal", "no", "two"])
    # a x^2 + k x + c = 0: b^2 - 4ac  (k^2 - 4ac)
    crit = 4 * a_ * c_
    rt = sp.sqrt(crit)
    if kind == "equal":
        return Q(f"The equation ${a_ if a_ > 1 else ''}x^2 + kx + {c_} = 0$ has equal roots. Find the possible values of $k$.", f"k = \\pm {L(rt)}", sset([exact_num(rt), exact_num(-rt)]), f"{C(rt)}, -{C(rt)}",
                 ["Equal roots: $b^2 - 4ac = 0$.", f"$k^2 - 4({a_})({c_}) = 0$, so $k^2 = {crit}$", f"$k = \\pm {L(rt)}$"], marks=3)
    e = f"x > -{C(rt)} and x < {C(rt)}" if kind == "no" else f"x < -{C(rt)} or x > {C(rt)}"
    ans = f"-{L(rt)} < k < {L(rt)}" if kind == "no" else f"k < -{L(rt)} \\text{{ or }} k > {L(rt)}"
    return Q(f"Find the set of values of $k$ for which ${a_ if a_ > 1 else ''}x^2 + kx + {c_} = 0$ has {'no real roots' if kind == 'no' else 'two distinct real roots'}. (Use $x$ for $k$ when you type the answer, e.g. -2 < x < 2.)",
             ans, ineq(e, [float(rt), -float(rt)]), e.replace(" and ", " and "),
             [f"{'No real roots: $b^2 - 4ac < 0$' if kind == 'no' else 'Two real roots: $b^2 - 4ac > 0$'}.", f"$k^2 {'<' if kind == 'no' else '>'} {crit}$", f"${ans}$"], marks=3)


@gen(3, "The quadratic formula")
def g_quad_formula(r):
    while True:
        a_, b_, c_ = r.choice([1, 2, 3]), r.randint(-9, 9), r.randint(-9, 9)
        D = b_ * b_ - 4 * a_ * c_
        if D > 0 and not sp.sqrt(D).is_integer:
            break
    roots = sp.solve(a_ * x ** 2 + b_ * x + c_, x)
    f = a_ * x ** 2 + b_ * x + c_
    return Q(f"Solve ${L(f)} = 0$, giving your answers in exact (surd) form.", " \\text{ or } ".join(f"x = {L(rt)}" for rt in roots), sset([exact_num(rt) for rt in roots]), ", ".join(C(rt) for rt in roots),
             [f"$x = \\dfrac{{-b \\pm \\sqrt{{b^2 - 4ac}}}}{{2a}}$ with $a = {a_}, b = {b_}, c = {c_}$.", f"$b^2 - 4ac = {D}$", f"$x = \\dfrac{{{-b_} \\pm \\sqrt{{{D}}}}}{{{2 * a_}}}$"], marks=3)


@gen(3, "Turning points")
def g_vertex(r):
    a_, b_, c_ = r.choice([-2, -1, 1, 2]), r.randint(-8, 8) * 2, r.randint(-10, 10)
    f = a_ * x ** 2 + b_ * x + c_
    xv = sp.Rational(-b_, 2 * a_)
    yv = f.subs(x, xv)
    kind = "minimum" if a_ > 0 else "maximum"
    return Q(f"Find the coordinates of the turning point of $y = {L(f)}$ and say whether it is a maximum or a minimum. (Type the coordinates.)", f"({L(xv)}, {L(yv)})\\text{{, a {kind}}}", tup([exact_num(xv), exact_num(yv)]), f"({C(xv)}, {C(yv)})",
             [f"$x = -\\dfrac{{b}}{{2a}} = {L(xv)}$", f"$y = {L(yv)}$", f"$a {'>' if a_ > 0 else '<'} 0$, so it is a {kind}."], marks=3)


@gen(3, "Hidden quadratics")
def g_hidden_quad(r):
    p1, p2 = r.choice([1, 4, 9, 16, 25]), r.choice([1, 4, 9, 16, 25, 36])
    if p1 == p2:
        return None
    f = sp.expand((x ** 2 - p1) * (x ** 2 - p2))
    roots = sorted(sp.solve(f, x))
    return Q(f"Solve ${L(f)} = 0$.", ", ".join(L(rt) for rt in roots), sset([exact_num(rt) for rt in roots]), ", ".join(C(rt) for rt in roots),
             ["Let $u = x^2$: a quadratic in $u$.", f"$(u - {p1})(u - {p2}) = 0$, so $u = {p1}$ or $u = {p2}$.", f"$x = {', '.join(L(rt) for rt in roots)}$"], marks=3)


# ================================================================== 4 Equations and inequalities
@gen(4, "Simultaneous linear equations")
def g_sim_linear(r):
    X0, Y0 = nz(r, -6, 6), nz(r, -6, 6)
    a1, b1, a2, b2 = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5)
    if a1 * b2 - a2 * b1 == 0:
        return None
    e1, e2 = a1 * x + b1 * y, a2 * x + b2 * y
    return Q(f"Solve the simultaneous equations ${L(e1)} = {e1.subs({x: X0, y: Y0})}$ and ${L(e2)} = {e2.subs({x: X0, y: Y0})}$. Give $(x, y)$.", f"x = {X0},\\ y = {Y0}", tup([X0, Y0]), f"({X0}, {Y0})",
             ["Eliminate one variable (multiply and add or subtract).", f"$x = {X0}$", f"$y = {Y0}$"], marks=3)


@gen(4, "Linear and quadratic simultaneous equations")
def g_sim_quad(r):
    m_, c_ = nz(r, -3, 3), r.randint(-4, 4)
    p_, q2 = r.randint(-3, 3), r.randint(-3, 3)
    # y = x^2 + p x + q2 and y = m x + c
    sols = sp.solve([y - (x ** 2 + p_ * x + q2), y - (m_ * x + c_)], [x, y], dict=True)
    if len(sols) != 2 or any(not s0[x].is_rational for s0 in sols):
        return None
    pts = sorted([(s0[x], s0[y]) for s0 in sols])
    return Q(f"Find the points where the line $y = {L(m_ * x + c_)}$ meets the curve $y = {L(x ** 2 + p_ * x + q2)}$.", " \\text{ and } ".join(f"({L(a0)}, {L(b0)})" for a0, b0 in pts),
             sset([tup([exact_num(a0), exact_num(b0)]) for a0, b0 in pts]), " and ".join(f"({C(a0)}, {C(b0)})" for a0, b0 in pts),
             [f"Substitute: ${L(x ** 2 + p_ * x + q2)} = {L(m_ * x + c_)}$", f"${L(sp.expand(x ** 2 + (p_ - m_) * x + q2 - c_))} = 0$", f"$x = {L(pts[0][0])}$ or $x = {L(pts[1][0])}$", "Find $y$ from the line."], marks=4)


@gen(4, "Linear inequalities")
def g_lin_ineq(r):
    a_, b_, c_, d_ = nz(r, -6, 6), r.randint(-10, 10), nz(r, -6, 6), r.randint(-10, 10)
    if a_ == c_:
        return None
    # a x + b < c x + d  ->  (a - c) x < d - b
    k0 = sp.Rational(d_ - b_, a_ - c_)
    sign = "<" if a_ - c_ > 0 else ">"
    e = f"x {sign} {C(k0)}"
    return Q(f"Solve ${L(a_ * x + b_)} < {L(c_ * x + d_)}$.", f"x {sign} {L(k0)}", ineq(e, [k0]), e,
             [f"${L((a_ - c_) * x)} < {d_ - b_}$", *(["Dividing by a negative number reverses the inequality."] if a_ - c_ < 0 else []), f"$x {sign} {L(k0)}$"], marks=2)


@gen(4, "Quadratic inequalities")
def g_quad_ineq(r):
    p1, p2 = sorted(r.sample(range(-7, 8), 2))
    f = sp.expand((x - p1) * (x - p2))
    kind = r.choice(["<", ">", "<=", ">="])
    if kind in ("<", "<="):
        e = f"{p1} {kind} x {kind} {p2}"
        ans = f"{p1} {'<' if kind == '<' else '\\le'} x {'<' if kind == '<' else '\\le'} {p2}"
    else:
        e = f"x {'<' if kind == '>' else '<='} {p1} or x {kind} {p2}"
        ans = f"x {'<' if kind == '>' else '\\le'} {p1} \\text{{ or }} x {'>' if kind == '>' else '\\ge'} {p2}"
    sym = {"<": "<", ">": ">", "<=": "\\le", ">=": "\\ge"}[kind]
    return Q(f"Solve ${L(f)} {sym} 0$.", ans, ineq(e, [p1, p2]), e,
             [f"Critical values: ${L(sp.factor(f))} = 0$ gives $x = {p1}$ and $x = {p2}$.", "Sketch the U-shaped parabola: it is below the axis between the roots.", f"${ans}$"], marks=3)


@gen(4, "Inequalities with an unknown in the denominator")
def g_regions(r):
    a_ = r.randint(1, 6)
    b_ = r.randint(1, 5)
    # a/x > b  for x > 0: 0 < x < a/b ; overall 0 < x < a/b
    k0 = sp.Rational(a_, b_)
    e = f"0 < x < {C(k0)}"
    return Q(f"Solve $\\dfrac{{{a_}}}{{x}} > {b_}$.", f"0 < x < {L(k0)}", ineq(e, [0, k0]), e,
             [f"Multiply both sides by $x^2$ (always positive): ${a_}x > {b_}x^2$.", f"${b_}x^2 - {a_}x < 0$, so $x({b_}x - {a_}) < 0$", f"$0 < x < {L(k0)}$"], marks=3)


# ================================================================== 5 Polynomials
@gen(5, "The remainder theorem")
def g_remainder(r):
    co = [r.choice([1, 2]), r.randint(-6, 6), r.randint(-9, 9), r.randint(-9, 9)]
    a0 = nz(r, -4, 4)
    f = sum(co[i] * x ** (3 - i) for i in range(4))
    rem = f.subs(x, a0)
    return Q(f"Find the remainder when ${L(f)}$ is divided by $({L(x - a0)})$.", str(rem), num(rem), str(rem),
             [f"Remainder theorem: the remainder is $f({a0})$.", f"$f({a0}) = {rem}$"], marks=2)


@gen(5, "The factor theorem")
def g_factor_k(r):
    a0 = nz(r, -4, 4)
    co = [1, r.randint(-6, 6), r.randint(-9, 9)]
    f_wo = co[0] * x ** 3 + co[1] * x ** 2 + co[2] * x
    kval = -f_wo.subs(x, a0)
    return Q(f"$({L(x - a0)})$ is a factor of $f(x) = {L(f_wo)} + k$. Find $k$.", str(kval), num(kval), str(kval),
             [f"$f({a0}) = 0$", f"${f_wo.subs(x, a0)} + k = 0$", f"$k = {kval}$"], marks=2)


@gen(5, "Factorising cubics")
def g_factor_cubic(r):
    rts = r.sample([v_ for v_ in range(-5, 6) if v_ != 0], 3)
    lead = r.choice([1, 1, 2])
    f = sp.expand(lead * (x - rts[0]) * (x - rts[1]) * (x - rts[2]))
    return Q(f"Factorise fully ${L(f)}$. (It has $({L(x - rts[0])})$ as a factor.)", L(sp.factor(f)), expr(f), C(sp.factor(f)),
             [f"Divide by $({L(x - rts[0])})$: quotient ${L(sp.quo(f, x - rts[0]))}$.", f"Factorise the quadratic.", f"$= {L(sp.factor(f))}$"], marks=3)


@gen(5, "Solving cubic equations")
def g_solve_cubic(r):
    rts = r.sample([v_ for v_ in range(-5, 6)], 3)
    f = sp.expand((x - rts[0]) * (x - rts[1]) * (x - rts[2]))
    return Q(f"Solve ${L(f)} = 0$.", ", ".join(f"x = {v_}" for v_ in sorted(rts)), sset(rts), ", ".join(map(str, rts)),
             [f"Find one root by trial: $f({rts[0]}) = 0$.", f"Divide: ${L(f)} = ({L(x - rts[0])})({L(sp.expand((x - rts[1]) * (x - rts[2])))})$", f"$x = {', '.join(map(str, sorted(rts)))}$"], marks=4)


@gen(5, "Algebraic division")
def g_poly_div(r):
    a0 = nz(r, -4, 4)
    quo = sp.expand(r.choice([1, 2]) * x ** 2 + r.randint(-5, 5) * x + r.randint(-6, 6))
    rem = r.randint(-8, 8)
    f = sp.expand(quo * (x - a0) + rem)
    return Q(f"Divide ${L(f)}$ by $({L(x - a0)})$. Give the quotient.", L(quo), expr(quo), C(quo),
             ["Long division (or compare coefficients).", f"Quotient ${L(quo)}$, remainder ${rem}$"], marks=3)


@gen(5, "Simplifying algebraic fractions")
def g_alg_frac(r):
    p1, p2, p3 = r.sample(range(-6, 7), 3)
    num_ = sp.expand((x - p1) * (x - p2))
    den = sp.expand((x - p1) * (x - p3))
    res = sp.cancel(num_ / den)
    return Q(f"Simplify $\\dfrac{{{L(num_)}}}{{{L(den)}}}$.", L(res), expr(res), C(res),
             [f"Factorise: $\\dfrac{{{L(sp.factor(num_))}}}{{{L(sp.factor(den))}}}$", f"Cancel $({L(x - p1)})$: ${L(res)}$"], marks=2)


# ================================================================== 6 Graphs and transformations
@gen(6, "Transforming a point")
def g_transform_point(r):
    P0, Q0 = r.randint(-5, 5), r.randint(-5, 5)
    kind = r.choice(["f(x+a)", "f(x)+a", "af(x)", "f(ax)", "-f(x)", "f(-x)"])
    a_ = nz(r, -4, 4, (0, 1, -1))
    if kind == "f(x+a)":
        new, tx = (P0 - a_, Q0), f"y = f(x {sgn(a_)})"
    elif kind == "f(x)+a":
        new, tx = (P0, Q0 + a_), f"y = f(x) {sgn(a_)}"
    elif kind == "af(x)":
        new, tx = (P0, a_ * Q0), f"y = {a_}f(x)"
    elif kind == "f(ax)":
        new, tx = (sp.Rational(P0, a_), Q0), f"y = f({a_}x)"
    elif kind == "-f(x)":
        new, tx = (P0, -Q0), "y = -f(x)"
    else:
        new, tx = (-P0, Q0), "y = f(-x)"
    return Q(f"The curve $y = f(x)$ has a maximum at $({P0}, {Q0})$. Write down the coordinates of the maximum point on ${tx}$.", f"({L(new[0])}, {L(new[1])})",
             tup([exact_num(new[0]), exact_num(new[1])]), f"({C(new[0])}, {C(new[1])})",
             [{"f(x+a)": f"$f(x+a)$ is a translation by ${-a_}$ in the $x$-direction.", "f(x)+a": f"$f(x)+a$ is a translation by ${a_}$ in the $y$-direction.",
               "af(x)": f"$af(x)$ is a stretch, scale factor ${a_}$, parallel to the $y$-axis.", "f(ax)": f"$f(ax)$ is a stretch, scale factor $\\frac{{1}}{{{a_}}}$, parallel to the $x$-axis.",
               "-f(x)": "$-f(x)$ is a reflection in the $x$-axis.", "f(-x)": "$-x$ inside is a reflection in the $y$-axis."}[kind], f"$({L(new[0])}, {L(new[1])})$"], marks=2) | ({"q": f"The curve $y = f(x)$ passes through $({P0}, {Q0})$. Write down the image of this point on the curve ${tx}$."} if kind in ("af(x)", "-f(x)") else {})


@gen(6, "Asymptotes")
def g_asymptotes(r):
    a_, b_, c_ = nz(r, -5, 5), nz(r, -6, 6), r.randint(-5, 5)
    f = a_ / (x + b_) + c_
    return Q(f"Write down the equations of the asymptotes of $y = \\dfrac{{{a_}}}{{{L(x + b_)}}} {sgn(c_) if c_ else ''}$. Type them as a point (x-asymptote, y-asymptote).",
             f"x = {-b_},\\ y = {c_}", tup([-b_, c_]), f"({-b_}, {c_})",
             [f"The denominator is zero at $x = {-b_}$: vertical asymptote.", f"As $x \\to \\pm\\infty$, $y \\to {c_}$: horizontal asymptote."], marks=2)


@gen(6, "Direct and inverse proportion")
def g_proportion(r):
    pw = r.choice([1, 2, 3, -1, -2, sp.Rational(1, 2)])
    x1 = r.choice([2, 3, 4, 5, 9, 16])
    y1 = r.randint(2, 50)
    x2 = r.choice([1, 4, 6, 8, 25, 36])
    kk = sp.Rational(y1) / sp.Integer(x1) ** pw
    y2 = kk * sp.Integer(x2) ** pw
    rel = {1: "y \\propto x", 2: "y \\propto x^2", 3: "y \\propto x^3", -1: "y \\propto \\frac{1}{x}", -2: "y \\propto \\frac{1}{x^2}"}.get(pw, "y \\propto \\sqrt{x}")
    return Q(f"${rel}$, and $y = {y1}$ when $x = {x1}$. Find $y$ when $x = {x2}$.", L(y2), exact_num(y2), C(y2),
             [f"$y = kx^{{{L(pw)}}}$", f"$k = {L(kk)}$", f"$y = {L(kk)} \\times {x2}^{{{L(pw)}}} = {L(y2)}$"], marks=3)


@gen(6, "Intercepts of a cubic")
def g_cubic_intercepts(r):
    rts = r.sample(range(-5, 6), 3)
    a_ = r.choice([1, -1, 2])
    f = a_ * (x - rts[0]) * (x - rts[1]) * (x - rts[2])
    yi = f.subs(x, 0)
    return Q(f"The curve $y = {L(f)}$ crosses the $y$-axis at $(0, c)$. Find $c$.", str(yi), num(yi), str(yi),
             ["Put $x = 0$.", f"$c = {yi}$"], marks=1)


# ================================================================== 7 Straight lines and circles
@gen(7, "Gradient and distance")
def g_distance(r):
    x1, y1, x2, y2 = [r.randint(-9, 9) for _ in range(4)]
    if (x1, y1) == (x2, y2):
        return None
    d = sp.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return Q(f"Find the exact distance between $A({x1}, {y1})$ and $B({x2}, {y2})$.", L(d), exact_num(d), C(d),
             [f"$AB = \\sqrt{{({x2 - x1})^2 + ({y2 - y1})^2}}$", f"$= \\sqrt{{{(x2 - x1) ** 2 + (y2 - y1) ** 2}}} = {L(d)}$"], marks=2)


@gen(7, "Equation of a line")
def g_line_two_points(r):
    x1, y1, x2, y2 = [r.randint(-8, 8) for _ in range(4)]
    if x1 == x2:
        return None
    m_ = sp.Rational(y2 - y1, x2 - x1)
    c_ = y1 - m_ * x1
    return Q(f"Find the equation of the line through $({x1}, {y1})$ and $({x2}, {y2})$.", f"y = {L(m_ * x + c_)}", eqn(y - m_ * x - c_), f"y = {C(m_ * x + c_)}",
             [f"$m = \\dfrac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = {L(m_)}$", f"$y - ({y1}) = {L(m_)}(x - ({x1}))$", f"$y = {L(m_ * x + c_)}$"], marks=3)


@gen(7, "Perpendicular lines")
def g_perp_bisector(r):
    x1, y1 = r.randint(-8, 8), r.randint(-8, 8)
    x2, y2 = x1 + 2 * nz(r, -4, 4), y1 + 2 * nz(r, -4, 4)
    mx, my = (x1 + x2) // 2, (y1 + y2) // 2
    m_ = sp.Rational(y2 - y1, x2 - x1)
    mp = -1 / m_
    c_ = my - mp * mx
    return Q(f"Find the equation of the perpendicular bisector of $A({x1}, {y1})$ and $B({x2}, {y2})$.", f"y = {L(mp * x + c_)}", eqn(y - mp * x - c_), f"y = {C(mp * x + c_)}",
             [f"Midpoint $({mx}, {my})$", f"Gradient $AB = {L(m_)}$, so the perpendicular gradient is ${L(mp)}$", f"$y = {L(mp * x + c_)}$"], marks=4)


@gen(7, "Centre and radius of a circle")
def g_circle_centre(r):
    a_, b_ = r.randint(-7, 7), r.randint(-7, 7)
    rad2 = r.choice([1, 4, 9, 16, 25, 36, 49, 64, 5, 10, 13, 20])
    f = sp.expand((x - a_) ** 2 + (y - b_) ** 2 - rad2)
    return Q(f"The circle $C$ has equation ${L(f)} = 0$. Find its centre and radius. (Type centre-x, centre-y, radius.)", f"({a_}, {b_}),\\ r = {L(sp.sqrt(rad2))}",
             tup([a_, b_, exact_num(sp.sqrt(rad2))]), f"{a_}, {b_}, {C(sp.sqrt(rad2))}",
             [f"Complete the square: $(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad2}$", f"Centre $({a_}, {b_})$, radius $\\sqrt{{{rad2}}} = {L(sp.sqrt(rad2))}$"], marks=3)


@gen(7, "Tangent to a circle")
def g_circle_tangent(r):
    a_, b_ = r.randint(-5, 5), r.randint(-5, 5)
    dx, dy = r.choice([(3, 4), (4, 3), (0, 5), (5, 0), (-3, 4), (4, -3), (1, 2), (2, 1), (-1, 3)])
    px, py = a_ + dx, b_ + dy
    rad2 = dx * dx + dy * dy
    # tangent: dx (x - px) + dy (y - py) = 0
    F = dx * (x - px) + dy * (y - py)
    return Q(f"The circle $(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad2}$ passes through $P({px}, {py})$. Find the equation of the tangent at $P$.",
             L(sp.expand(F)) + " = 0", eqn(F), C(sp.expand(F)) + " = 0",
             [f"Radius gradient from $({a_}, {b_})$ to $P$: " + (f"${L(sp.Rational(dy, dx))}$" if dx else "undefined (vertical)"), "The tangent is perpendicular to the radius.", f"${L(sp.expand(F))} = 0$"], marks=4)


@gen(7, "Equation of a circle")
def g_circle_eq(r):
    a_, b_ = r.randint(-6, 6), r.randint(-6, 6)
    px, py = a_ + r.randint(-5, 5), b_ + r.randint(-5, 5)
    rad2 = (px - a_) ** 2 + (py - b_) ** 2
    if rad2 == 0:
        return None
    F = (x - a_) ** 2 + (y - b_) ** 2 - rad2
    return Q(f"Find the equation of the circle with centre $({a_}, {b_})$ that passes through $({px}, {py})$.", f"(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad2}", eqn(F), f"(x - ({a_}))^2 + (y - ({b_}))^2 = {rad2}",
             [f"$r^2 = ({px} - ({a_}))^2 + ({py} - ({b_}))^2 = {rad2}$", f"$(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad2}$"], marks=3)


# ================================================================== 8 Binomial expansion
@gen(8, "Binomial coefficients")
def g_ncr(r):
    N, K = r.randint(5, 15), r.randint(2, 6)
    v_ = sp.binomial(N, K)
    return Q(f"Evaluate $\\dbinom{{{N}}}{{{K}}}$.", str(v_), num(v_), str(v_), [f"$\\dfrac{{{N}!}}{{{K}!\\,{N - K}!}} = {v_}$"], marks=1)


@gen(8, "A single coefficient")
def g_binom_coeff(r):
    N = r.randint(4, 10)
    a_, b_ = r.choice([1, 2, 3, -1, -2]), r.choice([1, 2, 3, -2, -3, sp.Rational(1, 2)])
    K = r.randint(2, min(4, N))
    co = sp.binomial(N, K) * sp.Integer(a_) ** (N - K) * sp.Rational(b_) ** K
    return Q(f"Find the coefficient of $x^{{{K}}}$ in the expansion of $({a_} {'+' if b_ > 0 else '-'} {L(abs(b_)) if abs(b_) != 1 else ''}x)^{{{N}}}$.", L(co), exact_num(co), C(co),
             [f"The term is $\\dbinom{{{N}}}{{{K}}}({a_})^{{{N - K}}}({L(b_)}x)^{{{K}}}$", f"$= {sp.binomial(N, K)} \\times {sp.Integer(a_) ** (N - K)} \\times {L(sp.Rational(b_) ** K)}$", f"$= {L(co)}$"], marks=3)


@gen(8, "First terms of an expansion")
def g_binom_first(r):
    N = r.randint(4, 9)
    a_, b_ = r.choice([1, 2, 3]), r.choice([1, 2, -1, -2, 3])
    e = sp.expand((a_ + b_ * x) ** N)
    first = sum(e.coeff(x, i) * x ** i for i in range(3))
    return Q(f"Find the first three terms, in ascending powers of $x$, of $({a_} {'+' if b_ > 0 else '-'} {abs(b_) if abs(b_) != 1 else ''}x)^{{{N}}}$.", La(first), expr(first), C(first),
             [f"$({a_})^{{{N}}} + \\dbinom{{{N}}}{{1}}({a_})^{{{N - 1}}}({b_}x) + \\dbinom{{{N}}}{{2}}({a_})^{{{N - 2}}}({b_}x)^2$", f"$= {La(first)}$"], marks=3)


@gen(8, "Expansions with rational powers")
def g_binom_general(r):
    N = r.choice([sp.Rational(1, 2), sp.Rational(-1, 2), -1, -2, sp.Rational(1, 3), sp.Rational(3, 2), -3])
    b_ = r.choice([2, 3, -2, -4, sp.Rational(1, 2)])
    e = sp.series((1 + b_ * x) ** N, x, 0, 3).removeO()
    return Q(f"Expand $(1 {'+' if b_ > 0 else '-'} {L(abs(b_))}x)^{{{L(N)}}}$ in ascending powers of $x$ up to and including the $x^2$ term, and state the values of $x$ for which it is valid.",
             f"{La(e)},\\ |x| < {L(1 / abs(sp.Rational(b_)))}", expr(e), C(e),
             [f"$(1 + u)^n \\approx 1 + nu + \\dfrac{{n(n-1)}}{{2}}u^2$ with $n = {L(N)}$, $u = {L(b_)}x$", f"$= {L(e)}$", f"Valid for $|{L(b_)}x| < 1$, i.e. $|x| < {L(1 / abs(sp.Rational(b_)))}$"], marks=4)


# ================================================================== 9 Trigonometry
@gen(9, "The sine rule")
def g_sine_rule(r):
    A_, B_ = r.randint(25, 80), r.randint(25, 80)
    a_ = r.randint(4, 20)
    b_ = a_ * math.sin(math.radians(B_)) / math.sin(math.radians(A_))
    return Q(f"In triangle $ABC$, $a = {a_}$ cm, $A = {A_}°$ and $B = {B_}°$. Find $b$ to 3 significant figures.", f"{fmt(b_)}\\text{{ cm}}", num(b_), fmt(b_),
             ["$\\dfrac{b}{\\sin B} = \\dfrac{a}{\\sin A}$", f"$b = \\dfrac{{{a_}\\sin {B_}°}}{{\\sin {A_}°}}$", f"$= {fmt(b_)}$ cm"], marks=2)


@gen(9, "The cosine rule")
def g_cosine_rule(r):
    b_, c_, A_ = r.randint(3, 15), r.randint(3, 15), r.randint(20, 150)
    a_ = math.sqrt(b_ ** 2 + c_ ** 2 - 2 * b_ * c_ * math.cos(math.radians(A_)))
    return Q(f"In triangle $ABC$, $b = {b_}$, $c = {c_}$ and $A = {A_}°$. Find $a$ to 3 significant figures.", fmt(a_), num(a_), fmt(a_),
             ["$a^2 = b^2 + c^2 - 2bc\\cos A$", f"$a^2 = {b_}^2 + {c_}^2 - 2({b_})({c_})\\cos {A_}° = {fmt(a_ * a_, 5)}$", f"$a = {fmt(a_)}$"], marks=3)


@gen(9, "Finding an angle")
def g_cosine_angle(r):
    a_, b_, c_ = sorted([r.randint(3, 14) for _ in range(3)])
    if a_ + b_ <= c_:
        return None
    C_ = math.degrees(math.acos((a_ ** 2 + b_ ** 2 - c_ ** 2) / (2 * a_ * b_)))
    return Q(f"A triangle has sides ${a_}$, ${b_}$ and ${c_}$. Find its largest angle in degrees, to 1 decimal place.", f"{C_:.1f}°", num(C_, dpl=1), f"{C_:.1f}",
             ["The largest angle is opposite the longest side.", f"$\\cos C = \\dfrac{{{a_}^2 + {b_}^2 - {c_}^2}}{{2({a_})({b_})}} = {fmt((a_ ** 2 + b_ ** 2 - c_ ** 2) / (2 * a_ * b_), 4)}$", f"$C = {C_:.1f}°$"], marks=3)


@gen(9, "Area of a triangle")
def g_tri_area(r):
    a_, b_, C_ = r.randint(3, 20), r.randint(3, 20), r.randint(15, 165)
    A = 0.5 * a_ * b_ * math.sin(math.radians(C_))
    return Q(f"Find the area of a triangle with sides ${a_}$ cm and ${b_}$ cm enclosing an angle of ${C_}°$. Give 3 s.f.", fmt(A), num(A), fmt(A),
             ["Area $= \\tfrac12 ab\\sin C$", f"$= \\tfrac12({a_})({b_})\\sin {C_}° = {fmt(A)}$ cm²"], marks=2)


@gen(9, "Trigonometric equations in degrees")
def g_trig_eq_deg(r):
    fn = r.choice(["sin", "cos", "tan"])
    vals = {"sin": [sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(3) / 2, sp.sqrt(2) / 2, sp.Rational(3, 10), -sp.Rational(7, 10)],
            "cos": [sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(3) / 2, -sp.sqrt(2) / 2, sp.Rational(2, 5), -sp.Rational(3, 5)],
            "tan": [1, -1, sp.sqrt(3), 1 / sp.sqrt(3), 2, -sp.Rational(1, 2)]}[fn]
    kv = r.choice(vals)
    f = {"sin": math.sin, "cos": math.cos, "tan": math.tan}[fn]
    sols = []
    for d10 in range(0, 3600):
        d = d10 / 10
        pass
    # exact solving via principal value
    pv = math.degrees({"sin": math.asin, "cos": math.acos, "tan": math.atan}[fn](float(kv)))
    if fn == "sin":
        cand = [pv, 180 - pv]
    elif fn == "cos":
        cand = [pv, 360 - pv]
    else:
        cand = [pv, pv + 180]
    sols = sorted({round(c0 % 360, 6) for c0 in cand})
    return Q(f"Solve $\\{fn}\\,x = {L(kv)}$ for $0° \\le x < 360°$. Give answers to 1 decimal place where not exact.", ", ".join(f"{fmt(s0, 4)}°" for s0 in sols),
             sset([num(s0, tol=0.0006) for s0 in sols]), ", ".join(f"{s0:.1f}" for s0 in sols),
             [f"Principal value: $x = {fn}^{{-1}}({L(kv)}) = {pv:.1f}°$", {"sin": "Second solution: $180° - x$.", "cos": "Second solution: $360° - x$.", "tan": "Period $180°$: add $180°$."}[fn],
              f"$x = {', '.join(f'{s0:.1f}°' for s0 in sols)}$"], marks=3)


@gen(9, "Exact trigonometric values")
def g_exact_trig(r):
    ang = r.choice([30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330])
    fn = r.choice(["sin", "cos", "tan"])
    v_ = sp.nsimplify({"sin": sp.sin, "cos": sp.cos, "tan": sp.tan}[fn](sp.pi * ang / 180))
    return Q(f"Find the exact value of $\\{fn}\\,{ang}°$.", L(v_), exact_num(v_), C(v_), [f"Use the related acute angle and the sign from the CAST diagram.", f"${fn}\\,{ang}° = {L(v_)}$"], marks=1)


@gen(9, "Using tan = sin/cos")
def g_tan_identity(r):
    kv = r.choice([2, 3, sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(4, 3), -2])
    pv = math.degrees(math.atan(float(kv)))
    sols = sorted({round(pv % 360, 4), round((pv + 180) % 360, 4)})
    return Q(f"Solve $\\sin x = {L(kv)}\\cos x$ for $0° \\le x < 360°$, to 1 d.p.", ", ".join(f"{s0:.1f}°" for s0 in sols), sset([num(s0, tol=0.0006) for s0 in sols]), ", ".join(f"{s0:.1f}" for s0 in sols),
             [f"Divide by $\\cos x$: $\\tan x = {L(kv)}$", f"$x = {pv:.1f}°$ and add $180°$", f"$x = {', '.join(f'{s0:.1f}°' for s0 in sols)}$"], marks=3)


# ================================================================== 10 Exponentials and logarithms
@gen(10, "Solving exponential equations")
def g_exp_eq(r):
    a_, b_ = r.choice([2, 3, 5, 7, 1.5]), r.randint(5, 200)
    v_ = math.log(b_) / math.log(a_)
    return Q(f"Solve ${fmt(a_)}^x = {b_}$, giving $x$ to 3 significant figures.", fmt(v_), num(v_), fmt(v_),
             [f"Take logs: $x\\log {fmt(a_)} = \\log {b_}$", f"$x = \\dfrac{{\\log {b_}}}{{\\log {fmt(a_)}}} = {fmt(v_)}$"], marks=2)


@gen(10, "Laws of logarithms")
def g_log_laws(r):
    base = r.choice([2, 3, 5, 10])
    p1, p2 = r.randint(1, 4), r.randint(1, 3)
    A = base ** p1 * r.choice([2, 3, 4])
    B = A // base ** p1
    val = sp.log(A, base) - sp.log(B, base) + p2 * sp.log(base, base)
    tot = p1 + p2
    return Q(f"Evaluate $\\log_{{{base}}} {A} - \\log_{{{base}}} {B} + {p2}\\log_{{{base}}} {base}$.", str(tot), num(tot), str(tot),
             [f"$\\log_{{{base}}} \\dfrac{{{A}}}{{{B}}} = \\log_{{{base}}} {base ** p1} = {p1}$", f"$+ {p2} = {tot}$"], marks=2)


@gen(10, "Log equations")
def g_log_eq(r):
    base = r.choice([2, 3, 10])
    a_ = r.randint(1, 6)
    k0 = r.randint(1, 3)
    # log_b(x) + log_b(x + a) = k0 ... ensure integer solution
    for X0 in range(1, 40):
        if X0 * (X0 + a_) == base ** k0:
            break
    else:
        # fallback: log_b(x + a) - log_b(x) = log_b(m)
        m_ = r.randint(2, 6)
        X0 = sp.Rational(a_, m_ - 1)
        return Q(f"Solve $\\log_{{{base}}}(x + {a_}) - \\log_{{{base}}} x = \\log_{{{base}}} {m_}$.", L(X0), exact_num(X0), C(X0),
                 [f"$\\log_{{{base}}}\\dfrac{{x + {a_}}}{{x}} = \\log_{{{base}}} {m_}$", f"$x + {a_} = {m_}x$", f"$x = {L(X0)}$"], marks=3)
    return Q(f"Solve $\\log_{{{base}}} x + \\log_{{{base}}}(x + {a_}) = {k0}$.", str(X0), num(X0), str(X0),
             [f"$\\log_{{{base}}} x(x + {a_}) = {k0}$, so $x(x + {a_}) = {base ** k0}$", f"$x^2 + {a_}x - {base ** k0} = 0$", f"$x = {X0}$ (reject the negative root: logs need $x > 0$)"], marks=4)


@gen(10, "Exponential growth and decay")
def g_exp_model(r):
    A0 = r.choice([50, 120, 200, 500, 1000, 2500])
    kk = r.choice([0.02, 0.03, 0.05, 0.08, 0.12, -0.04, -0.07, -0.15])
    target = A0 * r.choice([2, 3, 1.5, 0.5, 0.25, 0.8]) if True else 0
    if (kk > 0) != (target > A0):
        target = A0 * (2 if kk > 0 else 0.5)
    tt = math.log(target / A0) / kk
    return Q(f"A quantity is modelled by $P = {A0}e^{{{kk}t}}$. Find the value of $t$ when $P = {fmt(target)}$. Give 3 s.f.", fmt(tt), num(tt), fmt(tt),
             [f"${fmt(target)} = {A0}e^{{{kk}t}}$", f"${kk}t = \\ln\\dfrac{{{fmt(target)}}}{{{A0}}}$", f"$t = {fmt(tt)}$"], marks=3)


@gen(10, "Finding a growth rate")
def g_exp_k(r):
    A0 = r.choice([20, 40, 80, 150, 300])
    t1 = r.randint(2, 12)
    A1 = A0 * r.choice([1.5, 2, 2.5, 3, 0.6, 0.4])
    kk = math.log(A1 / A0) / t1
    return Q(f"$N = {A0}e^{{kt}}$. When $t = {t1}$, $N = {fmt(A1)}$. Find $k$ to 3 significant figures.", fmt(kk), num(kk), fmt(kk),
             [f"${fmt(A1)} = {A0}e^{{{t1}k}}$", f"$k = \\dfrac{{1}}{{{t1}}}\\ln\\dfrac{{{fmt(A1)}}}{{{A0}}} = {fmt(kk)}$"], marks=2)


@gen(10, "Reducing to linear form")
def g_log_linear(r):
    a_, b_ = r.choice([2, 3, 5, 0.5, 1.5]), r.choice([1.2, 1.5, 2, 3, 0.8])
    c0, m0 = math.log10(a_), math.log10(b_)
    return Q(f"Data are modelled by $y = ab^x$. A graph of $\\log_{{10}} y$ against $x$ is a straight line with gradient ${m0:.4f}$ and intercept ${c0:.4f}$. Find $b$ to 3 s.f.", fmt(b_), num(b_, tol=0.002), fmt(b_),
             ["$\\log y = \\log a + x\\log b$", f"$\\log b = {m0:.4f}$", f"$b = 10^{{{m0:.4f}}} = {fmt(b_)}$"], marks=2)


@gen(10, "Natural logarithms")
def g_ln_eq(r):
    a_, b_, c_ = r.randint(1, 5), r.randint(1, 9), r.randint(1, 4)
    # e^{a x + b} = c * e^{?}... simpler: ln(ax + b) = c -> x = (e^c - b)/a
    X0 = (sp.exp(c_) - b_) / a_
    return Q(f"Solve $\\ln({a_ if a_ > 1 else ''}x + {b_}) = {c_}$, giving the exact answer.", L(X0), exact_num(X0), C(X0),
             [f"${a_ if a_ > 1 else ''}x + {b_} = e^{{{c_}}}$", f"$x = {L(X0)}$"], marks=2)


# ================================================================== 11 Differentiation
def _poly_powers(r, k_=3):
    pw = r.sample([3, 2, 1, -1, -2, sp.Rational(1, 2), sp.Rational(3, 2), sp.Rational(-1, 2), 4], k_)
    return sum(nz(r, -6, 6) * x ** p_ for p_ in pw)


@gen(11, "Differentiating powers of x")
def g_diff_powers(r):
    f = _poly_powers(r, r.choice([2, 3]))
    d = sp.diff(f, x)
    return Q(f"Find $\\dfrac{{dy}}{{dx}}$ when $y = {L(f)}$.", L(d), expr(d), C(d),
             ["Multiply by the power, then reduce the power by one: $\\dfrac{d}{dx}x^n = nx^{n-1}$.", f"$\\dfrac{{dy}}{{dx}} = {L(d)}$"], marks=2)


@gen(11, "Gradient at a point")
def g_grad_point(r):
    f = sp.expand(r.choice([1, 2, -1]) * x ** 3 + r.randint(-5, 5) * x ** 2 + r.randint(-9, 9) * x + r.randint(-9, 9))
    X0 = r.randint(-3, 4)
    d = sp.diff(f, x)
    g_ = d.subs(x, X0)
    return Q(f"Find the gradient of $y = {L(f)}$ at the point where $x = {X0}$.", str(g_), num(g_), str(g_),
             [f"$\\dfrac{{dy}}{{dx}} = {L(d)}$", f"At $x = {X0}$: ${g_}$"], marks=2)


@gen(11, "Tangents and normals")
def g_tangent(r):
    f = sp.expand(r.choice([1, 2, -1]) * x ** 2 + r.randint(-6, 6) * x + r.randint(-9, 9) + r.choice([0, 1]) * x ** 3)
    X0 = r.randint(-3, 3)
    Y0 = f.subs(x, X0)
    m_ = sp.diff(f, x).subs(x, X0)
    kind = r.choice(["tangent", "normal"]) if m_ != 0 else "tangent"
    mm = m_ if kind == "tangent" else -1 / m_
    F = y - Y0 - mm * (x - X0)
    return Q(f"Find the equation of the {kind} to $y = {L(f)}$ at the point where $x = {X0}$.", f"y = {L(sp.expand(mm * (x - X0) + Y0))}", eqn(F), f"y = {C(sp.expand(mm * (x - X0) + Y0))}",
             [f"Point $({X0}, {Y0})$", f"$\\dfrac{{dy}}{{dx}} = {L(sp.diff(f, x))} = {m_}$ at $x = {X0}$", *( [f"Normal gradient $= -\\dfrac{{1}}{{{m_}}} = {L(mm)}$"] if kind == "normal" else []),
              f"$y - {L(Y0)} = {L(mm)}(x - {L(X0)})$, so $y = {L(sp.expand(mm * (x - X0) + Y0))}$"], marks=4)


@gen(11, "Stationary points")
def g_stationary(r):
    p1, p2 = sorted(r.sample(range(-4, 5), 2))
    a_ = r.choice([1, -1, 2])
    d = a_ * 3 * (x - p1) * (x - p2)
    f = sp.integrate(sp.expand(d), x) + r.randint(-8, 8)
    pts = [(p1, f.subs(x, p1)), (p2, f.subs(x, p2))]
    return Q(f"Find the coordinates of the stationary points on $y = {L(sp.expand(f))}$.", " \\text{ and } ".join(f"({L(a0)}, {L(b0)})" for a0, b0 in pts),
             sset([tup([exact_num(a0), exact_num(b0)]) for a0, b0 in pts]), " and ".join(f"({C(a0)}, {C(b0)})" for a0, b0 in pts),
             [f"$\\dfrac{{dy}}{{dx}} = {L(sp.expand(d))} = 0$", f"$x = {p1}$ or $x = {p2}$", f"$y = {L(pts[0][1])}$ and $y = {L(pts[1][1])}$"], marks=4)


@gen(11, "Nature of a stationary point")
def g_nature(r):
    p1, p2 = sorted(r.sample(range(-4, 5), 2))
    a_ = r.choice([1, -1])
    d = a_ * 3 * (x - p1) * (x - p2)
    f = sp.expand(sp.integrate(sp.expand(d), x))
    pick = r.choice([p1, p2])
    d2 = sp.diff(d, x).subs(x, pick)
    nat = "minimum" if d2 > 0 else "maximum"
    return Q(f"The curve $y = {L(f)}$ has a stationary point at $x = {pick}$. Is it a maximum or a minimum?", f"\\text{{{nat}}}", text(nat, "min" if nat == "minimum" else "max"), nat,
             [f"$\\dfrac{{d^2y}}{{dx^2}} = {L(sp.expand(sp.diff(d, x)))}$", f"At $x = {pick}$: ${d2}$, {'positive' if d2 > 0 else 'negative'}", f"So it is a {nat}."], marks=3)


@gen(11, "Increasing and decreasing functions")
def g_increasing(r):
    p1, p2 = sorted(r.sample(range(-5, 6), 2))
    d = 3 * (x - p1) * (x - p2)
    f = sp.expand(sp.integrate(sp.expand(d), x))
    kind = r.choice(["increasing", "decreasing"])
    e = f"x < {p1} or x > {p2}" if kind == "increasing" else f"{p1} < x < {p2}"
    ans = f"x < {p1} \\text{{ or }} x > {p2}" if kind == "increasing" else f"{p1} < x < {p2}"
    return Q(f"Find the set of values of $x$ for which $f(x) = {L(f)}$ is {kind}.", ans, ineq(e, [p1, p2]), e,
             [f"$f'(x) = {L(sp.expand(d))} = 3({L(sp.expand((x - p1) * (x - p2)))})$", f"{'Increasing' if kind == 'increasing' else 'Decreasing'}: $f'(x) {'>' if kind == 'increasing' else '<'} 0$", f"${ans}$"], marks=3)


@gen(11, "Differentiation from first principles")
def g_first_principles(r):
    a_, b_ = nz(r, -5, 5), r.randint(-6, 6)
    f = a_ * x ** 2 + b_ * x
    return Q(f"Use differentiation from first principles to find the derivative of $f(x) = {L(f)}$. Give $f'(x)$.", L(sp.diff(f, x)), expr(sp.diff(f, x)), C(sp.diff(f, x)),
             [f"$f'(x) = \\lim_{{h \\to 0}} \\dfrac{{f(x + h) - f(x)}}{{h}}$", f"$f(x + h) - f(x) = {L(sp.expand(f.subs(x, x + h) - f))}$", f"Divide by $h$: ${L(sp.expand((f.subs(x, x + h) - f) / h))}$",
              f"Let $h \\to 0$: $f'(x) = {L(sp.diff(f, x))}$"], marks=4)


@gen(11, "Optimisation")
def g_optimise(r):
    P_ = r.choice([20, 24, 30, 36, 40, 48, 60, 80])
    # rectangle with fixed perimeter P: max area (P/4)^2
    kind = r.choice(["fence", "box"])
    if kind == "fence":
        A = (P_ / 4) ** 2
        return Q(f"A rectangle has perimeter ${P_}$ m. Find the maximum possible area.", fmt(A, 4), num(A), fmt(A, 4),
                 [f"Sides $x$ and ${P_ // 2} - x$: $A = x({P_ // 2} - x)$", f"$\\dfrac{{dA}}{{dx}} = {P_ // 2} - 2x = 0$, so $x = {P_ / 4:g}$", f"$A = {fmt(A, 4)}$ m²"], marks=4)
    S = r.choice([12, 18, 24, 30, 36])
    # open box from square sheet side S, cut squares x: V = x(S - 2x)^2, max at x = S/6
    xs = S / 6
    V = xs * (S - 2 * xs) ** 2
    return Q(f"Squares of side $x$ cm are cut from the corners of a ${S}$ cm square sheet, which is folded into an open box. Find the maximum volume.", fmt(V, 4), num(V), fmt(V, 4),
             [f"$V = x({S} - 2x)^2$", f"$\\dfrac{{dV}}{{dx}} = ({S} - 2x)({S} - 6x) = 0$, so $x = {fmt(xs, 4)}$", f"$V = {fmt(V, 4)}$ cm³"], marks=5)


# ================================================================== 12 Integration
@gen(12, "Integrating powers of x")
def g_int_powers(r):
    f = _poly_powers(r, r.choice([2, 3]))
    if any(sp.simplify(term.as_powers_dict().get(x, 0) + 1) == 0 for term in sp.Add.make_args(f)):
        return None
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int \\left({L(f)}\\right)\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c",
             ["Add one to the power and divide by the new power: $\\int x^n\\,dx = \\dfrac{x^{n+1}}{n+1} + c$.", f"$= {L(F)} + c$"], marks=3)


@gen(12, "Definite integrals")
def g_definite(r):
    f = sp.expand(r.choice([1, 2, 3, -1]) * x ** 2 + r.randint(-6, 6) * x + r.randint(-6, 6))
    a0, b0 = sorted(r.sample(range(-3, 5), 2))
    val = sp.integrate(f, (x, a0, b0))
    F = sp.integrate(f, x)
    return Q(f"Evaluate $\\displaystyle\\int_{{{a0}}}^{{{b0}}} \\left({L(f)}\\right)dx$.", L(val), exact_num(val), C(val),
             [f"$\\left[{L(F)}\\right]_{{{a0}}}^{{{b0}}}$", f"$= ({L(F.subs(x, b0))}) - ({L(F.subs(x, a0))})$", f"$= {L(val)}$"], marks=3)


@gen(12, "Area under a curve")
def g_area_axis(r):
    p1, p2 = sorted(r.sample(range(-4, 6), 2))
    f = -sp.expand((x - p1) * (x - p2))
    A = sp.integrate(f, (x, p1, p2))
    return Q(f"Find the area enclosed by the curve $y = {L(f)}$ and the $x$-axis.", L(A), exact_num(A), C(A),
             [f"Roots: $x = {p1}$ and $x = {p2}$", f"$\\displaystyle\\int_{{{p1}}}^{{{p2}}} \\left({L(f)}\\right)dx$", f"$= {L(A)}$"], marks=4)


@gen(12, "Finding a curve from its gradient")
def g_curve_from_grad(r):
    d = sp.expand(r.choice([2, 3, 6, -2]) * x ** 2 + r.randint(-6, 6) * x + r.randint(-5, 5))
    X0, Y0 = r.randint(-2, 3), r.randint(-9, 9)
    F = sp.integrate(d, x)
    c_ = Y0 - F.subs(x, X0)
    return Q(f"A curve has $\\dfrac{{dy}}{{dx}} = {L(d)}$ and passes through $({X0}, {Y0})$. Find $y$ in terms of $x$.", f"y = {L(F + c_)}", expr(F + c_), C(F + c_),
             [f"$y = {L(F)} + c$", f"${Y0} = {L(F.subs(x, X0))} + c$, so $c = {L(c_)}$", f"$y = {L(F + c_)}$"], marks=4)


@gen(12, "Area between a line and a curve")
def g_area_between(r):
    p1, p2 = sorted(r.sample(range(-3, 5), 2))
    m_, c_ = r.randint(-2, 3), r.randint(-3, 3)
    # curve = line - (x - p1)(x - p2) so the line is above between roots
    line = m_ * x + c_
    curve = sp.expand(line + (x - p1) * (x - p2))
    A = sp.integrate(line - curve, (x, p1, p2))
    return Q(f"Find the area of the region enclosed by the line $y = {L(line)}$ and the curve $y = {L(curve)}$.", L(A), exact_num(A), C(A),
             [f"Intersections: ${L(curve)} = {L(line)}$ gives $x = {p1}, {p2}$", f"Area $= \\displaystyle\\int_{{{p1}}}^{{{p2}}} \\left({L(sp.expand(line - curve))}\\right)dx$", f"$= {L(A)}$"], marks=5)


# ================================================================== 13 Vectors
@gen(13, "Magnitude of a vector")
def g_vec_mag(r):
    dim = r.choice([2, 3])
    comps = [r.randint(-9, 9) for _ in range(dim)]
    m_ = sp.sqrt(sum(c0 * c0 for c0 in comps))
    ij = " ".join(f"{'+' if c0 >= 0 and i else ''}{c0}\\mathbf{{{'ijk'[i]}}}" for i, c0 in enumerate(comps))
    return Q(f"Find the magnitude of $\\mathbf{{a}} = {ij}$.", L(m_), exact_num(m_), C(m_), [f"$|\\mathbf{{a}}| = \\sqrt{{{' + '.join(f'({c0})^2' for c0 in comps)}}}$", f"$= {L(m_)}$"], marks=2)


@gen(13, "Direction of a vector")
def g_vec_angle(r):
    a_, b_ = nz(r, -9, 9), nz(r, -9, 9)
    ang = math.degrees(math.atan2(b_, a_)) % 360
    return Q(f"Find the angle that $\\mathbf{{v}} = {a_}\\mathbf{{i}} {'+' if b_ > 0 else '-'} {abs(b_)}\\mathbf{{j}}$ makes with the positive $x$-axis, measured anticlockwise, between $0°$ and $360°$ (1 d.p.).",
             f"{ang:.1f}°", num(ang, dpl=1), f"{ang:.1f}", [f"$\\tan\\theta = \\dfrac{{{b_}}}{{{a_}}}$", "Check the quadrant from the signs of the components.", f"$\\theta = {ang:.1f}°$"], marks=2)


@gen(13, "Position vectors")
def g_vec_midpoint(r):
    A = [r.randint(-8, 8) for _ in range(3)]
    B = [A[i] + 2 * r.randint(-5, 5) for i in range(3)]
    M_ = [(A[i] + B[i]) // 2 for i in range(3)]
    return Q(f"$A$ and $B$ have position vectors $({A[0]}, {A[1]}, {A[2]})$ and $({B[0]}, {B[1]}, {B[2]})$. Find the position vector of the midpoint of $AB$.", f"({M_[0]}, {M_[1]}, {M_[2]})", tup(M_), f"({M_[0]}, {M_[1]}, {M_[2]})",
             ["$\\mathbf{m} = \\tfrac12(\\mathbf{a} + \\mathbf{b})$", f"$= ({M_[0]}, {M_[1]}, {M_[2]})$"], marks=2)


@gen(13, "Parallel vectors")
def g_vec_parallel(r):
    a_, b_ = nz(r, -6, 6), nz(r, -6, 6)
    lam = nz(r, -4, 4, (0, 1))
    kk = lam * b_
    return Q(f"$\\mathbf{{p}} = {a_}\\mathbf{{i}} {sgn(b_)}\\mathbf{{j}}$ and $\\mathbf{{q}} = {lam * a_}\\mathbf{{i}} + k\\mathbf{{j}}$ are parallel. Find $k$.", str(kk), num(kk), str(kk),
             [f"$\\mathbf{{q}} = \\lambda\\mathbf{{p}}$ with $\\lambda = \\dfrac{{{lam * a_}}}{{{a_}}} = {lam}$", f"$k = {lam} \\times {b_} = {kk}$"], marks=2)


@gen(13, "Resultant of forces")
def g_vec_resultant(r):
    F = [(r.randint(-8, 8), r.randint(-8, 8)) for _ in range(r.choice([2, 3]))]
    Rx, Ry = sum(f[0] for f in F), sum(f[1] for f in F)
    m_ = sp.sqrt(Rx * Rx + Ry * Ry)
    fs = " , ".join(f"$({f[0]}\\mathbf{{i}} {sgn(f[1])}\\mathbf{{j}})$ N" for f in F)
    return Q(f"Forces {fs} act on a particle. Find the magnitude of the resultant force.", L(m_), exact_num(m_), C(m_),
             [f"Resultant $= {Rx}\\mathbf{{i}} {sgn(Ry)}\\mathbf{{j}}$", f"$|\\mathbf{{R}}| = \\sqrt{{{Rx}^2 + {Ry}^2}} = {L(m_)}$ N"], marks=2)


# ================================================================== 14 Functions
def _lin(r):
    return nz(r, -5, 5) * x + r.randint(-6, 6)


@gen(14, "Composite functions")
def g_composite(r):
    f = _lin(r)
    g_ = r.choice([x ** 2 + r.randint(-4, 4), 1 / (x + nz(r, -3, 3)), sp.sqrt(x + r.randint(1, 5)), sp.exp(x), 2 * x ** 2 - 1])
    which = r.choice(["fg", "gf"])
    comp = f.subs(x, g_) if which == "fg" else g_.subs(x, f)
    return Q(f"$f(x) = {L(f)}$ and $g(x) = {L(g_)}$. Find ${which}(x)$.", L(sp.simplify(comp)), expr(comp), C(comp),
             [f"${which}(x) = {'f(g(x))' if which == 'fg' else 'g(f(x))'}$: apply ${which[1]}$ first.", f"$= {L(sp.simplify(comp))}$"], marks=2)


@gen(14, "Evaluating composites")
def g_composite_val(r):
    f, g_ = _lin(r), x ** 2 + r.randint(-5, 5)
    a0 = r.randint(-4, 4)
    v_ = f.subs(x, g_.subs(x, a0))
    return Q(f"$f(x) = {L(f)}$ and $g(x) = {L(g_)}$. Find $fg({a0})$.", str(v_), num(v_), str(v_), [f"$g({a0}) = {g_.subs(x, a0)}$", f"$f({g_.subs(x, a0)}) = {v_}$"], marks=2)


@gen(14, "Inverse functions")
def g_inverse(r):
    kind = r.choice(["lin", "frac", "sqrt", "exp", "ln"])
    a_, b_ = nz(r, -5, 5, (0, 1)), r.randint(-6, 6)
    if kind == "lin":
        f = a_ * x + b_
    elif kind == "frac":
        f = (x + b_) / (x - abs(a_))
    elif kind == "sqrt":
        f = sp.sqrt(x - b_) + abs(a_)
    elif kind == "exp":
        f = sp.exp(x) + b_
    else:
        f = sp.log(x + abs(b_) + 1)
    inv = sp.solve(sp.Eq(y, f), x)
    if len(inv) != 1:
        return None
    fi = inv[0].subs(y, x)
    return Q(f"Find $f^{{-1}}(x)$ for $f(x) = {L(f)}$.", L(sp.simplify(fi)), expr(fi), C(fi),
             [f"Write $y = {L(f)}$ and make $x$ the subject.", f"$x = {L(inv[0])}$", f"$f^{{-1}}(x) = {L(sp.simplify(fi))}$"], marks=3)


@gen(14, "Modulus equations")
def g_mod_eq(r):
    a_, b_, c_ = nz(r, -4, 4), r.randint(-8, 8), r.randint(1, 9)
    sols = sorted({sp.Rational(c_ - b_, a_), sp.Rational(-c_ - b_, a_)})
    return Q(f"Solve $|{L(a_ * x + b_)}| = {c_}$.", ", ".join(f"x = {L(s0)}" for s0 in sols), sset([exact_num(s0) for s0 in sols]), ", ".join(C(s0) for s0 in sols),
             [f"${L(a_ * x + b_)} = {c_}$ or ${L(a_ * x + b_)} = -{c_}$", f"$x = {', '.join(L(s0) for s0 in sols)}$"], marks=2)


@gen(14, "Modulus inequalities")
def g_mod_ineq(r):
    a_, b_, c_ = r.choice([1, 2, 3]), r.randint(-6, 6), r.randint(1, 8)
    lo, hi = sp.Rational(-c_ - b_, a_), sp.Rational(c_ - b_, a_)
    kind = r.choice(["<", ">"])
    e = f"{C(lo)} < x < {C(hi)}" if kind == "<" else f"x < {C(lo)} or x > {C(hi)}"
    ans = f"{L(lo)} < x < {L(hi)}" if kind == "<" else f"x < {L(lo)} \\text{{ or }} x > {L(hi)}"
    return Q(f"Solve $|{L(a_ * x + b_)}| {kind} {c_}$.", ans, ineq(e, [lo, hi]), e,
             [f"$-{c_} < {L(a_ * x + b_)} < {c_}$" if kind == "<" else f"${L(a_ * x + b_)} < -{c_}$ or ${L(a_ * x + b_)} > {c_}$", f"${ans}$"], marks=3)


@gen(14, "Range of a function")
def g_range_min(r):
    a_, p0, q0 = r.choice([1, 2, 3]), r.randint(-5, 5), r.randint(-9, 9)
    f = sp.expand(a_ * (x - p0) ** 2 + q0)
    return Q(f"$f(x) = {L(f)}$ for $x \\in \\mathbb{{R}}$. Find the least value of $f(x)$, which gives the range $f(x) \\ge$ this value.", str(q0), num(q0), str(q0),
             [f"Complete the square: $f(x) = {a_ if a_ > 1 else ''}(x {sgn(-p0)})^2 {sgn(q0)}$", f"Least value ${q0}$ when $x = {p0}$"], marks=2)


# ================================================================== 15 Sequences and series
@gen(15, "Arithmetic sequences")
def g_ap_term(r):
    a_, d_, N = r.randint(-20, 30), nz(r, -7, 9), r.randint(10, 60)
    kind = r.choice(["term", "sum"])
    if kind == "term":
        v_ = a_ + (N - 1) * d_
        return Q(f"An arithmetic sequence has first term ${a_}$ and common difference ${d_}$. Find the ${N}$th term.", str(v_), num(v_), str(v_), [f"$u_n = a + (n-1)d$", f"$= {a_} + {N - 1}({d_}) = {v_}$"], marks=2)
    v_ = N * (2 * a_ + (N - 1) * d_) // 2
    return Q(f"Find the sum of the first ${N}$ terms of the arithmetic series ${a_} + {a_ + d_} + {a_ + 2 * d_} + \\cdots$", str(v_), num(v_), str(v_),
             [f"$S_n = \\dfrac{{n}}{{2}}[2a + (n-1)d]$", f"$= \\dfrac{{{N}}}{{2}}[{2 * a_} + {N - 1}({d_})] = {v_}$"], marks=2)


@gen(15, "Geometric series")
def g_gp_sum(r):
    a_, rr = r.randint(1, 20), r.choice([2, 3, sp.Rational(1, 2), sp.Rational(1, 3), -2, sp.Rational(3, 2), sp.Rational(2, 3)])
    N = r.randint(5, 12)
    v_ = a_ * (1 - sp.Rational(rr) ** N) / (1 - rr)
    return Q(f"Find the sum of the first ${N}$ terms of the geometric series with first term ${a_}$ and common ratio ${L(rr)}$. Give the exact value.", L(v_), exact_num(v_), C(v_),
             [f"$S_n = \\dfrac{{a(1 - r^n)}}{{1 - r}}$", f"$= \\dfrac{{{a_}(1 - ({L(rr)})^{{{N}}})}}{{1 - {L(rr)}}}$", f"$= {L(v_)}$"], marks=2)


@gen(15, "Sum to infinity")
def g_gp_inf(r):
    a_, rr = r.randint(2, 40), r.choice([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(3, 4), -sp.Rational(1, 2), sp.Rational(1, 4), -sp.Rational(2, 5)])
    v_ = a_ / (1 - rr)
    return Q(f"A geometric series has first term ${a_}$ and common ratio ${L(rr)}$. Find its sum to infinity.", L(v_), exact_num(v_), C(v_),
             [f"$|r| < 1$, so $S_\\infty = \\dfrac{{a}}{{1 - r}}$", f"$= \\dfrac{{{a_}}}{{1 - ({L(rr)})}} = {L(v_)}$"], marks=2)


@gen(15, "Recurrence relations")
def g_recurrence(r):
    p_, q2, u1 = r.choice([2, 3, -1, -2, sp.Rational(1, 2)]), r.randint(-5, 5), r.randint(-4, 6)
    seq = [sp.Integer(u1)]
    for _ in range(3):
        seq.append(p_ * seq[-1] + q2)
    return Q(f"A sequence is defined by $u_{{n+1}} = {L(p_)}u_n {sgn(q2)}$, $u_1 = {u1}$. Find $u_4$.", L(seq[3]), exact_num(seq[3]), C(seq[3]),
             [f"$u_2 = {L(seq[1])}$", f"$u_3 = {L(seq[2])}$", f"$u_4 = {L(seq[3])}$"], marks=2)


@gen(15, "Sigma notation")
def g_sigma(r):
    a_, b_, N = nz(r, -4, 6), r.randint(-5, 9), r.randint(5, 30)
    v_ = sum(a_ * i + b_ for i in range(1, N + 1))
    return Q(f"Evaluate $\\displaystyle\\sum_{{r=1}}^{{{N}}} ({L(a_ * r_ + b_)})$.", str(v_), num(v_), str(v_),
             [f"Arithmetic: first term ${a_ + b_}$, last term ${a_ * N + b_}$", f"$S = \\dfrac{{{N}}}{{2}}({a_ + b_} + {a_ * N + b_}) = {v_}$"], marks=2)


@gen(15, "Geometric sequences: finding n")
def g_gp_exceed(r):
    a_, rr = r.choice([1, 2, 3, 5]), r.choice([1.5, 2, 3, 1.2, 1.1])
    T = a_ * rr ** r.randint(6, 20) * r.uniform(0.7, 0.99)
    nn = math.floor(math.log(T / a_) / math.log(rr)) + 2
    return Q(f"A geometric sequence has first term ${a_}$ and common ratio ${fmt(rr)}$. Find the first term that exceeds ${fmt(T, 4)}$, giving its position $n$.", str(nn), num(nn), str(nn),
             [f"${a_}({fmt(rr)})^{{n-1}} > {fmt(T, 4)}$", f"$n - 1 > \\dfrac{{\\ln({fmt(T, 4)}/{a_})}}{{\\ln {fmt(rr)}}} = {math.log(T / a_) / math.log(rr):.3f}$", f"$n = {nn}$"], marks=3)


# ================================================================== 16 Radians and identities
@gen(16, "Arc length and sector area")
def g_sector(r):
    rad, th0 = r.randint(3, 20), r.choice([0.4, 0.6, 0.8, 1.2, 1.5, 2.1, 2.5])
    kind = r.choice(["arc", "area", "perimeter"])
    v_ = {"arc": rad * th0, "area": 0.5 * rad * rad * th0, "perimeter": rad * th0 + 2 * rad}[kind]
    lab = {"arc": "arc length", "area": "area", "perimeter": "perimeter"}[kind]
    return Q(f"A sector has radius ${rad}$ cm and angle ${th0}$ radians. Find its {lab}.", fmt(v_, 4), num(v_), fmt(v_, 4),
             [{"arc": "$s = r\\theta$", "area": "$A = \\tfrac12 r^2\\theta$", "perimeter": "Perimeter $= r\\theta + 2r$"}[kind], f"$= {fmt(v_, 4)}$"], marks=2)


@gen(16, "Degrees and radians")
def g_deg_rad(r):
    dg = r.choice([30, 45, 60, 72, 90, 120, 135, 150, 210, 225, 240, 270, 300, 330, 18, 36])
    v_ = sp.pi * sp.Rational(dg, 180)
    return Q(f"Convert ${dg}°$ to radians, as an exact multiple of $\\pi$.", L(v_), exact_num(v_), C(v_), [f"$\\times\\dfrac{{\\pi}}{{180}}$", f"$= {L(v_)}$"], marks=1)


@gen(16, "Trigonometric equations in radians")
def g_trig_rad(r):
    fn = r.choice(["sin", "cos"])
    kv = r.choice([sp.Rational(1, 2), -sp.Rational(1, 2), sp.sqrt(3) / 2, sp.sqrt(2) / 2])
    sols = sorted(s0 for s0 in sp.solveset(sp.Eq({"sin": sp.sin, "cos": sp.cos}[fn](x), kv), x, sp.Interval.Ropen(0, 2 * sp.pi)))
    return Q(f"Solve $\\{fn}\\,x = {L(kv)}$ for $0 \\le x < 2\\pi$, giving exact answers.", ", ".join(L(s0) for s0 in sols), sset([exact_num(s0) for s0 in sols]), ", ".join(C(s0) for s0 in sols),
             [f"Principal value ${L(sols[0])}$", f"$x = {', '.join(L(s0) for s0 in sols)}$"], marks=3)


@gen(16, "Compound angle formulae")
def g_compound(r):
    A_, B_ = r.choice([(45, 30), (60, 45), (45, 60), (30, 45), (135, 30), (60, 30)])
    op = r.choice(["+", "-"])
    fn = r.choice(["sin", "cos"])
    ang = A_ + B_ if op == "+" else A_ - B_
    v_ = sp.nsimplify({"sin": sp.sin, "cos": sp.cos}[fn](sp.pi * ang / 180))
    v_ = sp.radsimp(sp.simplify({"sin": sp.sin, "cos": sp.cos}[fn](sp.pi * sp.Rational(A_, 180) + (1 if op == "+" else -1) * sp.pi * sp.Rational(B_, 180)).rewrite(sp.sqrt)))
    return Q(f"Use a compound angle formula to find the exact value of $\\{fn}({A_}° {op} {B_}°)$.", L(v_), exact_num(v_), C(v_),
             [{"sin": f"$\\sin(A {op} B) = \\sin A\\cos B {op} \\cos A\\sin B$", "cos": f"$\\cos(A {op} B) = \\cos A\\cos B {'-' if op == '+' else '+'} \\sin A\\sin B$"}[fn], f"$= {L(v_)}$"], marks=3)


@gen(16, "Harmonic form R cos(x - α)")
def g_harmonic(r):
    a_, b_ = r.randint(1, 8), r.randint(1, 8)
    R = sp.sqrt(a_ * a_ + b_ * b_)
    al = math.degrees(math.atan2(b_, a_))
    return Q(f"Express ${a_}\\cos x + {b_}\\sin x$ in the form $R\\cos(x - \\alpha)$ with $R > 0$ and $0° < \\alpha < 90°$. Type $R$, then $\\alpha$ in degrees to 1 d.p.", f"R = {L(R)},\\ \\alpha = {al:.1f}°",
             tup([exact_num(R), num(al, dpl=1)]), f"{C(R)}, {al:.1f}",
             [f"$R\\cos\\alpha = {a_}$, $R\\sin\\alpha = {b_}$", f"$R = \\sqrt{{{a_}^2 + {b_}^2}} = {L(R)}$", f"$\\tan\\alpha = \\dfrac{{{b_}}}{{{a_}}}$, so $\\alpha = {al:.1f}°$"], marks=4)


@gen(16, "Double angle formulae")
def g_double_angle(r):
    p_, q2 = r.choice([(3, 5), (4, 5), (5, 13), (12, 13), (8, 17), (7, 25), (1, 3), (2, 3)])
    kind = r.choice(["sin2", "cos2"])
    s_ = sp.Rational(p_, q2)
    c_ = sp.sqrt(1 - s_ ** 2)
    v_ = 2 * s_ * c_ if kind == "sin2" else 1 - 2 * s_ ** 2
    return Q(f"$x$ is acute and $\\sin x = {L(s_)}$. Find the exact value of ${'\\sin 2x' if kind == 'sin2' else '\\cos 2x'}$.", L(sp.radsimp(v_)), exact_num(v_), C(v_),
             [f"$\\cos x = \\sqrt{{1 - {L(s_ ** 2)}}} = {L(c_)}$" if kind == "sin2" else "$\\cos 2x = 1 - 2\\sin^2 x$", f"$= {L(sp.radsimp(v_))}$"], marks=2)


@gen(16, "Small angle approximations")
def g_small_angle(r):
    a_ = r.choice([1, 2, 3])
    b_ = r.choice([1, 2, 4])
    # (1 - cos a x) / (x sin b x) ≈ (a^2 x^2/2)/(b x^2) = a^2/(2b)
    v_ = sp.Rational(a_ * a_, 2 * b_)
    return Q(f"Use small angle approximations to find the limit of $\\dfrac{{1 - \\cos {a_ if a_ > 1 else ''}x}}{{x\\sin {b_ if b_ > 1 else ''}x}}$ as $x \\to 0$.", L(v_), exact_num(v_), C(v_),
             [f"$\\cos {a_}x \\approx 1 - \\dfrac{{({a_}x)^2}}{{2}}$ and $\\sin {b_}x \\approx {b_}x$", f"$\\dfrac{{{a_ * a_}x^2/2}}{{{b_}x^2}} = {L(v_)}$"], marks=3)


# ================================================================== 17 Further differentiation
def _inner(r):
    return r.choice([nz(r, -4, 5) * x + r.randint(-5, 5), x ** 2 + r.randint(-4, 4), 3 * x ** 2 - x])


@gen(17, "The chain rule")
def g_chain(r):
    g_ = _inner(r)
    outer = r.choice([lambda u_: u_ ** r.choice([3, 4, 5, -1, -2]), lambda u_: sp.sqrt(u_), sp.exp, sp.sin, sp.cos, sp.log])
    f = outer(g_)
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = {L(f)}$.", L(sp.simplify(d)), expr(d), C(d), ["Chain rule: $\\dfrac{dy}{dx} = \\dfrac{dy}{du}\\times\\dfrac{du}{dx}$", f"$= {L(d)}$"], marks=2)


@gen(17, "The product rule")
def g_product(r):
    f1 = r.choice([x, x ** 2, x ** 3, 2 * x + 1])
    f2 = r.choice([sp.exp(nz(r, -3, 3) * x), sp.sin(r.randint(1, 3) * x), sp.cos(r.randint(1, 3) * x), sp.log(x), (x + r.randint(1, 4)) ** r.choice([3, 4])])
    f = f1 * f2
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = {L(f)}$.", L(d), expr(d), C(d), ["Product rule: $\\dfrac{d}{dx}(uv) = u'v + uv'$", f"$u = {L(f1)}$, $v = {L(f2)}$", f"$= {L(d)}$"], marks=3)


@gen(17, "The quotient rule")
def g_quotient(r):
    u0 = r.choice([x, x ** 2, sp.exp(x), sp.sin(x), 2 * x + 1, x - r.randint(1, 4)])
    v0 = r.choice([x + r.randint(1, 5), x ** 2 + 1, sp.exp(x), 2 * x - 1, sp.cos(x), sp.log(x)])
    if u0 == v0:
        return None
    f = u0 / v0
    d = sp.diff(f, x)
    d = sp.factor(sp.simplify(d))
    return Q(f"Differentiate $y = {L(f)}$.", L(d), expr(d), C(d), ["Quotient rule: $\\dfrac{d}{dx}\\dfrac{u}{v} = \\dfrac{u'v - uv'}{v^2}$", f"$= {L(sp.simplify(d))}$"], marks=3)


@gen(17, "Gradient using the chain rule")
def g_chain_value(r):
    a_, b_, pw = r.randint(1, 4), r.randint(-3, 5), r.choice([2, 3, sp.Rational(1, 2)])
    f = (a_ * x + b_) ** pw if pw != sp.Rational(1, 2) else sp.sqrt(a_ * x ** 2 + b_ + 10)
    X0 = r.randint(0, 3)
    g_ = sp.diff(f, x).subs(x, X0)
    return Q(f"Find the gradient of $y = {L(f)}$ when $x = {X0}$.", L(sp.nsimplify(g_)), exact_num(g_), C(sp.nsimplify(g_)), [f"$\\dfrac{{dy}}{{dx}} = {L(sp.diff(f, x))}$", f"$= {L(sp.nsimplify(g_))}$"], marks=3)


@gen(17, "Implicit differentiation")
def g_implicit(r):
    a_, b_, c_ = r.randint(1, 4), nz(r, -3, 3), r.randint(1, 4)
    X0, Y0 = r.randint(-3, 3), nz(r, -3, 3)
    F = a_ * x ** 2 + b_ * x * y + c_ * y ** 2
    K = F.subs({x: X0, y: Y0})
    dydx = -sp.diff(F, x) / sp.diff(F, y)
    g_ = dydx.subs({x: X0, y: Y0})
    if sp.diff(F, y).subs({x: X0, y: Y0}) == 0:
        return None
    return Q(f"The curve ${L(F)} = {K}$ passes through $({X0}, {Y0})$. Find $\\dfrac{{dy}}{{dx}}$ at this point.", L(g_), exact_num(g_), C(g_),
             [f"Differentiate implicitly: ${L(sp.diff(F, x))} + ({L(sp.diff(F, y))})\\dfrac{{dy}}{{dx}} = 0$", f"Substitute $({X0}, {Y0})$", f"$\\dfrac{{dy}}{{dx}} = {L(g_)}$"], marks=4)


@gen(17, "Parametric differentiation")
def g_param_diff(r):
    xt = r.choice([t ** 2, 2 * t, t ** 3, t ** 2 + 1, 3 * t - 1])
    yt = r.choice([t ** 3, 4 * t, t ** 2 - 2 * t, 1 / t, 2 * t ** 3 + t])
    T0 = nz(r, -3, 3)
    dxdt, dydt = sp.diff(xt, t), sp.diff(yt, t)
    if dxdt.subs(t, T0) == 0:
        return None
    g_ = (dydt / dxdt).subs(t, T0)
    return Q(f"A curve has parametric equations $x = {L(xt)}$, $y = {L(yt)}$. Find $\\dfrac{{dy}}{{dx}}$ when $t = {T0}$.", L(g_), exact_num(g_), C(g_),
             [f"$\\dfrac{{dy}}{{dx}} = \\dfrac{{dy/dt}}{{dx/dt}} = \\dfrac{{{L(dydt)}}}{{{L(dxdt)}}}$", f"At $t = {T0}$: ${L(g_)}$"], marks=3)


@gen(17, "Connected rates of change")
def g_rates(r):
    kind = r.choice(["sphere", "circle", "cube"])
    rate = r.randint(2, 30)
    rad = r.randint(2, 15)
    if kind == "sphere":
        v_ = rate / (4 * math.pi * rad ** 2)
        return Q(f"A spherical balloon is inflated at ${rate}$ cm³ s⁻¹. Find the rate at which the radius increases when the radius is ${rad}$ cm (3 s.f.).", fmt(v_), num(v_), fmt(v_),
                 ["$V = \\tfrac43\\pi r^3$, $\\dfrac{dV}{dr} = 4\\pi r^2$", f"$\\dfrac{{dr}}{{dt}} = \\dfrac{{dV/dt}}{{4\\pi r^2}} = \\dfrac{{{rate}}}{{4\\pi({rad})^2}}$", f"$= {fmt(v_)}$ cm s⁻¹"], marks=4)
    if kind == "circle":
        v_ = 2 * math.pi * rad * rate
        return Q(f"The radius of a circular ripple increases at ${rate}$ cm s⁻¹. Find the rate of increase of the area when the radius is ${rad}$ cm (3 s.f.).", fmt(v_), num(v_), fmt(v_),
                 ["$A = \\pi r^2$, $\\dfrac{dA}{dr} = 2\\pi r$", f"$\\dfrac{{dA}}{{dt}} = 2\\pi({rad})({rate})$", f"$= {fmt(v_)}$ cm² s⁻¹"], marks=3)
    v_ = 3 * rad ** 2 * rate
    return Q(f"The side of a cube increases at ${rate}$ mm s⁻¹. Find the rate of increase of the volume when the side is ${rad}$ mm.", str(v_), num(v_), str(v_),
             ["$V = x^3$, $\\dfrac{dV}{dx} = 3x^2$", f"$\\dfrac{{dV}}{{dt}} = 3({rad})^2({rate}) = {v_}$ mm³ s⁻¹"], marks=3)


@gen(17, "Derivatives of trig, exponential and log functions")
def g_std_derivs(r):
    a_ = nz(r, -5, 5)
    f = r.choice([sp.tan(a_ * x), sp.sec(x), sp.exp(a_ * x) * r.randint(1, 4), r.randint(1, 4) * sp.log(abs(a_) * x), sp.Integer(r.choice([2, 3, 5])) ** x, sp.csc(x), sp.cot(x)])
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = {L(f)}$.", L(d), expr(d), C(d), [f"Standard result.", f"$\\dfrac{{dy}}{{dx}} = {L(d)}$"], marks=2)


# ================================================================== 18 Further integration
@gen(18, "Integrating standard functions")
def g_int_std(r):
    a_, b_ = nz(r, -4, 5), r.randint(-5, 5)
    f = r.choice([sp.exp(a_ * x + b_), sp.cos(a_ * x), sp.sin(a_ * x), 1 / (a_ * x + b_), (a_ * x + b_) ** r.choice([3, 4, -2, -3]), sp.sec(abs(a_) * x) ** 2])
    F = sp.integrate(f, x)
    if f == 1 / (a_ * x + b_):
        F = sp.log(sp.Abs(a_ * x + b_)) / a_
    elif f.is_Pow and f.base == a_ * x + b_:
        F = (a_ * x + b_) ** (f.exp + 1) / (a_ * (f.exp + 1))
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c", [f"Reverse the chain rule: divide by the coefficient of $x$.", f"$= {L(F)} + c$"], marks=2)


@gen(18, "Integration by parts")
def g_by_parts(r):
    u0 = r.choice([x, 2 * x, x + 1, 3 * x])
    dv = r.choice([sp.exp(nz(r, -3, 3) * x), sp.sin(r.randint(1, 3) * x), sp.cos(r.randint(1, 3) * x)])
    kind = r.choice(["indef", "lnx"])
    if kind == "lnx":
        pw = r.choice([0, 1, 2])
        f = x ** pw * sp.log(x)
        F = sp.integrate(f, x)
        return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c",
                 ["By parts with $u = \\ln x$ (because $\\ln x$ differentiates to something simpler).", f"$= {L(F)} + c$"], marks=4)
    f = u0 * dv
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c",
             ["$\\int u\\,dv = uv - \\int v\\,du$", f"$u = {L(u0)}$, $\\dfrac{{dv}}{{dx}} = {L(dv)}$", f"$= {L(F)} + c$"], marks=4)


@gen(18, "Integration by substitution")
def g_substitution(r):
    a_, pw = r.randint(1, 5), r.choice([2, 3, 4])
    lim = r.randint(1, 3)
    f = x * (x ** 2 + a_) ** pw
    val = sp.integrate(f, (x, 0, lim))
    return Q(f"Use the substitution $u = x^2 + {a_}$ to evaluate $\\displaystyle\\int_0^{{{lim}}} x(x^2 + {a_})^{{{pw}}}\\,dx$.", L(val), exact_num(val), C(val),
             ["$du = 2x\\,dx$", f"Limits: $u = {a_}$ to $u = {lim * lim + a_}$", f"$\\tfrac12\\displaystyle\\int_{{{a_}}}^{{{lim * lim + a_}}} u^{{{pw}}}\\,du = {L(val)}$"], marks=5)


@gen(18, "Partial fractions")
def g_partial(r):
    p1, p2 = r.sample(range(-5, 6), 2)
    A, B = nz(r, -6, 6), nz(r, -6, 6)
    e = A / (x - p1) + B / (x - p2)
    num_ = sp.expand(sp.cancel(e * (x - p1) * (x - p2)))
    den = sp.expand((x - p1) * (x - p2))
    return Q(f"Express $\\dfrac{{{L(num_)}}}{{{L(den)}}}$ in partial fractions.", L(e), expr(e), C(e),
             [f"$\\dfrac{{A}}{{{L(x - p1)}}} + \\dfrac{{B}}{{{L(x - p2)}}}$", f"Cover-up: $A = {A}$, $B = {B}$", f"$= {L(e)}$"], marks=3)


@gen(18, "Integrating with partial fractions")
def g_partial_int(r):
    p1, p2 = r.sample(range(-3, 0), 2) if r.random() < 0.5 else r.sample(range(-6, -2), 2)
    A, B = nz(r, -4, 4), nz(r, -4, 4)
    e = A / (x - p1) + B / (x - p2)
    a0, b0 = 0, r.randint(1, 3)
    val = A * sp.log(sp.Rational(b0 - p1, -p1)) + B * sp.log(sp.Rational(b0 - p2, -p2))
    num_ = sp.expand(sp.cancel(e * (x - p1) * (x - p2)))
    return Q(f"Evaluate $\\displaystyle\\int_0^{{{b0}}} \\dfrac{{{L(num_)}}}{{{L(sp.expand((x - p1) * (x - p2)))}}}\\,dx$, giving an exact answer.", L(val), exact_num(val), C(val),
             [f"Partial fractions: ${L(e)}$", f"Integrate to logarithms: ${L(sp.integrate(e, x))}$", f"$= {L(val)}$"], marks=5)


@gen(18, "Integrals using trig identities")
def g_int_trig_id(r):
    fn = r.choice(["sin", "cos"])
    a_ = r.choice([1, 2])
    up = r.choice([sp.pi / 2, sp.pi / 4, sp.pi])
    f = ({"sin": sp.sin, "cos": sp.cos}[fn](a_ * x)) ** 2
    val = sp.integrate(f, (x, 0, up))
    return Q(f"Find the exact value of $\\displaystyle\\int_0^{{{L(up)}}} \\{fn}^2 {a_ if a_ > 1 else ''}x\\,dx$.", L(val), exact_num(val), C(val),
             [f"${fn}^2 A = \\tfrac12(1 {'-' if fn == 'sin' else '+'} \\cos 2A)$", f"$= {L(val)}$"], marks=4)


@gen(18, "Separable differential equations")
def g_separable(r):
    kk, Y0 = nz(r, -3, 3), r.randint(1, 9)
    kind = r.choice(["exp", "x"])
    if kind == "exp":
        sol = Y0 * sp.exp(kk * x)
        return Q(f"Solve $\\dfrac{{dy}}{{dx}} = {kk}y$ given that $y = {Y0}$ when $x = 0$.", f"y = {L(sol)}", expr(sol), C(sol),
                 [f"$\\displaystyle\\int \\dfrac{{1}}{{y}}\\,dy = \\int {kk}\\,dx$", f"$\\ln y = {kk}x + c$", f"$y = {L(sol)}$"], marks=4)
    sol = sp.sqrt(kk * x ** 2 + Y0 ** 2) if kk > 0 else sp.sqrt(Y0 ** 2 + abs(kk) * x ** 2)
    kk = abs(kk)
    sol = sp.sqrt(kk * x ** 2 + Y0 ** 2)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} = \\dfrac{{{kk}x}}{{y}}$, $y > 0$, given that $y = {Y0}$ when $x = 0$.", f"y = {L(sol)}", expr(sol), C(sol),
             [f"$\\displaystyle\\int y\\,dy = \\int {kk}x\\,dx$", f"$\\tfrac12 y^2 = {L(sp.Rational(kk, 2))}x^2 + c$, $c = {L(sp.Rational(Y0 * Y0, 2))}$", f"$y = {L(sol)}$"], marks=4)


# ================================================================== 19 Parametric equations and numerical methods
@gen(19, "Newton-Raphson")
def g_newton(r):
    f = x ** 3 + r.randint(-4, 4) * x ** 2 + r.randint(-6, 6) * x + r.randint(-6, 6)
    x0 = r.choice([0.5, 1, 1.5, 2, -1, -1.5, 2.5])
    fp = sp.diff(f, x)
    if abs(float(fp.subs(x, x0))) < 0.5:
        return None
    x1 = x0 - float(f.subs(x, x0)) / float(fp.subs(x, x0))
    return Q(f"Use one iteration of the Newton–Raphson method with $x_0 = {x0}$ to find an approximation to a root of ${L(f)} = 0$. Give $x_1$ to 4 decimal places.", f"{x1:.4f}", num(x1, dpl=4), f"{x1:.4f}",
             [f"$f'(x) = {L(fp)}$", f"$x_1 = x_0 - \\dfrac{{f(x_0)}}{{f'(x_0)}} = {x0} - \\dfrac{{{fmt(float(f.subs(x, x0)), 5)}}}{{{fmt(float(fp.subs(x, x0)), 5)}}}$", f"$= {x1:.4f}$"], marks=3)


@gen(19, "Fixed point iteration")
def g_iteration(r):
    a_, b_ = r.randint(2, 9), r.randint(1, 5)
    # x = cbrt(a x + b)
    x0 = r.choice([1, 2, 3])
    seq = [x0]
    for _ in range(3):
        seq.append((a_ * seq[-1] + b_) ** (1 / 3))
    return Q(f"Use the iteration $x_{{n+1}} = \\sqrt[3]{{{a_}x_n + {b_}}}$ with $x_0 = {x0}$ to find $x_3$, to 4 decimal places.", f"{seq[3]:.4f}", num(seq[3], dpl=4), f"{seq[3]:.4f}",
             [f"$x_1 = {seq[1]:.6f}$", f"$x_2 = {seq[2]:.6f}$", f"$x_3 = {seq[3]:.4f}$"], marks=3)


@gen(19, "The trapezium rule")
def g_trapezium(r):
    f = r.choice([sp.sqrt(1 + x ** 2), sp.exp(x ** 2 / 4), 1 / (1 + x), sp.log(1 + x), x * sp.exp(-x), sp.sqrt(x + 2)])
    a0, b0 = 0, r.choice([1, 2])
    strips = r.choice([2, 4])
    hh = sp.Rational(b0 - a0, strips)
    ys = [float(f.subs(x, a0 + i * hh)) for i in range(strips + 1)]
    T = float(hh) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    return Q(f"Use the trapezium rule with ${strips}$ strips to estimate $\\displaystyle\\int_{{{a0}}}^{{{b0}}} {L(f)}\\,dx$. Give 3 s.f.", fmt(T), num(T), fmt(T),
             [f"$h = {L(hh)}$; $y$-values: {', '.join(fmt(v0, 5) for v0 in ys)}", f"$\\dfrac{{h}}{{2}}[y_0 + y_{strips} + 2(\\ldots)]$", f"$\\approx {fmt(T)}$"], marks=4)


@gen(19, "Parametric to Cartesian")
def g_param_cart(r):
    a_, b_ = r.randint(1, 5), r.randint(-4, 4)
    kind = r.choice(["poly", "trig"])
    if kind == "poly":
        xt, yt = t + b_, a_ * t ** 2
        F = y - a_ * (x - b_) ** 2
        return Q(f"Find the Cartesian equation of the curve $x = {L(xt)}$, $y = {L(yt)}$.", f"y = {L(a_ * (x - b_) ** 2)}", eqn(F), f"y = {C(a_ * (x - b_) ** 2)}",
                 [f"$t = {L(x - b_)}$", f"$y = {L(a_ * (x - b_) ** 2)}$"], marks=2)
    p_, q2 = r.randint(1, 5), r.randint(1, 5)
    F = x ** 2 / p_ ** 2 + y ** 2 / q2 ** 2 - 1
    return Q(f"Find the Cartesian equation of the curve $x = {p_}\\cos t$, $y = {q2}\\sin t$.", f"\\dfrac{{x^2}}{{{p_ * p_}}} + \\dfrac{{y^2}}{{{q2 * q2}}} = 1", eqn(F), f"x^2/{p_ * p_} + y^2/{q2 * q2} = 1",
             ["$\\cos^2 t + \\sin^2 t = 1$", f"$\\dfrac{{x^2}}{{{p_ * p_}}} + \\dfrac{{y^2}}{{{q2 * q2}}} = 1$"], marks=3)


@gen(19, "Sign change and roots")
def g_sign_change(r):
    f = x ** 3 + r.randint(-5, 5) * x + r.randint(-5, 5)
    roots = [float(rt) for rt in sp.Poly(f, x).nroots() if abs(sp.im(rt)) < 1e-9]
    rt = r.choice(roots)
    lo = math.floor(rt * 10) / 10
    v1, v2 = float(f.subs(x, lo)), float(f.subs(x, lo + 0.1))
    return Q(f"$f(x) = {L(f)}$. Calculate $f({lo:.1f}) \\times f({lo + 0.1:.1f})$ to 3 s.f., and so say whether there is a root between them.", fmt(v1 * v2), num(v1 * v2), fmt(v1 * v2),
             [f"$f({lo:.1f}) = {fmt(v1, 4)}$, $f({lo + 0.1:.1f}) = {fmt(v2, 4)}$", f"Product $= {fmt(v1 * v2)}$", "Negative product: a change of sign, so (as $f$ is continuous) a root lies in the interval."], marks=3)


@gen(19, "Points on a parametric curve")
def g_param_point(r):
    xt = r.choice([t ** 2 + 1, 2 * t - 3, t ** 3, 3 * t ** 2 - t])
    yt = r.choice([t ** 2 - 4, 4 - t, 2 * t + 1, t ** 3 - t])
    T0 = r.randint(-3, 3)
    P0 = (xt.subs(t, T0), yt.subs(t, T0))
    return Q(f"A curve has parametric equations $x = {L(xt)}$, $y = {L(yt)}$. Find the coordinates of the point where $t = {T0}$.", f"({P0[0]}, {P0[1]})", tup(list(P0)), f"({P0[0]}, {P0[1]})",
             [f"$x = {P0[0]}$, $y = {P0[1]}$"], marks=1)
