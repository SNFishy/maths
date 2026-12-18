"""Challenge templates: algebra, quadratics, polynomials, coordinate geometry, functions, sequences, binomial, trig, exp/log."""
import math
from fractions import Fraction as F
from .base import *

R = sp.Rational
S = sp.sqrt

# ================================================================ algebra and surds
@ch("algebra", 1)
def al_index(r):
    a, m, n, p_ = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9), r.randint(1, 6)
    e = m + n - p_
    return Q(f"Simplify $\\dfrac{{{a}x^{{{m}}} \\times x^{{{n}}}}}{{x^{{{p_}}}}}$.", L(a * x ** e), expr(a * x ** e), C(a * x ** e),
             [f"Add the powers on top: $x^{{{m}+{n}}} = x^{{{m + n}}}$.", f"Subtract the power below: ${m + n} - {p_} = {e}$.", f"$= {L(a * x ** e)}$"], 2)

@ch("algebra", 1)
def al_frac_index(r):
    b, k = r.choice([(4, 2), (8, 3), (9, 2), (27, 3), (16, 2), (16, 4), (25, 2), (32, 5), (64, 3), (81, 4), (125, 3), (49, 2)])
    m = r.choice([1, 2, 3])
    sign = r.choice([1, -1])
    v = sp.Integer(b) ** (sign * R(m, k))
    return Q(f"Evaluate ${b}^{{{'-' if sign < 0 else ''}\\frac{{{m}}}{{{k}}}}}$ exactly.", L(v), num(v), C(v),
             [f"The ${k}$th root of ${b}$ is ${sp.integer_nthroot(b, k)[0]}$.", f"Raise to the power ${m}$" + (" and take the reciprocal." if sign < 0 else "."), f"$= {L(v)}$"], 2)

@ch("algebra", 2)
def al_rationalise(r):
    a, b, c_ = nz(r, 1, 12), r.randint(2, 7), r.choice([2, 3, 5, 6, 7, 10, 11])
    if b * b == c_: return None
    v = sp.radsimp(a / (b + S(c_)))
    return Q(f"Rationalise the denominator of $\\dfrac{{{a}}}{{{b} + \\sqrt{{{c_}}}}}$, giving your answer in its simplest form.", L(v), num(v), C(v),
             [f"Multiply top and bottom by ${b} - \\sqrt{{{c_}}}$.", f"Denominator: ${b}^2 - {c_} = {b * b - c_}$.", f"$= {L(v)}$"], 3)

@ch("algebra", 2)
def al_linear_frac(r):
    p_, q_ = r.choice([(2, 3), (3, 4), (2, 5), (4, 5), (3, 5), (5, 6)])
    sol = nz(r, -9, 12)
    a, b = nz(r, 1, 5), r.randint(-6, 6)
    # (a x + b)/p - (x - c)/q = d with solution sol
    c_ = r.randint(-5, 5)
    d = R(a * sol + b, p_) - R(sol - c_, q_)
    return Q(f"Solve $\\dfrac{{{L(a * x + b)}}}{{{p_}}} - \\dfrac{{{L(x - c_)}}}{{{q_}}} = {L(d)}$.", f"x = {sol}", num(sol), str(sol),
             [f"Multiply every term by ${p_ * q_}$.", f"${q_}({L(a * x + b)}) - {p_}({L(x - c_)}) = {L(d * p_ * q_)}$", f"$x = {sol}$"], 3)

@ch("algebra", 3)
def al_exp_base(r):
    b = r.choice([2, 3, 5])
    p1, p2 = r.randint(2, 4), r.randint(2, 4)
    a, c_, d = r.randint(-4, 6), r.randint(-4, 6), r.randint(1, 3)
    # (b^p1)^(x+a) = (b^p2)^(d x + c)  ->  p1(x+a) = p2(dx+c)
    if p1 == p2 * d: return None
    sol = R(p2 * c_ - p1 * a, p1 - p2 * d)
    return Q(f"Solve ${b ** p1}^{{x {sgn(a)}}} = {b ** p2}^{{{L(d * x + c_)}}}$.", f"x = {L(sol)}", num(sol), C(sol),
             [f"Write both sides as powers of ${b}$: ${b}^{{{p1}(x {sgn(a)})}} = {b}^{{{p2}({L(d * x + c_)})}}$.", f"Equate powers: ${p1}(x {sgn(a)}) = {p2}({L(d * x + c_)})$.", f"$x = {L(sol)}$"], 3)

@ch("algebra", 3)
def al_surd_expand(r):
    a, b, m, n = nz(r, 1, 5), nz(r, 1, 5), r.choice([2, 3, 5, 7]), r.choice([2, 3, 5, 7])
    if m == n: return None
    e = sp.expand((a * S(m) + b * S(n)) ** 2)
    return Q(f"Expand and simplify $({a if a > 1 else ''}\\sqrt{{{m}}} + {b if b > 1 else ''}\\sqrt{{{n}}})^2$.", L(e), num(e), C(e),
             [f"$(p + q)^2 = p^2 + 2pq + q^2$.", f"$= {a * a * m} + {2 * a * b}\\sqrt{{{m * n}}} + {b * b * n}$", f"$= {L(e)}$"], 3)

@ch("algebra", 4)
def al_hidden_quad(r):
    p_, q_ = r.sample(range(1, 8), 2)
    # x - (p+q) sqrt x + pq = 0 -> sqrt x = p, q
    s_, pr = p_ + q_, p_ * q_
    return Q(f"Solve $x - {s_}\\sqrt{{x}} + {pr} = 0$.", f"x = {p_ * p_}, {q_ * q_}", sset([p_ * p_, q_ * q_]), f"x = {p_ * p_}, x = {q_ * q_}",
             [f"Let $u = \\sqrt x$: $u^2 - {s_}u + {pr} = 0$.", f"$(u - {p_})(u - {q_}) = 0$, so $u = {p_}$ or ${q_}$.", f"$x = {p_ * p_}$ or $x = {q_ * q_}$"], 4)

@ch("algebra", 4)
def al_exp_quad(r):
    b = r.choice([2, 3])
    p_, q_ = r.sample([1, 2, 3, 4], 2)
    P, Qv = b ** p_, b ** q_
    return Q(f"Solve ${b}^{{2x}} - {P + Qv} \\times {b}^x + {P * Qv} = 0$.", f"x = {p_}, {q_}", sset([p_, q_]), f"x = {p_}, x = {q_}",
             [f"Let $y = {b}^x$: $y^2 - {P + Qv}y + {P * Qv} = 0$.", f"$y = {P}$ or $y = {Qv}$.", f"$x = {p_}$ or $x = {q_}$"], 4)

@ch("algebra", 5)
def al_nested(r):
    p_, q_ = r.sample(range(1, 13), 2)
    if p_ < q_: p_, q_ = q_, p_
    if sp.sqrt(p_).is_integer and sp.sqrt(q_).is_integer: return None
    A, B = p_ + q_, p_ * q_
    v = S(p_) - S(q_)
    return Q(f"Write $\\sqrt{{{A} - 2\\sqrt{{{B}}}}}$ in the form $\\sqrt a - \\sqrt b$ with $a > b > 0$ integers.", L(v), num(v), C(v),
             [f"$(\\sqrt a - \\sqrt b)^2 = a + b - 2\\sqrt{{ab}}$.", f"So $a + b = {A}$ and $ab = {B}$.", f"$a = {p_}$, $b = {q_}$: $\\sqrt{{{p_}}} - \\sqrt{{{q_}}}$"], 5)

@ch("algebra", 5)
def al_symmetric(r):
    s_, p_ = r.randint(2, 9), r.randint(1, 6)
    k = r.choice([2, 3, 4])
    # x + 1/x = s -> x^k + 1/x^k
    vals = {1: sp.Integer(s_), 2: sp.Integer(s_ * s_ - 2)}
    vals[3] = s_ * vals[2] - vals[1]
    vals[4] = s_ * vals[3] - vals[2]
    return Q(f"Given that $x + \\dfrac{{1}}{{x}} = {s_}$, find the exact value of $x^{{{k}}} + \\dfrac{{1}}{{x^{{{k}}}}}$.", L(vals[k]), num(vals[k]), C(vals[k]),
             [f"Let $a_n = x^n + x^{{-n}}$. Then $a_{{n+1}} = a_1a_n - a_{{n-1}}$, with $a_0 = 2$.", f"$a_2 = {s_}^2 - 2 = {vals[2]}$" + (f", $a_3 = {vals[3]}$" if k > 2 else ""), f"$= {vals[k]}$"], 5)

# ================================================================ quadratics
@ch("quadratics", 1)
def qu_factor_solve(r):
    p_, q_ = r.sample([v for v in range(-9, 10) if v], 2)
    e = sp.expand((x - p_) * (x - q_))
    return Q(f"Solve ${L(e)} = 0$.", f"x = {p_}, {q_}", sset([p_, q_]), f"x = {p_}, x = {q_}",
             [f"Find two numbers that multiply to ${p_ * q_}$ and add to ${p_ + q_}$.", f"$(x {sgn(-p_)})(x {sgn(-q_)}) = 0$", f"$x = {p_}$ or $x = {q_}$"], 2)

@ch("quadratics", 1)
def qu_vertex(r):
    a, h_, k_ = r.choice([1, 1, 2, 3, -1]), r.randint(-6, 6), r.randint(-9, 9)
    e = sp.expand(a * (x - h_) ** 2 + k_)
    return Q(f"Find the coordinates of the turning point of $y = {L(e)}$.", f"({h_}, {k_})", tup([h_, k_]), f"({h_}, {k_})",
             [f"Complete the square: $y = {L(a)}(x {sgn(-h_)})^2 {sgn(k_)}$." if a != 1 else f"Complete the square: $y = (x {sgn(-h_)})^2 {sgn(k_)}$.", f"The square is zero when $x = {h_}$.", f"Turning point $({h_}, {k_})$"], 2)

@ch("quadratics", 2)
def qu_disc_k(r):
    a, c_ = r.randint(1, 5), r.randint(1, 9)
    # a x^2 + k x + c has equal roots -> k^2 = 4ac
    k2 = 4 * a * c_
    if not sp.sqrt(k2).is_integer: return None
    kk = int(sp.sqrt(k2))
    return Q(f"The equation ${a if a > 1 else ''}x^2 + kx + {c_} = 0$ has equal roots. Find the possible values of $k$.", f"k = \\pm {kk}", sset([kk, -kk]), f"k = {kk}, k = {-kk}",
             [f"Equal roots: $b^2 - 4ac = 0$.", f"$k^2 = 4 \\times {a} \\times {c_} = {k2}$", f"$k = \\pm{kk}$"], 3)

@ch("quadratics", 2)
def qu_ineq(r):
    p_, q_ = sorted(r.sample(range(-8, 9), 2))
    e = sp.expand((x - p_) * (x - q_))
    gt = r.random() < 0.5
    ans = f"x < {p_} \\text{{ or }} x > {q_}" if gt else f"{p_} < x < {q_}"
    a = f"x < {p_} or x > {q_}" if gt else f"{p_} < x < {q_}"
    return Q(f"Solve ${L(e)} {'>' if gt else '<'} 0$.", ans, ineq(a, [p_, q_]), a,
             [f"Critical values: $x = {p_}$ and $x = {q_}$.", f"The U-shaped graph is {'above' if gt else 'below'} the axis {'outside' if gt else 'between'} the roots.", f"${ans}$"], 3)

@ch("quadratics", 3)
def qu_k_range(r):
    a, c_ = r.randint(1, 4), r.randint(1, 9)
    b = r.randint(1, 6)
    # a x^2 + b x + (c - k) = 0 has real roots: b^2 - 4a(c-k) >= 0 -> k >= c - b^2/(4a)
    kc = R(c_) - R(b * b, 4 * a)
    a_ = f"k >= {C(kc)}"
    return Q(f"Find the set of values of $k$ for which ${L(a * x ** 2 + b * x + c_)} = k$ has real roots.", f"k \\ge {L(kc)}", ineq(a_, [float(kc)], "k"), a_,
             [f"Rearrange: ${L(a * x ** 2 + b * x)} + ({c_} - k) = 0$.", f"Real roots: ${b}^2 - 4({a})({c_} - k) \\ge 0$.", f"$k \\ge {L(kc)}$"], 4)

@ch("quadratics", 3)
def qu_sum_sq_roots(r):
    a, b, c_ = r.randint(1, 4), nz(r, -9, 9), nz(r, -9, 9)
    s_, p_ = R(-b, a), R(c_, a)
    v = s_ * s_ - 2 * p_
    return Q(f"The roots of ${L(a * x ** 2 + b * x + c_)} = 0$ are $\\alpha$ and $\\beta$. Find $\\alpha^2 + \\beta^2$.", L(v), num(v), C(v),
             [f"$\\alpha + \\beta = {L(s_)}$, $\\alpha\\beta = {L(p_)}$.", f"$\\alpha^2 + \\beta^2 = (\\alpha + \\beta)^2 - 2\\alpha\\beta$", f"$= {L(v)}$"], 3)

@ch("quadratics", 4)
def qu_line_tangent(r):
    a, b = r.randint(1, 3), r.randint(-4, 4)
    m_ = nz(r, -5, 5)
    # y = a x^2 + b x + c touched by y = m x + k: a x^2 + (b-m) x + (c - k) = 0 equal roots
    c_ = r.randint(-5, 5)
    kk = c_ - R((b - m_) ** 2, 4 * a)
    return Q(f"The line $y = {L(m_ * x)} + k$ is a tangent to $y = {L(a * x ** 2 + b * x + c_)}$. Find $k$.", L(kk), num(kk), C(kk),
             [f"${L(a * x ** 2 + (b - m_) * x)} + {c_} - k = 0$ must have equal roots.", f"$({b - m_})^2 - 4({a})({c_} - k) = 0$", f"$k = {L(kk)}$"], 4)

@ch("quadratics", 4)
def qu_quartic_hidden(r):
    p_, q_ = r.sample([1, 4, 9, 16, 25], 2)
    e = sp.expand((x ** 2 - p_) * (x ** 2 - q_))
    roots = sorted({int(math.isqrt(p_)), -int(math.isqrt(p_)), int(math.isqrt(q_)), -int(math.isqrt(q_))})
    return Q(f"Find all real solutions of ${L(e)} = 0$.", ", ".join(map(str, roots)), sset(roots), ", ".join(f"x = {v_}" for v_ in roots),
             [f"Let $u = x^2$: $u^2 - {p_ + q_}u + {p_ * q_} = 0$.", f"$u = {p_}$ or $u = {q_}$.", f"$x = {', '.join(map(str, roots))}$"], 4)

@ch("quadratics", 5)
def qu_vieta_new(r):
    a, b, c_ = r.randint(1, 3), nz(r, -7, 7), nz(r, -7, 7)
    s_, p_ = R(-b, a), R(c_, a)
    # equation with roots alpha^2, beta^2: x^2 - (s^2 - 2p) x + p^2
    S2 = s_ ** 2 - 2 * p_
    e = x ** 2 - S2 * x + p_ ** 2
    den = sp.lcm(sp.fraction(S2)[1], sp.fraction(p_ ** 2)[1])
    e2 = sp.expand(e * den)
    return Q(f"The roots of ${L(a * x ** 2 + b * x + c_)} = 0$ are $\\alpha$ and $\\beta$. Find a quadratic equation with integer coefficients whose roots are $\\alpha^2$ and $\\beta^2$.", f"{L(e2)} = 0", eqn(e2), f"{C(e2)} = 0",
             [f"Sum of new roots $\\alpha^2 + \\beta^2 = {L(S2)}$.", f"Product $\\alpha^2\\beta^2 = {L(p_ ** 2)}$.", f"${L(e2)} = 0$"], 5)

@ch("quadratics", 5)
def qu_min_dist(r):
    # minimum of (x - a)^2 + (x^2 - b)... keep exact: min of x^2 + p x + q over integers -> vertex value
    a, h_ = r.randint(2, 6), r.randint(1, 6)
    k_ = r.randint(1, 20)
    # f(x) = (a x - h)^2 + k ; min value k at x = h/a; ask range of 1/f
    v = R(1, k_)
    return Q(f"Find the maximum value of $\\dfrac{{1}}{{{L(sp.expand((a * x - h_) ** 2 + k_))}}}$.", L(v), num(v), C(v),
             [f"Complete the square: denominator $= ({L(a * x - h_)})^2 + {k_}$.", f"Its minimum is ${k_}$, at $x = {L(R(h_, a))}$.", f"Maximum of the fraction $= {L(v)}$"], 5)

# ================================================================ polynomials and partial fractions
@ch("polynomials", 1)
def po_remainder(r):
    cs = [r.randint(-5, 5) for _ in range(4)]; cs[0] = nz(r, 1, 4)
    a = nz(r, -3, 3)
    f = sum(c * x ** (3 - i) for i, c in enumerate(cs))
    rem = f.subs(x, a)
    return Q(f"Find the remainder when ${L(f)}$ is divided by $(x {sgn(-a)})$.", L(rem), num(rem), C(rem),
             [f"Remainder theorem: the remainder is $f({a})$.", f"$f({a}) = {rem}$", f"Remainder $= {rem}$"], 2)

@ch("polynomials", 1)
def po_find_a(r):
    a_true, root = r.randint(-9, 9), nz(r, -3, 3)
    b, c_ = r.randint(-5, 5), r.randint(-5, 5)
    # f = x^3 + b x^2 + a x + c, with (x - root) factor: root^3 + b root^2 + a root + c = 0 -> choose c
    c_ = -(root ** 3 + b * root ** 2 + a_true * root)
    return Q(f"$(x {sgn(-root)})$ is a factor of $x^3 {sgn(b)}x^2 + ax {sgn(c_)}$. Find $a$.", str(a_true), num(a_true), str(a_true),
             [f"Factor theorem: $f({root}) = 0$.", f"${root ** 3} + {b * root * root} + {root}a + {c_} = 0$", f"$a = {a_true}$"], 2)

@ch("polynomials", 2)
def po_roots_cubic(r):
    rs = r.sample([v for v in range(-5, 6) if v], 3)
    f = sp.expand((x - rs[0]) * (x - rs[1]) * (x - rs[2]))
    return Q(f"Solve ${L(f)} = 0$.", ", ".join(map(str, sorted(rs))), sset(rs), ", ".join(f"x = {v_}" for v_ in rs),
             [f"Try small integers: $f({rs[0]}) = 0$, so $(x {sgn(-rs[0])})$ is a factor.", f"Divide: ${L(sp.expand((x - rs[1]) * (x - rs[2])))}$, then factorise.", f"$x = {', '.join(map(str, sorted(rs)))}$"], 3)

@ch("polynomials", 2)
def po_pf_two(r):
    p_, q_ = r.sample([v for v in range(-6, 7) if v], 2)
    A, B = nz(r, -6, 6), nz(r, -6, 6)
    num_ = sp.expand(A * (x - q_) + B * (x - p_))
    return Q(f"Express $\\dfrac{{{L(num_)}}}{{(x {sgn(-p_)})(x {sgn(-q_)})}}$ in partial fractions.", L(A / (x - p_) + B / (x - q_)), expr(A / (x - p_) + B / (x - q_)), C(A / (x - p_) + B / (x - q_)),
             [f"Write $\\dfrac{{A}}{{x {sgn(-p_)}}} + \\dfrac{{B}}{{x {sgn(-q_)}}}$.", f"$x = {p_}$: $A = {A}$; $x = {q_}$: $B = {B}$.", f"$= {L(A / (x - p_) + B / (x - q_))}$"], 3)

@ch("polynomials", 3)
def po_pf_repeated(r):
    p_, q_ = r.sample([v for v in range(-4, 5) if v], 2)
    A, B, Cc = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5)
    e = A / (x - p_) + B / (x - p_) ** 2 + Cc / (x - q_)
    n_, d_ = sp.fraction(sp.together(e))
    return Q(f"Express $\\dfrac{{{L(sp.expand(n_))}}}{{(x {sgn(-p_)})^2(x {sgn(-q_)})}}$ in partial fractions.", L(e), expr(e), C(e),
             [f"Form: $\\dfrac{{A}}{{x {sgn(-p_)}}} + \\dfrac{{B}}{{(x {sgn(-p_)})^2}} + \\dfrac{{C}}{{x {sgn(-q_)}}}$.", f"Substitute $x = {p_}$ and $x = {q_}$, then compare $x^2$ coefficients.", f"$A = {A}, B = {B}, C = {Cc}$"], 4)

@ch("polynomials", 3)
def po_division(r):
    q1 = [nz(r, 1, 3), r.randint(-5, 5), r.randint(-5, 5)]
    a = nz(r, -4, 4)
    rem = r.randint(-9, 9)
    quot = q1[0] * x ** 2 + q1[1] * x + q1[2]
    f = sp.expand(quot * (x - a) + rem)
    return Q(f"Find the quotient when ${L(f)}$ is divided by $(x {sgn(-a)})$.", L(quot), expr(quot), C(quot),
             [f"Use long division or compare coefficients in $f(x) = (x {sgn(-a)})(px^2 + qx + r) + R$.", f"The remainder is $f({a}) = {rem}$.", f"Quotient ${L(quot)}$"], 3)

@ch("polynomials", 4)
def po_sum_cubes_roots(r):
    a, b, c_ = nz(r, -6, 6), nz(r, -6, 6), nz(r, -9, 9)
    # x^3 + a x^2 + b x + c: e1 = -a, e2 = b, e3 = -c ; p3 = e1^3 - 3 e1 e2 + 3 e3
    e1, e2, e3 = -a, b, -c_
    v = e1 ** 3 - 3 * e1 * e2 + 3 * e3
    return Q(f"The roots of $x^3 {sgn(a)}x^2 {sgn(b)}x {sgn(c_)} = 0$ are $\\alpha, \\beta, \\gamma$. Find $\\alpha^3 + \\beta^3 + \\gamma^3$.", str(v), num(v), str(v),
             [f"$\\sum\\alpha = {e1}$, $\\sum\\alpha\\beta = {e2}$, $\\alpha\\beta\\gamma = {e3}$.", f"$\\sum\\alpha^3 = (\\sum\\alpha)^3 - 3\\sum\\alpha\\sum\\alpha\\beta + 3\\alpha\\beta\\gamma$", f"$= {v}$"], 4)

@ch("polynomials", 4)
def po_two_conditions(r):
    p_, q_ = r.sample([v for v in range(-3, 4) if v], 2)
    a, b = r.randint(-6, 6), r.randint(-6, 6)
    rem = r.randint(-8, 8)
    # f = x^3 + a x^2 + b x + c; f(p) = 0, f(q) = rem -> solve for b and c given a
    bb, cc = sp.symbols("bb cc")
    sol = sp.solve([p_ ** 3 + a * p_ ** 2 + bb * p_ + cc, q_ ** 3 + a * q_ ** 2 + bb * q_ + cc - rem], [bb, cc])
    B, Cc = sol[bb], sol[cc]
    return Q(f"$f(x) = x^3 {sgn(a)}x^2 + bx + c$. $(x {sgn(-p_)})$ is a factor of $f(x)$ and the remainder when $f(x)$ is divided by $(x {sgn(-q_)})$ is ${rem}$. Find $b$ and $c$, giving $(b, c)$.", f"({L(B)}, {L(Cc)})", tup([float(B), float(Cc)]), f"({C(B)}, {C(Cc)})",
             [f"$f({p_}) = 0$: ${p_}b + c = {-(p_ ** 3 + a * p_ * p_)}$.", f"$f({q_}) = {rem}$: ${q_}b + c = {rem - (q_ ** 3 + a * q_ * q_)}$.", f"$b = {L(B)}$, $c = {L(Cc)}$"], 4)

@ch("polynomials", 5)
def po_pf_improper(r):
    p_, q_ = r.sample([v for v in range(-4, 5) if v], 2)
    k, m_ = nz(r, 1, 3), r.randint(-4, 4)
    A, B = nz(r, -5, 5), nz(r, -5, 5)
    e = k * x + m_ + A / (x - p_) + B / (x - q_)
    n_, d_ = sp.fraction(sp.together(e))
    return Q(f"Express $\\dfrac{{{L(sp.expand(n_))}}}{{{L(sp.expand(d_))}}}$ in the form $ax + b + \\dfrac{{A}}{{x {sgn(-p_)}}} + \\dfrac{{B}}{{x {sgn(-q_)}}}$.", L(e), expr(e), C(e),
             [f"Divide first: the quotient is ${L(k * x + m_)}$.", f"Split the proper remainder into partial fractions.", f"$= {L(e)}$"], 5)

@ch("polynomials", 5)
def po_repeated_root(r):
    a = nz(r, -4, 4)
    b = nz(r, -6, 6)
    # x^3 + p x + q has a repeated root a and another root -2a
    f = sp.expand((x - a) ** 2 * (x + 2 * a))
    pv, qv = f.coeff(x, 1), f.coeff(x, 0)
    return Q(f"The cubic $x^3 + px + q$ has a repeated root $x = {a}$. Find $(p, q)$.", f"({pv}, {qv})", tup([pv, qv]), f"({pv}, {qv})",
             [f"With no $x^2$ term the roots sum to $0$, so the third root is ${-2 * a}$.", f"$f(x) = (x {sgn(-a)})^2(x {sgn(2 * a)})$", f"$p = {pv}$, $q = {qv}$"], 5)

# ================================================================ coordinate geometry
@ch("coordgeom", 1)
def cg_line_two_points(r):
    x1, y1, x2, y2 = [r.randint(-8, 8) for _ in range(4)]
    if x1 == x2: return None
    m_ = R(y2 - y1, x2 - x1); c_ = y1 - m_ * x1
    e = y - m_ * x - c_
    return Q(f"Find the equation of the line through $({x1}, {y1})$ and $({x2}, {y2})$.", f"y = {L(m_ * x + c_)}", eqn(e), f"y = {C(m_ * x + c_)}",
             [f"Gradient $= \\dfrac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = {L(m_)}$.", f"$y - {y1} = {L(m_)}(x - {x1})$", f"$y = {L(m_ * x + c_)}$"], 2)

@ch("coordgeom", 1)
def cg_circle_centre(r):
    a, b, rr = r.randint(-7, 7), r.randint(-7, 7), r.randint(1, 9)
    e = sp.expand((x - a) ** 2 + (y - b) ** 2 - rr * rr)
    D, E, Fc = e.coeff(x, 1), e.coeff(y, 1), e.subs({x: 0, y: 0})
    return Q(f"Find the centre of the circle $x^2 + y^2 {sgn(D)}x {sgn(E)}y {sgn(Fc)} = 0$.", f"({a}, {b})", tup([a, b]), f"({a}, {b})",
             [f"Complete the square in $x$ and $y$.", f"$(x {sgn(-a)})^2 + (y {sgn(-b)})^2 = {rr * rr}$", f"Centre $({a}, {b})$, radius ${rr}$"], 2)

@ch("coordgeom", 2)
def cg_perp_bisector(r):
    x1, y1, x2, y2 = [r.randint(-8, 8) for _ in range(4)]
    if y1 == y2 or x1 == x2: return None
    mx, my = R(x1 + x2, 2), R(y1 + y2, 2)
    m_ = -R(x2 - x1, y2 - y1)
    e = y - my - m_ * (x - mx)
    return Q(f"Find the equation of the perpendicular bisector of $A({x1}, {y1})$ and $B({x2}, {y2})$.", f"y = {L(sp.expand(my + m_ * (x - mx)))}", eqn(e), f"y = {C(sp.expand(my + m_ * (x - mx)))}",
             [f"Midpoint $({L(mx)}, {L(my)})$.", f"Gradient of $AB$ is ${L(R(y2 - y1, x2 - x1))}$, so the perpendicular gradient is ${L(m_)}$.", f"$y = {L(sp.expand(my + m_ * (x - mx)))}$"], 3)

@ch("coordgeom", 2)
def cg_intersect(r):
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    a1, b1, a2, b2 = nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4)
    if a1 * b2 == a2 * b1: return None
    c1, c2 = a1 * x0 + b1 * y0, a2 * x0 + b2 * y0
    return Q(f"Find the point where ${L(a1 * x + b1 * y)} = {c1}$ meets ${L(a2 * x + b2 * y)} = {c2}$.", f"({x0}, {y0})", tup([x0, y0]), f"({x0}, {y0})",
             ["Solve simultaneously (eliminate one variable).", f"$x = {x0}$", f"$({x0}, {y0})$"], 2)

@ch("coordgeom", 3)
def cg_tangent_circle(r):
    a, b = r.randint(-5, 5), r.randint(-5, 5)
    dx, dy = r.choice([(3, 4), (4, 3), (5, 12), (12, 5), (6, 8), (8, 6), (0, 5), (5, 0)])
    dx *= r.choice([1, -1]); dy *= r.choice([1, -1])
    if dy == 0: return None
    px_, py_ = a + dx, b + dy
    m_ = -R(dx, dy)
    e = y - py_ - m_ * (x - px_)
    rr2 = dx * dx + dy * dy
    return Q(f"Find the equation of the tangent to $(x {sgn(-a)})^2 + (y {sgn(-b)})^2 = {rr2}$ at $({px_}, {py_})$.", f"y = {L(sp.expand(py_ + m_ * (x - px_)))}", eqn(e), f"y = {C(sp.expand(py_ + m_ * (x - px_)))}",
             [f"Radius gradient from $({a}, {b})$: ${L(R(dy, dx)) if dx else '\\infty'}$.", f"Tangent gradient ${L(m_)}$.", f"$y = {L(sp.expand(py_ + m_ * (x - px_)))}$"], 4)

@ch("coordgeom", 3)
def cg_circle_three(r):
    a, b = r.randint(-4, 4), r.randint(-4, 4)
    trip = r.choice([(5, [(3, 4), (-3, 4), (4, -3), (-5, 0), (0, 5), (5, 0), (-4, -3)]), (13, [(5, 12), (12, -5), (-13, 0), (0, 13), (-12, 5)]), (10, [(6, 8), (-8, 6), (10, 0), (0, -10), (-6, -8)])])
    rr, pts = trip
    ps = r.sample(pts, 3)
    P = [(a + u, b + v_) for u, v_ in ps]
    e = (x - a) ** 2 + (y - b) ** 2 - rr * rr
    return Q(f"Find the equation of the circle through $({P[0][0]}, {P[0][1]})$, $({P[1][0]}, {P[1][1]})$ and $({P[2][0]}, {P[2][1]})$.", f"(x {sgn(-a)})^2 + (y {sgn(-b)})^2 = {rr * rr}", eqn(sp.expand(e)), f"(x - {a})^2 + (y - {b})^2 = {rr * rr}",
             ["The centre lies on the perpendicular bisector of each chord.", f"Intersect two bisectors: centre $({a}, {b})$.", f"Radius$^2 = {rr * rr}$"], 5)

@ch("coordgeom", 4)
def cg_tangent_length(r):
    a, b, rr = r.randint(-5, 5), r.randint(-5, 5), r.randint(1, 6)
    px_, py_ = a + r.randint(rr + 1, rr + 8), b + r.randint(-8, 8)
    L2 = (px_ - a) ** 2 + (py_ - b) ** 2 - rr * rr
    v = S(L2)
    return Q(f"Find the exact length of a tangent from $P({px_}, {py_})$ to the circle $(x {sgn(-a)})^2 + (y {sgn(-b)})^2 = {rr * rr}$.", L(v), num(v), C(v),
             [f"Distance from $P$ to the centre squared: ${(px_ - a) ** 2 + (py_ - b) ** 2}$.", f"The tangent meets the radius at $90°$: $t^2 = {(px_ - a) ** 2 + (py_ - b) ** 2} - {rr * rr}$.", f"$t = {L(v)}$"], 4)

@ch("coordgeom", 4)
def cg_locus(r):
    a, k = r.randint(1, 6), r.choice([2, 3])
    # points P with PA = k PB, A(-a,0), B(a,0): circle (x - c)^2 + y^2 = R^2
    X_, Y_ = sp.symbols("x y")
    e = sp.expand((X_ + a) ** 2 + Y_ ** 2 - k * k * ((X_ - a) ** 2 + Y_ ** 2))
    e = sp.expand(e / (-(k * k - 1)))
    cx = -e.coeff(X_, 1) / 2
    return Q(f"$A = ({-a}, 0)$ and $B = ({a}, 0)$. The point $P$ moves so that $PA = {k}PB$. Find the centre of the circle traced by $P$.", f"({L(cx)}, 0)", tup([float(cx), 0]), f"({C(cx)}, 0)",
             [f"$PA^2 = {k * k}PB^2$: $(x + {a})^2 + y^2 = {k * k}((x - {a})^2 + y^2)$.", f"Rearrange: ${L(e)} = 0$.", f"Complete the square: centre $({L(cx)}, 0)$"], 5)

@ch("coordgeom", 5)
def cg_chord_length(r):
    rr = r.choice([5, 10, 13, 25])
    d = r.choice([v for v in range(1, rr)])
    half = S(rr * rr - d * d)
    v = 2 * half
    return Q(f"The line $x = {d}$ cuts the circle $x^2 + y^2 = {rr * rr}$ at $A$ and $B$. Find the exact length $AB$.", L(v), num(v), C(v),
             [f"Substitute: $y^2 = {rr * rr} - {d * d} = {rr * rr - d * d}$.", f"$y = \\pm{L(half)}$.", f"$AB = {L(v)}$"], 3)

@ch("coordgeom", 5)
def cg_triangle_area(r):
    P = [(r.randint(-8, 8), r.randint(-8, 8)) for _ in range(3)]
    A2 = abs(P[0][0] * (P[1][1] - P[2][1]) + P[1][0] * (P[2][1] - P[0][1]) + P[2][0] * (P[0][1] - P[1][1]))
    if A2 == 0: return None
    v = R(A2, 2)
    return Q(f"Find the area of the triangle with vertices $({P[0][0]}, {P[0][1]})$, $({P[1][0]}, {P[1][1]})$ and $({P[2][0]}, {P[2][1]})$.", L(v), num(v), C(v),
             ["Use the shoelace formula $\\tfrac12\\lvert x_1(y_2 - y_3) + x_2(y_3 - y_1) + x_3(y_1 - y_2)\\rvert$.", f"$= \\tfrac12 \\times {A2}$", f"$= {L(v)}$"], 4)

# ================================================================ functions and modulus
@ch("functions", 1)
def fn_composite(r):
    a, b, c_, d = nz(r, -4, 4), r.randint(-6, 6), nz(r, 1, 3), r.randint(-6, 6)
    f_, g_ = a * x + b, c_ * x ** 2 + d
    v0 = r.randint(-3, 3)
    v = f_.subs(x, g_.subs(x, v0))
    return Q(f"$f(x) = {L(f_)}$ and $g(x) = {L(g_)}$. Find $fg({v0})$.", str(v), num(v), str(v),
             [f"$g({v0}) = {g_.subs(x, v0)}$.", f"$f({g_.subs(x, v0)}) = {v}$", f"$fg({v0}) = {v}$"], 2)

@ch("functions", 1)
def fn_inverse_linear(r):
    a, b, c_ = nz(r, -5, 5), r.randint(-8, 8), nz(r, 2, 5)
    f_ = (a * x + b) / c_
    inv = (c_ * x - b) / a
    return Q(f"Find $f^{{-1}}(x)$ for $f(x) = \\dfrac{{{L(a * x + b)}}}{{{c_}}}$.", L(inv), expr(inv), C(inv),
             [f"Let $y = \\dfrac{{{L(a * x + b)}}}{{{c_}}}$ and swap: ${c_}y = {L(a * x + b)}$.", f"$x = \\dfrac{{{c_}y {sgn(-b)}}}{{{a}}}$", f"$f^{{-1}}(x) = {L(inv)}$"], 2)

@ch("functions", 2)
def fn_mod_eq(r):
    a, b = nz(r, 1, 4), r.randint(-8, 8)
    c_ = r.randint(1, 9)
    s1, s2 = R(c_ - b, a), R(-c_ - b, a)
    return Q(f"Solve $\\lvert {L(a * x + b)}\\rvert = {c_}$.", f"x = {L(s1)}, {L(s2)}", sset([s1, s2]), f"x = {C(s1)}, x = {C(s2)}",
             [f"${L(a * x + b)} = {c_}$ or ${L(a * x + b)} = -{c_}$.", f"$x = {L(s1)}$ or $x = {L(s2)}$", ""], 2)

@ch("functions", 2)
def fn_inverse_frac(r):
    a, b, c_, d = nz(r, -4, 4), r.randint(-5, 5), nz(r, 1, 3), r.randint(-5, 5)
    if a * d - b * c_ == 0: return None
    f_ = (a * x + b) / (c_ * x + d)
    inv = (d * x - b) / (a - c_ * x)
    return Q(f"Find $f^{{-1}}(x)$ for $f(x) = {L(f_)}$.", L(inv), expr(inv), C(inv),
             [f"$y(c x + d) = a x + b$ with $a = {a}$, $b = {b}$, $c = {c_}$, $d = {d}$.", f"$x(cy - a) = b - dy$", f"$f^{{-1}}(x) = {L(sp.simplify(inv))}$"], 3)

@ch("functions", 3)
def fn_mod_ineq(r):
    a, b = nz(r, 1, 3), r.randint(-6, 6)
    m_, c_ = r.choice([1, 2]), r.randint(-3, 6)
    # |a x + b| < m x + c ; solve numerically via sympy
    sol = sp.solve_univariate_inequality(sp.Abs(a * x + b) < m_ * x + c_, x, relational=False)
    if not isinstance(sol, sp.Interval) or sol.is_empty or not sol.start.is_finite or not sol.end.is_finite: return None
    lo, hi = sol.start, sol.end
    a_ = f"{C(lo)} < x < {C(hi)}"
    return Q(f"Solve $\\lvert {L(a * x + b)}\\rvert < {L(m_ * x + c_)}$.", f"{L(lo)} < x < {L(hi)}", ineq(a_, [float(lo), float(hi)]), a_,
             [f"Solve $\\pm({L(a * x + b)}) = {L(m_ * x + c_)}$ for the critical values.", f"Critical values $x = {L(lo)}$ and $x = {L(hi)}$.", f"From a sketch: ${L(lo)} < x < {L(hi)}$"], 4)

@ch("functions", 3)
def fn_range_quad(r):
    a, h_, k_ = r.randint(1, 3), r.randint(-4, 4), r.randint(-9, 9)
    f_ = sp.expand(a * (x - h_) ** 2 + k_)
    a_ = f"y >= {k_}"
    return Q(f"Find the range of $f(x) = {L(f_)}$, $x \\in \\mathbb R$.", f"f(x) \\ge {k_}", ineq(a_, [k_], "y"), a_,
             [f"Complete the square: ${a if a > 1 else ''}(x {sgn(-h_)})^2 {sgn(k_)}$.", f"The minimum value is ${k_}$.", f"$f(x) \\ge {k_}$"], 3)

@ch("functions", 4)
def fn_ff_fixed(r):
    a, b = nz(r, -5, 5), r.randint(-8, 8)
    if a == 1: return None
    # solve f(x) = f^{-1}(x) for linear f: same as f(x) = x
    v = R(b, 1 - a)
    return Q(f"$f(x) = {L(a * x + b)}$. Solve $f(x) = f^{{-1}}(x)$.", f"x = {L(v)}", num(v), C(v),
             [f"$f^{{-1}}(x) = {L((x - b) / a)}$.", f"Solve ${L(a * x + b)} = {L((x - b) / a)}$.", f"$x = {L(v)}$ (where the graph meets $y = x$)"], 4)

@ch("functions", 4)
def fn_composite_solve(r):
    a, b = nz(r, 1, 4), r.randint(-6, 6)
    c_ = r.randint(1, 4)
    # f(x) = a x + b, g(x) = x^2 + c ; solve gf(x) = k
    x0 = r.randint(-4, 4)
    k = (a * x0 + b) ** 2 + c_
    x1 = R(-(a * x0 + b) - b, a)
    sols = sorted({R(x0), x1})
    return Q(f"$f(x) = {L(a * x + b)}$ and $g(x) = x^2 + {c_}$. Solve $gf(x) = {k}$.", ", ".join(L(s_) for s_ in sols), sset(sols), ", ".join(f"x = {C(s_)}" for s_ in sols),
             [f"$gf(x) = ({L(a * x + b)})^2 + {c_}$.", f"$({L(a * x + b)})^2 = {k - c_}$, so ${L(a * x + b)} = \\pm{int(math.isqrt(k - c_))}$.", f"$x = {', '.join(L(s_) for s_ in sols)}$"], 4)

@ch("functions", 5)
def fn_self_inverse(r):
    a, b = nz(r, -5, 5), nz(r, -5, 5)
    # f(x) = (a x + b)/(c x - a) is self-inverse for any c
    c_ = nz(r, 1, 4)
    if -a * a - b * c_ == 0: return None
    f_ = (a * x + b) / (c_ * x - a)
    x0 = r.randint(-3, 3)
    if c_ * x0 - a == 0: return None
    v = f_.subs(x, f_.subs(x, x0))
    return Q(f"$f(x) = \\dfrac{{{L(a * x + b)}}}{{{L(c_ * x - a)}}}$. Find $ff({x0})$ (look for a short cut).", L(v), num(v), C(v),
             ["Find $f^{-1}$: it turns out to be $f$ itself (the function is self-inverse).", "So $ff(x) = x$ wherever it is defined.", f"$ff({x0}) = {x0}$"], 5)

@ch("functions", 5)
def fn_mod_area(r):
    a, h_ = r.randint(1, 3), r.randint(1, 6)
    # area enclosed by y = a|x| and y = h
    v = R(h_ * h_, a)
    return Q(f"Find the area enclosed by $y = {a if a > 1 else ''}\\lvert x\\rvert$ and $y = {h_}$.", L(v), num(v), C(v),
             [f"They meet at $x = \\pm{L(R(h_, a))}$.", f"The region is a triangle with base ${L(R(2 * h_, a))}$ and height ${h_}$.", f"Area $= {L(v)}$"], 4)

# ================================================================ sequences and series
@ch("sequences", 1)
def sq_ap_term(r):
    a, d, n_ = r.randint(-20, 30), nz(r, -9, 9), r.randint(10, 80)
    v = a + (n_ - 1) * d
    return Q(f"An arithmetic sequence has first term ${a}$ and common difference ${d}$. Find the ${n_}$th term.", str(v), num(v), str(v),
             ["$u_n = a + (n - 1)d$", f"$= {a} + {n_ - 1} \\times ({d})$", f"$= {v}$"], 2)

@ch("sequences", 1)
def sq_gp_sum(r):
    a, rr, n_ = r.randint(1, 9), r.choice([2, 3, -2]), r.randint(4, 9)
    v = a * (rr ** n_ - 1) // (rr - 1)
    return Q(f"Find the sum of the first ${n_}$ terms of the geometric series ${a} + {a * rr} + {a * rr * rr} + \\cdots$", str(v), num(v), str(v),
             [f"$r = {rr}$.", f"$S_n = \\dfrac{{a(r^n - 1)}}{{r - 1}} = \\dfrac{{{a}(({rr})^{{{n_}}} - 1)}}{{{rr - 1}}}$", f"$= {v}$"], 2)

@ch("sequences", 2)
def sq_ap_two_terms(r):
    a, d = r.randint(-10, 20), nz(r, -6, 6)
    p_, q_ = sorted(r.sample(range(2, 20), 2))
    N = r.randint(20, 50)
    Sn = N * (2 * a + (N - 1) * d) // 2 if (N * (2 * a + (N - 1) * d)) % 2 == 0 else None
    if Sn is None: return None
    return Q(f"In an arithmetic series $u_{{{p_}}} = {a + (p_ - 1) * d}$ and $u_{{{q_}}} = {a + (q_ - 1) * d}$. Find $S_{{{N}}}$.", str(Sn), num(Sn), str(Sn),
             [f"$({q_} - {p_})d = {(q_ - p_) * d}$, so $d = {d}$ and $a = {a}$.", f"$S_n = \\tfrac n2(2a + (n - 1)d)$", f"$S_{{{N}}} = {Sn}$"], 3)

@ch("sequences", 2)
def sq_recurrence(r):
    k, c_, u1 = nz(r, -3, 3), r.randint(-5, 5), r.randint(-4, 6)
    n_ = r.randint(4, 6)
    u = u1
    for _ in range(n_ - 1): u = k * u + c_
    return Q(f"$u_{{n+1}} = {k}u_n {sgn(c_)}$ and $u_1 = {u1}$. Find $u_{{{n_}}}$.", str(u), num(u), str(u),
             ["Apply the rule repeatedly.", "Keep track of each term in turn.", f"$u_{{{n_}}} = {u}$"], 2)

@ch("sequences", 3)
def sq_sum_inf(r):
    a, p_, q_ = nz(r, -40, 60), r.randint(1, 4), r.randint(2, 6)
    if p_ >= q_: return None
    rr = R(p_, q_) * r.choice([1, -1])
    v = a / (1 - rr)
    return Q(f"Find the sum to infinity of the geometric series with first term ${a}$ and common ratio ${L(rr)}$.", L(v), num(v), C(v),
             [f"$\\lvert r\\rvert < 1$, so the series converges.", f"$S_\\infty = \\dfrac{{{a}}}{{1 - ({L(rr)})}}$", f"$= {L(v)}$"], 2)

@ch("sequences", 3)
def sq_sigma(r):
    a, b, N = nz(r, -5, 5), r.randint(-9, 9), r.randint(10, 40)
    v = a * N * (N + 1) // 2 + b * N
    return Q(f"Evaluate $\\displaystyle\\sum_{{r=1}}^{{{N}}} ({L(a * sp.Symbol('r') + b)})$.", str(v), num(v), str(v),
             [f"$\\sum r = \\tfrac12 N(N + 1) = {N * (N + 1) // 2}$, $\\sum 1 = {N}$.", f"$= {a} \\times {N * (N + 1) // 2} + {b} \\times {N}$", f"$= {v}$"], 3)

@ch("sequences", 4)
def sq_gp_n_exceed(r):
    a, rr = r.randint(2, 20), r.choice([R(3, 2), R(5, 4), 2, 3, R(6, 5)])
    T_ = r.choice([1000, 5000, 10000, 100000])
    # smallest n with S_n > T
    nn, s_ = 0, 0
    while s_ <= T_:
        nn += 1; s_ = a * (rr ** nn - 1) / (rr - 1)
    return Q(f"A geometric series has first term ${a}$ and ratio ${L(rr)}$. Find the smallest $n$ for which $S_n > {T_}$.", str(nn), num(nn), str(nn),
             [f"$\\dfrac{{{a}(({L(rr)})^n - 1)}}{{{L(rr - 1)}}} > {T_}$", f"$({L(rr)})^n > {L(1 + T_ * (rr - 1) / a)}$, take logs.", f"$n = {nn}$"], 4)

@ch("sequences", 4)
def sq_periodic(r):
    a = r.choice([2, 3, 5, -2, R(1, 2), 4])
    # u_{n+1} = 1/(1 - u_n) has period 3
    u1 = a
    u2 = 1 / (1 - u1); u3 = 1 / (1 - u2)
    N = r.randint(20, 100)
    tot = (N // 3) * (u1 + u2 + u3) + [0, u1, u1 + u2][N % 3]
    return Q(f"$u_1 = {L(u1)}$ and $u_{{n+1}} = \\dfrac{{1}}{{1 - u_n}}$. Find $\\displaystyle\\sum_{{n=1}}^{{{N}}} u_n$.", L(tot), num(tot), C(tot),
             [f"$u_2 = {L(u2)}$, $u_3 = {L(u3)}$, $u_4 = {L(u1)}$: period 3.", f"One period sums to ${L(u1 + u2 + u3)}$.", f"Total $= {L(tot)}$"], 5)

@ch("sequences", 5)
def sq_telescope(r):
    k = r.choice([1, 2, 3])
    N = r.randint(10, 60)
    rr_ = sp.Symbol("r")
    v = sp.summation(1 / (rr_ * (rr_ + k)), (rr_, 1, N))
    return Q(f"Find $\\displaystyle\\sum_{{r=1}}^{{{N}}} \\dfrac{{1}}{{r(r + {k})}}$ as an exact fraction.", L(v), num(v), C(v),
             [f"$\\dfrac{{1}}{{r(r + {k})}} = \\dfrac{{1}}{{{k}}}\\left(\\dfrac1r - \\dfrac{{1}}{{r + {k}}}\\right)$", "The sum telescopes: most terms cancel.", f"$= {L(v)}$"], 5)

@ch("sequences", 5)
def sq_sum_squares(r):
    a, b = r.randint(5, 20), r.randint(25, 60)
    rr_ = sp.Symbol("r")
    v = sp.summation(rr_ ** 2, (rr_, a, b))
    return Q(f"Evaluate $\\displaystyle\\sum_{{r={a}}}^{{{b}}} r^2$.", str(v), num(v), str(v),
             ["$\\sum_{r=1}^n r^2 = \\tfrac16 n(n + 1)(2n + 1)$", f"Subtract $\\sum_{{r=1}}^{{{a - 1}}}$ from $\\sum_{{r=1}}^{{{b}}}$.", f"$= {v}$"], 4)

# ================================================================ binomial
@ch("binomial", 1)
def bi_coeff(r):
    n_, k = r.randint(4, 10), None
    k = r.randint(1, n_ - 1)
    a, b = r.randint(1, 4), nz(r, -3, 3)
    v = sp.binomial(n_, k) * a ** (n_ - k) * b ** k
    return Q(f"Find the coefficient of $x^{{{k}}}$ in the expansion of $({a} {sgn(b)}x)^{{{n_}}}$.", str(v), num(v), str(v),
             [f"General term $\\binom{{{n_}}}{{r}}{a}^{{{n_}-r}}({b}x)^r$.", f"$r = {k}$: $\\binom{{{n_}}}{{{k}}} \\times {a}^{{{n_ - k}}} \\times ({b})^{{{k}}}$", f"$= {v}$"], 2)

@ch("binomial", 1)
def bi_first3(r):
    n_, b = r.randint(3, 8), nz(r, -4, 4)
    e = sum(sp.binomial(n_, i) * (b * x) ** i for i in range(3))
    return Q(f"Find the first three terms, in ascending powers of $x$, of $(1 {sgn(b)}x)^{{{n_}}}$.", L(e), expr(e), C(e),
             [f"$1 + {n_}({b}x) + \\binom{{{n_}}}{{2}}({b}x)^2$", f"$\\binom{{{n_}}}{{2}} = {sp.binomial(n_, 2)}$", f"$= {L(e)}$"], 2)

@ch("binomial", 2)
def bi_const_term(r):
    n_ = r.choice([4, 6, 8, 10, 12])
    a, b = r.randint(1, 3), nz(r, -3, 3)
    k = n_ // 2
    v = sp.binomial(n_, k) * a ** (n_ - k) * b ** k
    return Q(f"Find the term independent of $x$ in $\\left({a if a > 1 else ''}x {sgn(b)}\\dfrac{{1}}{{x}}\\right)^{{{n_}}}$." .replace("+ 1\\dfrac", "+ \\dfrac").replace("- 1\\dfrac", "- \\dfrac"), str(v), num(v), str(v),
             [f"General term $\\binom{{{n_}}}{{r}}({a}x)^{{{n_}-r}}({b}x^{{-1}})^r$: power of $x$ is ${n_} - 2r$.", f"$r = {k}$", f"$= {v}$"], 3)

@ch("binomial", 2)
def bi_neg(r):
    n_ = r.choice([-1, -2, -3])
    b = nz(r, -4, 4)
    e = sp.series((1 + b * x) ** n_, x, 0, 3).removeO()
    return Q(f"Expand $(1 {sgn(b)}x)^{{{n_}}}$ up to and including the $x^2$ term.", La(e), expr(e), C(e),
             [f"$(1 + u)^n = 1 + nu + \\dfrac{{n(n-1)}}{{2}}u^2 + \\cdots$ with $u = {b}x$, $n = {n_}$.", f"Valid for $\\lvert {b}x\\rvert < 1$.", f"$= {La(e)}$"], 3)

@ch("binomial", 3)
def bi_frac(r):
    p_, q_ = r.choice([(1, 2), (-1, 2), (1, 3), (-1, 3), (3, 2), (2, 3)])
    a, b = r.choice([4, 9, 1, 16]), nz(r, -3, 3)
    n_ = R(p_, q_)
    e = sp.series((a + b * x) ** n_, x, 0, 3).removeO()
    e = sp.nsimplify(sp.expand(e))
    return Q(f"Expand $({a} {sgn(b)}x)^{{{L(n_)}}}$ up to and including the $x^2$ term.", La(e), expr(e), C(e),
             [f"Take out ${a}^{{{L(n_)}}} = {L(sp.Integer(a) ** n_)}$: $(1 + {L(R(b, a))}x)^{{{L(n_)}}}$.", "Use the binomial series for the bracket.", f"$= {La(e)}$"], 4)

@ch("binomial", 3)
def bi_find_n(r):
    n_ = r.randint(5, 14)
    a = nz(r, -3, 3)
    c1 = n_ * a
    return Q(f"In the expansion of $(1 {sgn(a)}x)^n$ the coefficient of $x$ is ${c1}$. Find the coefficient of $x^2$.", str(sp.binomial(n_, 2) * a * a), num(sp.binomial(n_, 2) * a * a), str(sp.binomial(n_, 2) * a * a),
             [f"Coefficient of $x$: ${a}n = {c1}$, so $n = {n_}$.", f"Coefficient of $x^2$: $\\binom{{{n_}}}{{2}}({a})^2$", f"$= {sp.binomial(n_, 2) * a * a}$"], 3)

@ch("binomial", 4)
def bi_approx(r):
    k = r.choice([2, 3, 5, 6, 7, 10, 11])
    # sqrt(1 + 4x) at x small: approximate sqrt(k) using known
    n_, p_ = r.choice([(R(1, 2), 1), (R(-1, 2), 1)])
    xv = R(r.randint(1, 4), 100)
    e = sp.series((1 + 2 * x) ** n_, x, 0, 3).removeO()
    v = e.subs(x, xv)
    return Q(f"Use the expansion of $(1 + 2x)^{{{L(n_)}}}$ up to $x^2$ to estimate $({L(1 + 2 * xv)})^{{{L(n_)}}}$, giving your answer as an exact fraction.", L(v), num(v), C(v),
             [f"$(1 + 2x)^{{{L(n_)}}} \\approx {La(e)}$", f"Put $x = {L(xv)}$.", f"$\\approx {L(v)}$"], 4)

@ch("binomial", 4)
def bi_product(r):
    n_, b = r.randint(4, 8), nz(r, -3, 3)
    c_ = nz(r, -4, 4)
    e = sp.expand((1 + c_ * x) * (1 + b * x) ** n_)
    v = e.coeff(x, 2)
    return Q(f"Find the coefficient of $x^2$ in $(1 {sgn(c_)}x)(1 {sgn(b)}x)^{{{n_}}}$.", str(v), num(v), str(v),
             [f"$(1 + {b}x)^{{{n_}}} = 1 + {n_ * b}x + {sp.binomial(n_, 2) * b * b}x^2 + \\cdots$", f"$x^2$: ${sp.binomial(n_, 2) * b * b} + ({c_})({n_ * b})$", f"$= {v}$"], 4)

@ch("binomial", 5)
def bi_ratio_terms(r):
    n_ = r.randint(6, 15)
    k = r.randint(2, n_ - 2)
    # in (1 + a x)^n, coefficients of x^k and x^{k+1} are equal -> a = (k+1)/(n-k)
    a = R(k + 1, n_ - k)
    return Q(f"In the expansion of $(1 + ax)^{{{n_}}}$ the coefficients of $x^{{{k}}}$ and $x^{{{k + 1}}}$ are equal. Find $a$.", L(a), num(a), C(a),
             [f"$\\binom{{{n_}}}{{{k}}}a^{{{k}}} = \\binom{{{n_}}}{{{k + 1}}}a^{{{k + 1}}}$", f"$a = \\dfrac{{\\binom{{{n_}}}{{{k}}}}}{{\\binom{{{n_}}}{{{k + 1}}}}} = \\dfrac{{{k + 1}}}{{{n_ - k}}}$", f"$a = {L(a)}$"], 5)

@ch("binomial", 5)
def bi_sum_coeffs(r):
    n_, a, b = r.randint(3, 9), r.randint(1, 4), nz(r, -3, 3)
    kind = r.choice(["all", "alt"])
    v = (a + b) ** n_ if kind == "all" else (a - b) ** n_
    return Q(f"Find the {'sum of all the coefficients' if kind == 'all' else 'value of $c_0 - c_1 + c_2 - \\cdots$'} in the expansion $({a} {sgn(b)}x)^{{{n_}}} = c_0 + c_1x + c_2x^2 + \\cdots$.", str(v), num(v), str(v),
             [f"Substitute $x = {1 if kind == 'all' else -1}$ into both sides.", f"$({a} {sgn(b if kind == 'all' else -b)})^{{{n_}}}$", f"$= {v}$"], 4)

# ================================================================ trigonometry
def _deg_set(vals):
    return sset([round(v_, 6) for v_ in vals])

@ch("trig", 1)
def tr_exact(r):
    f, ang, v = r.choice([("\\sin", 30, R(1, 2)), ("\\cos", 60, R(1, 2)), ("\\tan", 45, 1), ("\\sin", 60, S(3) / 2), ("\\cos", 30, S(3) / 2), ("\\tan", 60, S(3)), ("\\tan", 30, S(3) / 3), ("\\sin", 45, S(2) / 2),
                         ("\\sin", 150, R(1, 2)), ("\\cos", 120, -R(1, 2)), ("\\tan", 135, -1), ("\\sin", 210, -R(1, 2)), ("\\cos", 225, -S(2) / 2), ("\\tan", 240, S(3)), ("\\cos", 300, R(1, 2)), ("\\sin", 315, -S(2) / 2)])
    return Q(f"Find the exact value of ${f} {ang}°$.", L(v), num(v), C(v), ["Use the reference angle and the CAST diagram (or the unit circle).", "Decide the sign from the quadrant.", f"$= {L(v)}$"], 1)

@ch("trig", 1)
def tr_basic_eq(r):
    f = r.choice(["sin", "cos"])
    v = r.choice([0.2, 0.3, 0.4, 0.6, 0.7, 0.8, -0.3, -0.5, -0.6])
    base = math.degrees(math.asin(v) if f == "sin" else math.acos(v))
    sols = [(base) % 360, (180 - base) % 360] if f == "sin" else [base % 360, (360 - base) % 360]
    sols = sorted(set(round(s_, 1) for s_ in sols))
    return Q(f"Solve $\\{f}\\theta = {v}$ for $0° \\le \\theta < 360°$, giving answers to 1 d.p.", ", ".join(f"{s_}°" for s_ in sols), sset([num(s_, tol=0.06) for s_ in sols]), ", ".join(str(s_) for s_ in sols),
             [f"Principal value $\\{f}^{{-1}}({v}) = {base:.1f}°$.", f"Use the symmetry of the {f} graph for the second solution.", ", ".join(f"${s_}°$" for s_ in sols)], 3)

@ch("trig", 2)
def tr_cosine_rule(r):
    a, b = r.randint(3, 15), r.randint(3, 15)
    C_ = r.choice([40, 50, 60, 70, 80, 100, 110, 120, 130])
    c2 = a * a + b * b - 2 * a * b * math.cos(math.radians(C_))
    v = math.sqrt(c2)
    return Q(f"In triangle $ABC$, $a = {a}$ cm, $b = {b}$ cm and $C = {C_}°$. Find $c$ to 3 s.f.", fmt(v), num(v, tol=0.005 * v), fmt(v),
             ["Cosine rule: $c^2 = a^2 + b^2 - 2ab\\cos C$.", f"$c^2 = {a * a} + {b * b} - {2 * a * b}\\cos{C_}° = {c2:.3f}$", f"$c = {fmt(v)}$ cm"], 3)

@ch("trig", 2)
def tr_quad_eq(r):
    # 2 sin^2 - (..) sin + .. = 0 with nice roots
    r1, r2 = r.choice([(R(1, 2), 1), (R(1, 2), -1), (-R(1, 2), 1), (R(1, 2), 2), (-R(1, 2), 3), (0, R(1, 2)), (0, -R(1, 2))])
    f = r.choice(["sin", "cos"])
    poly = sp.expand(2 * (y - r1) * (y - r2))
    sols = set()
    for rv in (r1, r2):
        if abs(rv) <= 1:
            b0 = math.degrees(math.asin(rv) if f == "sin" else math.acos(rv))
            cand = [b0, 180 - b0] if f == "sin" else [b0, 360 - b0]
            sols |= {round(c % 360, 6) for c in cand}
    sols = sorted(sols)
    tex = L(poly).replace("y", f"\\{f}\\theta").replace(f"\\{f}\\theta^{{2}}", f"\\{f}^2\\theta")
    return Q(f"Solve ${tex} = 0$ for $0° \\le \\theta < 360°$.", ", ".join(f"{fmt(s_, 4)}°" for s_ in sols), sset(sols), ", ".join(fmt(s_, 4) for s_ in sols),
             [f"Factorise as a quadratic in $\\{f}\\theta$: roots ${L(r1)}$ and ${L(r2)}$.", "Reject any value outside $[-1, 1]$.", ", ".join(f"${fmt(s_, 4)}°$" for s_ in sols)], 4)

@ch("trig", 3)
def tr_harmonic(r):
    a, b = r.choice([(3, 4), (4, 3), (5, 12), (12, 5), (1, 1), (1, 3), (2, 1), (8, 15), (7, 24)])
    Rv = S(a * a + b * b)
    k = r.choice(["max", "min"])
    c_ = r.randint(1, 9)
    v = c_ + Rv if k == "max" else c_ - Rv
    return Q(f"Find the {'maximum' if k == 'max' else 'minimum'} value of ${c_} + {a if a > 1 else ''}\\sin\\theta + {b if b > 1 else ''}\\cos\\theta$.", L(v), num(v), C(v),
             [f"$a\\sin\\theta + b\\cos\\theta = R\\sin(\\theta + \\alpha)$ with $R = \\sqrt{{{a}^2 + {b}^2}} = {L(Rv)}$.", f"$\\sin$ ranges from $-1$ to $1$.", f"{'Maximum' if k == 'max' else 'Minimum'} $= {L(v)}$"], 3)

@ch("trig", 3)
def tr_double(r):
    s_n, h_ = r.choice([(3, 5), (5, 13), (8, 17), (7, 25), (1, 3), (2, 3), (1, 4)])
    sn = R(s_n, h_)
    cs = S(1 - sn ** 2)
    quad = r.choice([1, 2])
    if quad == 2: cs = -cs
    k = r.choice(["sin", "cos", "tan"])
    v = {"sin": 2 * sn * cs, "cos": 1 - 2 * sn ** 2, "tan": sp.simplify(2 * (sn / cs) / (1 - (sn / cs) ** 2))}[k]
    v = sp.nsimplify(sp.simplify(v))
    return Q(f"Given $\\sin A = {L(sn)}$ and $A$ is {'acute' if quad == 1 else 'obtuse'}, find the exact value of $\\{k} 2A$.", L(v), num(v), C(v),
             [f"$\\cos A = {L(cs)}$ ({'positive' if quad == 1 else 'negative'} in this quadrant).", {"sin": "$\\sin 2A = 2\\sin A\\cos A$", "cos": "$\\cos 2A = 1 - 2\\sin^2A$", "tan": "$\\tan 2A = \\dfrac{2\\tan A}{1 - \\tan^2A}$"}[k], f"$= {L(v)}$"], 4)

@ch("trig", 4)
def tr_rsin_solve(r):
    a, b = r.choice([(3, 4), (4, 3), (5, 12), (12, 5), (8, 15)])
    Rv = math.hypot(a, b)
    k = r.choice([1, 2, 3, 4]) * r.choice([1, -1])
    if abs(k) >= Rv: return None
    alpha = math.degrees(math.atan2(b, a))
    base = math.degrees(math.asin(k / Rv))
    sols = sorted({round((c - alpha) % 360, 6) for c in (base, 180 - base)})
    return Q(f"Solve ${a}\\sin\\theta + {b}\\cos\\theta = {k}$ for $0° \\le \\theta < 360°$, giving answers to 1 d.p.", ", ".join(f"{s_:.1f}°" for s_ in sols), sset([num(s_, tol=0.06) for s_ in sols]), ", ".join(f"{s_:.1f}" for s_ in sols),
             [f"$= {fmt(Rv)}\\sin(\\theta + {alpha:.2f}°)$", f"$\\sin(\\theta + {alpha:.2f}°) = {k}/{fmt(Rv)}$", ", ".join(f"${s_:.1f}°$" for s_ in sols)], 5)

@ch("trig", 4)
def tr_identity_value(r):
    t_ = r.choice([2, 3, R(1, 2), R(1, 3), 4, R(3, 4)])
    k = r.choice(["sec2", "cot", "cosec2", "sin2"])
    v = {"sec2": 1 + t_ ** 2, "cot": 1 / t_, "cosec2": 1 + 1 / t_ ** 2, "sin2": 2 * t_ / (1 + t_ ** 2)}[k]
    lab = {"sec2": "\\sec^2\\theta", "cot": "\\cot\\theta", "cosec2": "\\operatorname{cosec}^2\\theta", "sin2": "\\sin 2\\theta"}[k]
    return Q(f"Given $\\tan\\theta = {L(t_)}$, find the exact value of ${lab}$.", L(v), num(v), C(v),
             ["Use $1 + \\tan^2\\theta = \\sec^2\\theta$, $1 + \\cot^2\\theta = \\operatorname{cosec}^2\\theta$ or $\\sin 2\\theta = \\dfrac{2\\tan\\theta}{1 + \\tan^2\\theta}$.", f"Substitute $\\tan\\theta = {L(t_)}$.", f"$= {L(v)}$"], 3)

@ch("trig", 5)
def tr_sum_squares(r):
    N = r.choice([89, 90, 44, 45, 179, 180])
    # sum_{k=1}^{N} sin^2(k deg)
    v = sum(sp.Rational(1, 1) * 0 for _ in range(1))
    tot = sum(math.sin(math.radians(k)) ** 2 for k in range(1, N + 1))
    v = sp.nsimplify(round(tot * 2) / 2)
    return Q(f"Find the exact value of $\\sin^2 1° + \\sin^2 2° + \\cdots + \\sin^2 {N}°$.", L(v), num(v), C(v),
             ["Pair $\\sin^2 k° + \\sin^2(90° - k°) = \\sin^2 k° + \\cos^2 k° = 1$ (and use symmetry about 90°).", "Count the pairs and any unpaired terms ($\\sin^2 45° = \\tfrac12$, $\\sin^2 90° = 1$).", f"$= {L(v)}$"], 5)

@ch("trig", 5)
def tr_product_identity(r):
    a = r.choice([10, 20, 40])
    # sin a sin(60-a) sin(60+a) = sin(3a)/4
    v = sp.nsimplify(round(math.sin(math.radians(3 * a)) / 4, 12))
    v = {10: R(1, 8), 20: S(3) / 8, 40: S(3) / 8}[a] if a in (10, 20, 40) else v
    if a == 40: v = -S(3) / 8 * -1
    return Q(f"Use $\\sin\\theta\\sin(60° - \\theta)\\sin(60° + \\theta) = \\tfrac14\\sin 3\\theta$ to find the exact value of $\\sin {a}°\\sin {60 - a if 60 - a > 0 else a - 60}°\\sin {60 + a}°$.", L(v), num(v), C(v),
             [f"Put $\\theta = {a}°$." + (" Note $\\sin(-20°) = -\\sin 20°$." if a > 60 else ""), f"$\\tfrac14\\sin {3 * a}°$", f"$= {L(v)}$"], 4)

# ================================================================ exponentials and logarithms
@ch("explog", 1)
def el_log_eval(r):
    b = r.choice([2, 3, 5, 10])
    k = r.randint(-3, 5)
    v = k
    arg = sp.Integer(b) ** k
    return Q(f"Evaluate $\\log_{{{b}}} {L(arg)}$.", str(v), num(v), str(v), [f"${L(arg)} = {b}^{{{k}}}$.", "$\\log_b b^k = k$", f"$= {k}$"], 1)

@ch("explog", 1)
def el_solve_exp(r):
    b, c_ = r.choice([2, 3, 5, 7]), r.randint(5, 90)
    if math.log(c_, b).is_integer(): return None
    v = math.log(c_) / math.log(b)
    return Q(f"Solve ${b}^x = {c_}$, giving $x$ to 3 s.f.", fmt(v), num(v, tol=0.005 * abs(v) + 1e-9), fmt(v), ["Take logs of both sides.", f"$x = \\dfrac{{\\ln {c_}}}{{\\ln {b}}}$", f"$x = {fmt(v)}$"], 2)

@ch("explog", 2)
def el_combine(r):
    a, b, c_ = r.randint(2, 9), r.randint(2, 9), r.randint(2, 6)
    v = sp.log(sp.Integer(a) * b / c_ ** 2)
    return Q(f"Write $\\ln {a} + \\ln {b} - 2\\ln {c_}$ as a single logarithm.", f"\\ln {L(R(a * b, c_ * c_))}", num(v), f"ln({C(R(a * b, c_ * c_))})",
             ["$\\ln a + \\ln b = \\ln ab$, $k\\ln a = \\ln a^k$, $\\ln a - \\ln b = \\ln\\frac ab$.", f"$= \\ln\\dfrac{{{a * b}}}{{{c_ * c_}}}$", f"$= \\ln {L(R(a * b, c_ * c_))}$"], 2)

@ch("explog", 2)
def el_log_eq(r):
    b = r.choice([2, 3, 5])
    p_ = r.randint(1, 3)
    a = r.randint(1, 6)
    # log_b(x) + log_b(x + a) = p -> x(x + a) = b^p
    sols = [s_ for s_ in sp.solve(x * (x + a) - b ** p_, x) if s_.is_real and s_ > 0]
    if not sols: return None
    v = sols[0]
    return Q(f"Solve $\\log_{{{b}}} x + \\log_{{{b}}}(x + {a}) = {p_}$.", f"x = {L(v)}", num(v), C(v),
             [f"Combine: $\\log_{{{b}}} x(x + {a}) = {p_}$, so $x^2 + {a}x = {b ** p_}$.", "Solve the quadratic and reject the negative root (log of a negative is undefined).", f"$x = {L(v)}$"], 4)

@ch("explog", 3)
def el_model(r):
    P0, k = r.choice([50, 100, 200, 500, 1000]), r.choice([0.02, 0.05, 0.08, 0.1, 0.15, 0.2])
    m_ = r.choice([2, 3, 5, 10])
    v = math.log(m_) / k
    return Q(f"A population is modelled by $P = {P0}e^{{{k}t}}$. Find, to 3 s.f., how long it takes to become ${m_}$ times as large.", fmt(v), num(v, tol=0.005 * v), fmt(v),
             [f"${P0}e^{{{k}t}} = {m_ * P0}$, so $e^{{{k}t}} = {m_}$.", f"$t = \\dfrac{{\\ln {m_}}}{{{k}}}$", f"$t = {fmt(v)}$"], 3)

@ch("explog", 3)
def el_change_base(r):
    a, b = r.choice([(4, 8), (8, 16), (9, 27), (27, 81), (16, 32), (25, 125), (4, 32), (8, 4), (32, 16)])
    v = sp.log(b) / sp.log(a)
    v = sp.nsimplify(float(v))
    return Q(f"Evaluate $\\log_{{{a}}} {b}$ exactly.", L(v), num(v), C(v), ["Write both as powers of the same prime.", f"$\\log_{{{a}}}{b} = \\dfrac{{\\log {b}}}{{\\log {a}}}$", f"$= {L(v)}$"], 3)

@ch("explog", 4)
def el_linearise(r):
    a, n_ = r.choice([2, 3, 4, 5, 0.5, 1.5]), r.choice([2, 3, 0.5, 1.5, -1, 2.5])
    # log y = log a + n log x ; given gradient and intercept
    c_ = math.log10(a)
    return Q(f"A graph of $\\log_{{10}} y$ against $\\log_{{10}} x$ is a straight line with gradient ${fmt(n_)}$ and intercept ${c_:.4f}$. Find $y$ when $x = 4$, to 3 s.f.", fmt(a * 4 ** n_), num(a * 4 ** n_, tol=0.005 * a * 4 ** n_), fmt(a * 4 ** n_),
             [f"$y = ax^n$ with $n = {fmt(n_)}$ and $a = 10^{{{c_:.4f}}} = {fmt(a)}$.", f"$y = {fmt(a)} \\times 4^{{{fmt(n_)}}}$", f"$y = {fmt(a * 4 ** n_)}$"], 4)

@ch("explog", 4)
def el_ln_quad(r):
    p_, q_ = r.sample([1, 2, 3, 4, 5, 6], 2)
    # e^{2x} - (p+q) e^x + pq = 0
    sols = sorted([sp.log(p_), sp.log(q_)], key=float)
    return Q(f"Solve $e^{{2x}} - {p_ + q_}e^x + {p_ * q_} = 0$, giving exact answers.", ", ".join(L(s_) for s_ in sols), sset([float(s_) for s_ in sols]), ", ".join(f"x = {C(s_)}" for s_ in sols),
             ["Let $u = e^x$.", f"$(u - {p_})(u - {q_}) = 0$", f"$x = {', '.join(L(s_) for s_ in sols)}$"], 3)

@ch("explog", 5)
def el_simul_logs(r):
    xv, yv = r.choice([2, 4, 8, 3, 9, 5]), r.choice([2, 4, 8, 3, 9, 5])
    b = r.choice([2, 3])
    if not (math.log(xv, b).is_integer() and math.log(yv, b).is_integer()): return None
    s1 = int(round(math.log(xv * yv, b))); s2 = int(round(math.log(xv / yv, b)))
    return Q(f"Solve the simultaneous equations $\\log_{{{b}}}(xy) = {s1}$ and $\\log_{{{b}}}\\left(\\dfrac xy\\right) = {s2}$, giving $(x, y)$.", f"({xv}, {yv})", tup([xv, yv]), f"({xv}, {yv})",
             [f"$\\log_{{{b}}}x + \\log_{{{b}}}y = {s1}$ and $\\log_{{{b}}}x - \\log_{{{b}}}y = {s2}$.", f"Add: $\\log_{{{b}}}x = {(s1 + s2) // 2}$.", f"$x = {xv}$, $y = {yv}$"], 5)

@ch("explog", 5)
def el_compare(r):
    a, b, c_, d = r.randint(2, 9), r.randint(10, 60), r.randint(2, 9), r.randint(10, 60)
    if a == c_ or a ** b == c_ ** d: return None
    bigger = f"{a}^{{{b}}}" if b * math.log(a) > d * math.log(c_) else f"{c_}^{{{d}}}"
    ans_v = 1 if b * math.log(a) > d * math.log(c_) else 2
    return Q(f"Without a calculator, decide which is larger: (1) ${a}^{{{b}}}$ or (2) ${c_}^{{{d}}}$. Answer 1 or 2.", str(ans_v), num(ans_v), str(ans_v),
             ["Compare the logarithms: $b\\ln a$ against $d\\ln c$.", f"${b}\\ln {a} \\approx {b * math.log(a):.2f}$ and ${d}\\ln {c_} \\approx {d * math.log(c_):.2f}$.", f"${bigger}$ is larger: ({ans_v})"], 4)
