"""Extra challenge templates that widen the topics and levels whose first templates had too few distinct questions."""
import math
from math import gcd, comb, factorial
from .base import *
from .t_more import _zt

R = sp.Rational
S = sp.sqrt
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]


def _lcm(a, b):
    return a * b // gcd(a, b)


# ================================================================ algebra 4-5
@ch("algebra", 4)
def al4_surd_eq(r):
    x0, c_ = r.randint(-3, 12), r.randint(-4, 6)
    if x0 <= c_: return None
    a = nz(r, -5, 6)
    b = (x0 - c_) ** 2 - a * x0
    sols = [s_ for s_ in sp.solve(sp.Eq(a * x + b, (x - c_) ** 2), x) if s_.is_real and s_ >= c_ and a * s_ + b >= 0]
    if not sols: return None
    sols = sorted(set(sols))
    return Q(f"Solve $\\sqrt{{{L(a * x + b)}}} = {L(x - c_)}$.", ", ".join(f"x = {L(s_)}" for s_ in sols), sset([num(s_) for s_ in sols]), ", ".join(C(s_) for s_ in sols),
             [f"Square both sides: ${L(a * x + b)} = {L(sp.expand((x - c_) ** 2))}$.", "Solve the quadratic, then check each root in the original equation (the right-hand side must be $\\ge 0$).", ", ".join(f"$x = {L(s_)}$" for s_ in sols)], 5)

@ch("algebra", 4)
def al4_simul(r):
    x1, y1 = r.randint(-6, 8), r.randint(-6, 8)
    a, b = nz(r, -3, 4), nz(r, -3, 4)
    c_ = a * x1 + b * y1
    k = r.choice(["sq", "xy"])
    rhs = x1 * x1 + y1 * y1 if k == "sq" else x1 * y1
    second = sp.Eq(x ** 2 + y ** 2, rhs) if k == "sq" else sp.Eq(x * y, rhs)
    sol = sp.solve([sp.Eq(a * x + b * y, c_), second], [x, y], dict=True)
    xs = sorted({s_[x] for s_ in sol if s_[x].is_real})
    if len(xs) < 1 or any(not s_.is_rational for s_ in xs): return None
    sec_tex = f"x^2 + y^2 = {rhs}" if k == "sq" else f"xy = {rhs}"
    return Q(f"Solve the simultaneous equations ${L(a * x + b * y)} = {c_}$ and ${sec_tex}$. Give the possible values of $x$.", ", ".join(L(s_) for s_ in xs), sset([num(s_) for s_ in xs]), ", ".join(C(s_) for s_ in xs),
             ["Rearrange the linear equation for one variable.", "Substitute into the second equation and solve the quadratic.", "$x = " + ",\\ ".join(L(s_) for s_ in xs) + "$"], 5)

@ch("algebra", 4)
def al4_log_index(r):
    a, b = r.sample([2, 3, 5, 6, 7], 2)
    c_ = nz(r, -4, 5)
    v = c_ * math.log(b) / (math.log(a) - math.log(b))
    return Q(f"Solve ${a}^x = {b}^{{x {sgn(c_)}}}$, giving $x$ to 3 s.f.", fmt(v), num(v, tol=abs(v) * 0.005 + 1e-4), fmt(v),
             ["Take logs of both sides.", f"$x\\ln {a} = (x {sgn(c_)})\\ln {b}$, so $x(\\ln {a} - \\ln {b}) = {c_}\\ln {b}$.", f"$x = {fmt(v)}$"], 4)

@ch("algebra", 5)
def al5_sqrt_surd(r):
    a, b, c_ = r.randint(1, 9), r.randint(1, 6), r.choice([2, 3, 5, 6, 7, 10])
    P, Qv = a * a + b * b * c_, 2 * a * b
    v = a + b * S(c_)
    return Q(f"Find $\\sqrt{{{P} + {Qv}\\sqrt{{{c_}}}}}$ in the form $p + q\\sqrt{{{c_}}}$ with $p, q$ positive integers.", L(v), num(v), C(v),
             [f"$(p + q\\sqrt{{{c_}}})^2 = p^2 + {c_}q^2 + 2pq\\sqrt{{{c_}}}$.", f"So $p^2 + {c_}q^2 = {P}$ and $pq = {a * b}$.", f"$= {L(v)}$"], 5)

@ch("algebra", 5)
def al5_vieta(r):
    s_, p_ = nz(r, -7, 8), nz(r, -6, 9)
    k = r.choice(["cube", "four", "recip2", "diffsq"])
    a2 = s_ * s_ - 2 * p_
    v = {"cube": s_ ** 3 - 3 * p_ * s_, "four": a2 * a2 - 2 * p_ * p_, "recip2": R(a2, p_ * p_), "diffsq": s_ * s_ - 4 * p_}[k]
    lab = {"cube": "\\alpha^3 + \\beta^3", "four": "\\alpha^4 + \\beta^4", "recip2": "\\dfrac{1}{\\alpha^2} + \\dfrac{1}{\\beta^2}", "diffsq": "(\\alpha - \\beta)^2"}[k]
    return Q(f"The roots of $x^2 {sgn(-s_)}x {sgn(p_)} = 0$ are $\\alpha$ and $\\beta$. Without solving, find ${lab}$.", L(v), num(v), C(v),
             [f"$\\alpha + \\beta = {s_}$ and $\\alpha\\beta = {p_}$.", "Write the expression in terms of $\\alpha + \\beta$ and $\\alpha\\beta$; e.g. $\\alpha^2 + \\beta^2 = (\\alpha + \\beta)^2 - 2\\alpha\\beta$.", f"$= {L(v)}$"], 5)


# ================================================================ trig 1, 4, 5
@ch("trig", 1)
def tr1_convert(r):
    p_, q_ = r.randint(1, 23), r.choice([2, 3, 4, 5, 6, 9, 10, 12, 18])
    if gcd(p_, q_) != 1: return None
    deg = R(180 * p_, q_)
    return Q(f"Convert $\\dfrac{{{p_ if p_ > 1 else ''}\\pi}}{{{q_}}}$ radians to degrees.", f"{L(deg)}°", num(deg), C(deg), ["$\\pi$ radians $= 180°$.", f"$\\dfrac{{{p_}}}{{{q_}}} \\times 180$", f"$= {L(deg)}°$"], 1)

@ch("trig", 1)
def tr1_area(r):
    a, b, C_ = r.randint(3, 20), r.randint(3, 20), r.choice(range(20, 161, 5))
    v = 0.5 * a * b * math.sin(math.radians(C_))
    return Q(f"Find the area of a triangle with sides ${a}$ cm and ${b}$ cm enclosing an angle of ${C_}°$. Give your answer to 3 s.f.", f"{fmt(v)} cm²", num(v, tol=v * 0.005), fmt(v),
             ["Area $= \\tfrac12 ab\\sin C$.", f"$= \\tfrac12 \\times {a} \\times {b} \\times \\sin {C_}°$", f"$= {fmt(v)}$ cm²"], 2)

@ch("trig", 1)
def tr1_arc(r):
    rad, th = r.randint(2, 25), r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5, 1.8, 2.1, 2.5])
    k = r.choice(["arc", "sector"])
    v = rad * th if k == "arc" else 0.5 * rad * rad * th
    return Q(f"A sector has radius ${rad}$ cm and angle ${th}$ radians. Find its {'arc length' if k == 'arc' else 'area'}.", fmt(v, 4), num(v, tol=1e-6 + v * 0.001), fmt(v, 4),
             ["Arc $s = r\\theta$, area $A = \\tfrac12 r^2\\theta$ (θ in radians).", f"$r = {rad}$, $\\theta = {th}$", f"$= {fmt(v, 4)}$"], 1)

@ch("trig", 4)
def tr4_shifted(r):
    f = r.choice(["sin", "cos", "tan"])
    a = r.choice(range(10, 81, 5))
    k = r.choice([0.2, 0.3, 0.4, 0.6, 0.7, 0.8, -0.2, -0.4, -0.7, 1.5, 2, -1.2]) if f == "tan" else r.choice([0.2, 0.3, 0.4, 0.6, 0.7, 0.8, -0.2, -0.4, -0.7])
    m = r.choice([1, 2])
    inv = {"sin": math.asin, "cos": math.acos, "tan": math.atan}[f]
    b0 = math.degrees(inv(k))
    base = {"sin": [b0, 180 - b0], "cos": [b0, -b0], "tan": [b0]}[f]
    per = 180 if f == "tan" else 360
    sols = set()
    for b_ in base:
        for j in range(-4, 8):
            th = (b_ + j * per - a) / m
            if -1e-9 <= th < 360 - 1e-9: sols.add(round(th, 6))
    sols = sorted(sols)
    arg = f"{'2' if m == 2 else ''}\\theta + {a}°"
    return Q(f"Solve $\\{f}({arg}) = {k}$ for $0° \\le \\theta < 360°$, giving answers to 1 d.p.", ", ".join(f"{s_:.1f}°" for s_ in sols), sset([num(s_, tol=0.06) for s_ in sols]), ", ".join(f"{s_:.1f}" for s_ in sols),
             [f"Let $u = {arg}$; its range is ${a}° \\le u < {360 * m + a}°$.", f"Principal value ${b0:.2f}°$; list every solution for $u$ in that range.", "$\\theta = " + ",\\ ".join(f"{s_:.1f}°" for s_ in sols) + "$"], 5)

@ch("trig", 4)
def tr4_cos2_quad(r):
    r1 = r.choice([R(1, 2), -R(1, 2), R(1, 3), -R(1, 3), R(1, 4), -R(1, 4), R(2, 3), -R(2, 3), R(3, 4), -R(3, 4), 0])
    r2 = r.choice([2, -2, 3, -3, R(3, 2), -R(3, 2)])
    f = r.choice(["sin", "cos"])
    # 2 s^2 - ... written using cos 2θ: cos2θ = 1 - 2 sin^2 or 2cos^2 - 1
    A = r.choice([1, 2, 3])
    poly = sp.expand(A * (y - r1) * (y - r2))   # in s = sin or cos
    a2, a1, a0 = [poly.coeff(y, k) for k in (2, 1, 0)]
    # a2 s^2 = -a2/2 (cos2θ - 1) for sin; a2/2 (cos2θ + 1) for cos
    if f == "sin":
        cc, const = -a2 / 2, a0 + a2 / 2
    else:
        cc, const = a2 / 2, a0 - a2 / 2
    if cc.q != 1 or const.q != 1 or a1 == 0: return None
    lead = "" if cc == 1 else "-" if cc == -1 else L(cc)
    mid = (" + " if a1 > 0 else " - ") + ("" if abs(a1) == 1 else L(abs(a1)))
    lhs = f"{lead}\\cos 2\\theta{mid}\\{f}\\theta" + ("" if const == 0 else f" {sgn(const)}")
    b0 = math.degrees(math.asin(r1) if f == "sin" else math.acos(r1))
    cand = [b0, 180 - b0] if f == "sin" else [b0, 360 - b0]
    sols = sorted({round(c % 360, 6) for c in cand})
    return Q(f"Solve ${lhs} = 0$ for $0° \\le \\theta < 360°$, giving answers to 1 d.p. where not exact.", ", ".join(f"{fmt(s_, 4)}°" for s_ in sols), sset([num(s_, tol=0.06) for s_ in sols]), ", ".join(fmt(s_, 4) for s_ in sols),
             [f"Use $\\cos 2\\theta = {'1 - 2\\sin^2\\theta' if f == 'sin' else '2\\cos^2\\theta - 1'}$ to get a quadratic in $\\{f}\\theta$: ${L(poly).replace('y', f'\\{f}\\theta')} = 0$.", f"$\\{f}\\theta = {L(r1)}$ or ${L(r2)}$ (impossible).", "$\\theta = " + ",\\ ".join(f"{fmt(s_, 4)}°" for s_ in sols) + "$"], 5)

@ch("trig", 5)
def tr5_compound(r):
    t1, t2 = r.choice(TRIPLES), r.choice(TRIPLES)
    fA = r.choice(["sin", "cos", "tan"])
    fB = r.choice(["sin", "cos", "tan"])
    sA, cA = R(t1[0], t1[2]), R(t1[1], t1[2])
    sB, cB = R(t2[0], t2[2]), R(t2[1], t2[2])
    k = r.choice(["sin+", "sin-", "cos+", "cos-", "tan+", "tan-"])
    giv = lambda f_, s, c: {"sin": s, "cos": c, "tan": s / c}[f_]
    v = {"sin+": sA * cB + cA * sB, "sin-": sA * cB - cA * sB, "cos+": cA * cB - sA * sB, "cos-": cA * cB + sA * sB,
         "tan+": (sA / cA + sB / cB) / (1 - sA * sB / (cA * cB)) if sA * sB != cA * cB else None, "tan-": (sA / cA - sB / cB) / (1 + sA * sB / (cA * cB))}[k]
    if v is None: return None
    lab = f"\\{k[:3]}(A {k[3]} B)"
    return Q(f"$A$ and $B$ are acute with $\\{fA} A = {L(giv(fA, sA, cA))}$ and $\\{fB} B = {L(giv(fB, sB, cB))}$. Find the exact value of ${lab}$.", L(v), num(v), C(v),
             [f"Draw right-angled triangles: $\\sin A = {L(sA)}$, $\\cos A = {L(cA)}$, $\\sin B = {L(sB)}$, $\\cos B = {L(cB)}$.", "Apply the compound-angle formula.", f"$= {L(v)}$"], 6)

@ch("trig", 5)
def tr5_rad_harmonic(r):
    a, b = nz(r, -6, 7), nz(r, -6, 7)
    Rv = math.hypot(a, b)
    c_ = r.choice([-3, -2, -1, 1, 2, 3, 0.5, 1.5, -1.5, 2.5, 4])
    if abs(c_) >= Rv: return None
    al = math.atan2(b, a)   # a sin x + b cos x = R sin(x + al)
    b0 = math.asin(c_ / Rv)
    sols = set()
    for base in (b0, math.pi - b0):
        for j in range(-3, 4):
            v_ = base + 2 * math.pi * j - al
            if -1e-9 <= v_ < 2 * math.pi - 1e-9: sols.add(round(v_, 6))
    sols = sorted(sols)
    return Q(f"Solve ${a}\\sin x {sgn(b)}\\cos x = {c_}$ for $0 \\le x < 2\\pi$, giving answers in radians to 3 s.f.".replace("1\\sin", "\\sin").replace(" 1\\cos", " \\cos"), ", ".join(fmt(s_) for s_ in sols), sset([num(s_, tol=0.006 * max(1, s_)) for s_ in sols]), ", ".join(fmt(s_) for s_ in sols),
             [f"Write as $R\\sin(x + \\alpha)$ with $R = \\sqrt{{{a * a + b * b}}}$ and $\\alpha = {al:.4f}$.", f"$\\sin(x + \\alpha) = {c_}/{Rv:.4f}$; find every value of $x + \\alpha$ in the shifted range.", "$x = " + ",\\ ".join(fmt(s_) for s_ in sols) + "$"], 6)


# ================================================================ exponentials and logs 4
@ch("explog", 4)
def el4_log_sum(r):
    b, k = r.choice([(2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (2, 6), (5, 2), (6, 2), (10, 2), (2, 7)])
    N = b ** k
    divs = [d for d in range(1, int(math.isqrt(N)) + 1) if N % d == 0 and d * d != N]
    m = r.choice(divs)
    n_ = N // m
    a = r.randint(-5, 6)
    x0 = m - a
    c_ = n_ - x0
    sols = [s_ for s_ in sp.solve(sp.Eq((x + a) * (x + c_), N), x) if s_.is_real and s_ + a > 0 and s_ + c_ > 0]
    if not sols: return None
    return Q(f"Solve $\\log_{{{b}}}({L(x + a)}) + \\log_{{{b}}}({L(x + c_)}) = {k}$.", ", ".join(f"x = {L(s_)}" for s_ in sols), sset([num(s_) for s_ in sols]), ", ".join(C(s_) for s_ in sols),
             [f"Combine: $\\log_{{{b}}}[({L(x + a)})({L(x + c_)})] = {k}$, so the product is ${b}^{{{k}}} = {N}$.", f"Solve ${L(sp.expand((x + a) * (x + c_) - N))} = 0$.", "Reject any root that makes a log argument non-positive: " + ", ".join(f"$x = {L(s_)}$" for s_ in sols)], 5)

@ch("explog", 4)
def el4_model(r):
    A = r.choice([50, 80, 100, 120, 200, 250, 400, 500, 1000])
    t1 = r.randint(2, 9)
    g = r.choice([1.3, 1.5, 1.8, 2.2, 2.5, 3, 0.8, 0.7, 0.6, 0.5, 0.4])
    N1 = round(A * g)
    k = math.log(N1 / A) / t1
    target = round(A * g ** r.choice([1.6, 2.3, 2.8, 3.5]))
    if target == A or target <= 0: return None
    T_ = math.log(target / A) / k
    return Q(f"A quantity is modelled by $N = Ae^{{kt}}$. When $t = 0$, $N = {A}$; when $t = {t1}$, $N = {N1}$. Find the value of $t$ when $N = {target}$, to 3 s.f.", fmt(T_), num(T_, tol=abs(T_) * 0.005), fmt(T_),
             [f"$A = {A}$; $k = \\tfrac{{1}}{{{t1}}}\\ln\\tfrac{{{N1}}}{{{A}}} = {k:.5f}$.", f"${target} = {A}e^{{kt}} \\Rightarrow t = \\dfrac{{\\ln({target}/{A})}}{{k}}$", f"$t = {fmt(T_)}$"], 5)


# ================================================================ differentiation 5
@ch("differentiation", 5)
def d5_param_second(r):
    a, b, c_, d = nz(r, 1, 4), r.randint(-3, 3), nz(r, -3, 4), r.randint(-4, 4)
    t0 = nz(r, -3, 4)
    t = sp.Symbol("t")
    X, Y = a * t ** 2 + b * t, c_ * t ** 3 + d * t
    dydx = sp.diff(Y, t) / sp.diff(X, t)
    d2 = sp.diff(dydx, t) / sp.diff(X, t)
    if sp.diff(X, t).subs(t, t0) == 0: return None
    v = sp.simplify(d2.subs(t, t0))
    return Q(f"A curve is given by $x = {L(X)}$, $y = {L(Y)}$. Find $\\dfrac{{d^2y}}{{dx^2}}$ at $t = {t0}$.", L(v), num(v), C(v),
             [f"$\\dfrac{{dy}}{{dx}} = \\dfrac{{{L(sp.diff(Y, t))}}}{{{L(sp.diff(X, t))}}}$.", "$\\dfrac{d^2y}{dx^2} = \\dfrac{d}{dt}\\left(\\dfrac{dy}{dx}\\right) \\div \\dfrac{dx}{dt}$.", f"At $t = {t0}$: ${L(v)}$"], 6)

@ch("differentiation", 5)
def d5_nth_derivative(r):
    m, a, n_ = r.randint(1, 4), nz(r, -4, 5), r.randint(3, 9)
    f = x ** m * sp.exp(a * x)
    v = sp.diff(f, x, n_).subs(x, 0)
    if v == 0: return None
    return Q(f"Find the value of $\\dfrac{{d^{{{n_}}}}}{{dx^{{{n_}}}}}\\left({L(f)}\\right)$ at $x = 0$.", L(v), num(v), C(v),
             ["Use Leibniz's rule, or the Maclaurin series: the coefficient of $x^n$ is $f^{(n)}(0)/n!$.", f"${L(f)} = \\sum_k \\dfrac{{{a}^k}}{{k!}}x^{{k + {m}}}$; pick the term with $x^{{{n_}}}$.", f"$= {L(v)}$"], 6)

@ch("differentiation", 5)
def d5_implicit_second(r):
    a, b, c_ = nz(r, 1, 5), nz(r, 1, 5), r.randint(1, 6)
    x0, y0 = nz(r, -3, 4), nz(r, -3, 4)
    k = a * x0 ** 2 + b * y0 ** 2 + c_ * x0 * y0
    F = a * x ** 2 + b * y ** 2 + c_ * x * y - k
    Fx, Fy = sp.diff(F, x), sp.diff(F, y)
    if Fy.subs({x: x0, y: y0}) == 0: return None
    yp = -Fx / Fy
    ypp = (sp.diff(yp, x) + sp.diff(yp, y) * yp)
    v = sp.simplify(ypp.subs({x: x0, y: y0}))
    return Q(f"The curve ${L(F + k)} = {k}$ passes through $({x0}, {y0})$. Find $\\dfrac{{d^2y}}{{dx^2}}$ there.", L(v), num(v), C(v),
             ["Differentiate implicitly once and find $y'$ at the point.", "Differentiate again (product rule on the $xy$ and $yy'$ terms), substitute $x, y, y'$.", f"$= {L(v)}$"], 7)


# ================================================================ integration 5
@ch("integration", 5)
def i5_beta(r):
    m, n_ = r.randint(1, 9), r.randint(1, 9)
    v = R(factorial(m) * factorial(n_), factorial(m + n_ + 1))
    return Q(f"Evaluate $\\displaystyle\\int_0^1 x^{{{m}}}(1 - x)^{{{n_}}}\\,dx$ exactly.", L(v), num(v), C(v),
             ["Integrate by parts repeatedly (or use the Beta function).", f"$\\int_0^1 x^m(1-x)^n\\,dx = \\dfrac{{m!\\,n!}}{{(m+n+1)!}}$", f"$= \\dfrac{{{m}!\\,{n_}!}}{{{m + n_ + 1}!}} = {L(v)}$"], 6)

@ch("integration", 5)
def i5_gamma(r):
    n_, a = r.randint(0, 7), r.randint(1, 9)
    v = R(factorial(n_), a ** (n_ + 1))
    return Q(f"Evaluate $\\displaystyle\\int_0^\\infty x^{{{n_}}}e^{{-{a if a > 1 else ''}x}}\\,dx$." if n_ > 0 else f"Evaluate $\\displaystyle\\int_0^\\infty e^{{-{a if a > 1 else ''}x}}\\,dx$.", L(v), num(v), C(v),
             ["Substitute $u = ax$, or integrate by parts $n$ times.", f"$\\int_0^\\infty x^n e^{{-ax}}\\,dx = \\dfrac{{n!}}{{a^{{n+1}}}}$", f"$= {L(v)}$"], 6)

@ch("integration", 5)
def i5_xexp(r):
    n_, a = r.randint(1, 3), nz(r, -3, 4)
    up = r.choice([1, 2])
    v = sp.simplify(sp.integrate(x ** n_ * sp.exp(a * x), (x, 0, up)))
    return Q(f"Evaluate $\\displaystyle\\int_0^{{{up}}} {L(x ** n_ * sp.exp(a * x))}\\,dx$ exactly.", L(v), num(v), C(v),
             [f"Integrate by parts {n_} time{'s' if n_ > 1 else ''}, differentiating the power of $x$.", "Evaluate between the limits.", f"$= {L(v)}$"], 6)

@ch("integration", 5)
def i5_xtrig(r):
    k = r.randint(1, 6)
    f = r.choice(["sin", "cos"])
    n_ = r.choice([1, 2])
    up = r.choice([sp.pi, sp.pi / 2])
    g = x ** n_ * (sp.sin(k * x) if f == "sin" else sp.cos(k * x))
    v = sp.simplify(sp.integrate(g, (x, 0, up)))
    return Q(f"Evaluate $\\displaystyle\\int_0^{{{L(up)}}} {L(g)}\\,dx$ exactly.", L(v), num(v), C(v),
             ["Integration by parts, differentiating the power of $x$.", f"Repeat {'once more ' if n_ == 2 else ''}and evaluate at the limits; $\\sin$ and $\\cos$ of multiples of $\\pi/2$ are $0, \\pm1$.", f"$= {L(v)}$"], 6)


# ================================================================ differential equations 2-3
@ch("diffeq", 2)
def de2_growth(r):
    a, k, t1 = r.randint(2, 60), r.choice([0.1, 0.2, 0.3, 0.05, -0.1, -0.2, -0.3, 0.4, -0.05, 0.15]), r.randint(2, 12)
    v = a * math.exp(k * t1)
    return Q(f"Solve $\\dfrac{{dy}}{{dt}} = {k}y$ with $y(0) = {a}$, and find $y({t1})$ to 3 s.f.", fmt(v), num(v, tol=v * 0.005), fmt(v),
             ["Separate: $\\int \\dfrac{dy}{y} = \\int " + f"{k}\\,dt$.", f"$y = {a}e^{{{k}t}}$", f"$y({t1}) = {fmt(v)}$"], 3)

@ch("diffeq", 2)
def de2_sep_power(r):
    a, m, b = nz(r, -3, 4), r.randint(0, 3), r.randint(1, 9)
    x1 = r.choice([1, 2, R(1, 2)])
    Y = b * sp.exp(R(a, m + 1) * x ** (m + 1))
    v = Y.subs(x, x1)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} = {L(a * x ** m)}y$ with $y(0) = {b}$, and find $y({L(x1)})$ exactly.", L(v), num(v), C(v),
             ["Separate variables: $\\int \\dfrac{dy}{y} = \\int " + L(a * x ** m) + "\\,dx$.", f"$\\ln y = {L(R(a, m + 1) * x ** (m + 1))} + c$; $y(0) = {b}$ gives $y = {L(Y)}$.", f"$y({L(x1)}) = {L(v)}$"], 3)

@ch("diffeq", 2)
def de2_direct(r):
    a, b, c_ = nz(r, -5, 6), r.randint(-6, 6), r.randint(-4, 5)
    x0, y0, x1 = r.randint(-2, 2), r.randint(-9, 9), r.randint(3, 6)
    Y = sp.integrate(a * x ** 2 + b * x + c_, (x, x0, x)) + y0
    v = Y.subs(x, x1)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} = {L(a * x ** 2 + b * x + c_)}$ given $y = {y0}$ when $x = {x0}$, and find $y$ when $x = {x1}$.", L(v), num(v), C(v),
             ["Integrate directly.", f"$y = {L(sp.expand(Y))}$", f"$y({x1}) = {L(v)}$"], 3)

@ch("diffeq", 3)
def de3_if_exp(r):
    a, b, c_, y0 = nz(r, -3, 4), nz(r, -6, 7), nz(r, -3, 4), r.randint(-5, 6)
    if a + c_ == 0: return None
    K = R(b, a + c_)
    Y = K * sp.exp(c_ * x) + (y0 - K) * sp.exp(-a * x)
    v = Y.subs(x, 1)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} {sgn(a)}y = {L(b * sp.exp(c_ * x))}$ with $y(0) = {y0}$, and find $y(1)$ to 4 s.f.".replace(" 1y", " y"), fmt(float(v), 4), num(v, tol=abs(float(v)) * 0.0005 + 1e-4), fmt(float(v), 4),
             [f"Integrating factor $e^{{{a}x}}$.", f"$y = {L(K)}e^{{{c_}x}} + Ae^{{{-a}x}}$; $y(0) = {y0}$ gives $A = {L(y0 - K)}$.", f"$y(1) = {fmt(float(v), 4)}$"], 5)

@ch("diffeq", 3)
def de3_if_power(r):
    k, m, y0 = r.randint(1, 4), r.randint(0, 4), r.randint(-5, 6)
    K = R(1, m + k + 1)
    Y = K * x ** (m + 1) + (y0 - K) * x ** (-k)
    v = Y.subs(x, 2)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} + \\dfrac{{{k}y}}{{x}} = {L(x ** m)}$ for $x > 0$ with $y(1) = {y0}$. Find $y(2)$ exactly.", L(v), num(v), C(v),
             [f"Integrating factor $x^{{{k}}}$: $\\dfrac{{d}}{{dx}}(x^{{{k}}}y) = x^{{{m + k}}}$.", f"$x^{{{k}}}y = {L(K)}x^{{{m + k + 1}}} + A$; $y(1) = {y0}$ gives $A = {L(y0 - K)}$.", f"$y(2) = {L(v)}$"], 5)


# ================================================================ complex 5
@ch("complex", 5)
def c5_power(r):
    a, b, n_ = nz(r, -3, 4), nz(r, -3, 4), r.randint(5, 12)
    z_ = sp.expand((a + b * sp.I) ** n_)
    return Q(f"Find $({_zt(a + b * sp.I)})^{{{n_}}}$ in the form $x + iy$.", _zt(z_), cplx(z_), C(z_),
             [f"Modulus $\\sqrt{{{a * a + b * b}}}$, argument $\\theta = \\arg({_zt(a + b * sp.I)})$.", f"de Moivre: modulus$^{{{n_}}}$ and argument ${n_}\\theta$; or use the binomial theorem.", f"$= {_zt(z_)}$"], 6)

@ch("complex", 5)
def c5_roots(r):
    n_ = r.choice([3, 4, 5, 6])
    w = r.choice([1, -1, sp.I, -sp.I, 1 + sp.I, 1 - sp.I, -8, 8, 16, -16, 27 * sp.I, 8 * sp.I, -4, 4 * sp.I])
    roots = [rt for rt in sp.Poly(x ** n_ - w, x).all_roots()] if w.is_real else None
    zs = [complex(sp.N(rt)) for rt in sp.roots(x ** n_ - w, x, multiple=True)] if roots is None else [complex(sp.N(rt)) for rt in roots]
    if len(zs) != n_: return None
    items = [{"re": round(zz.real, 9), "im": round(zz.imag, 9)} for zz in zs]
    a_ = ", ".join(f"{zz.real:.5f}{'+' if zz.imag >= 0 else '-'}{abs(zz.imag):.5f}i" for zz in zs)
    return Q(f"Find all the roots of $z^{{{n_}}} = {_zt(w)}$, giving each in the form $x + iy$ (to 3 s.f. where not exact).", a_, {"t": "cset", "items": items, "tol": 0.006}, a_,
             [f"Write ${_zt(w)} = re^{{i\\theta}}$.", f"$z = r^{{1/{n_}}}e^{{i(\\theta + 2k\\pi)/{n_}}}$ for $k = 0, \\dots, {n_ - 1}$.", "Convert each to Cartesian form."], 6)

@ch("complex", 5)
def c5_sum_roots_power(r):
    n_, k = r.randint(3, 12), r.randint(1, 30)
    v = n_ if k % n_ == 0 else 0
    return Q(f"Let $\\omega = e^{{2\\pi i/{n_}}}$. Find $\\displaystyle\\sum_{{j=0}}^{{{n_ - 1}}} \\omega^{{{k}j}}$.", str(v), num(v), str(v),
             [f"This is a geometric series with ratio $\\omega^{{{k}}}$.", f"If $\\omega^{{{k}}} = 1$ (i.e. ${n_} \\mid {k}$) every term is $1$; otherwise the sum is $\\dfrac{{1 - \\omega^{{{k * n_}}}}}{{1 - \\omega^{{{k}}}}} = 0$.", f"$= {v}$"], 5)


# ================================================================ probability 1, 4
@ch("probability", 1)
def pr1_union(r):
    pa, pb = r.randint(10, 70) / 100, r.randint(10, 70) / 100
    pab = r.randint(1, int(min(pa, pb) * 100)) / 100
    if pa + pb - pab > 1: return None
    v = round(pa + pb - pab, 4)
    return Q(f"$P(A) = {pa}$, $P(B) = {pb}$ and $P(A \\cap B) = {pab}$. Find $P(A \\cup B)$.", f"{v}", num(v, tol=1e-6), f"{v}",
             ["Addition rule: $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$.", f"$= {pa} + {pb} - {pab}$", f"$= {v}$"], 1)

@ch("probability", 1)
def pr1_bag(r):
    cols = r.sample(["red", "blue", "green", "yellow", "white", "black"], 3)
    ns = [r.randint(1, 12) for _ in cols]
    k = r.randint(0, 2)
    v = R(ns[k], sum(ns))
    return Q(f"A bag holds {ns[0]} {cols[0]}, {ns[1]} {cols[1]} and {ns[2]} {cols[2]} counters. One is taken at random. Find $P(\\text{{{cols[k]}}})$.", L(v), num(v), C(v),
             [f"Total ${sum(ns)}$ counters.", f"${ns[k]}$ are {cols[k]}.", f"$= {L(v)}$"], 1)

@ch("probability", 1)
def pr1_dice(r):
    a, b = r.choice([4, 6, 8, 10, 12]), r.choice([4, 6, 8, 10, 12])
    kind = r.choice(["sum", "ge", "prod"])
    t = r.randint(3, a + b - 1)
    ok = sum(1 for i in range(1, a + 1) for j in range(1, b + 1) if (i + j == t if kind == "sum" else i + j >= t if kind == "ge" else i * j >= t * 2))
    if ok == 0: return None
    v = R(ok, a * b)
    desc = {"sum": f"the total is exactly ${t}$", "ge": f"the total is at least ${t}$", "prod": f"the product is at least ${2 * t}$"}[kind]
    return Q(f"A fair {a}-sided die and a fair {b}-sided die are rolled. Find the probability that {desc}.", L(v), num(v), C(v),
             [f"There are ${a} \\times {b} = {a * b}$ equally likely outcomes.", f"Count the favourable outcomes: ${ok}$.", f"$= {L(v)}$"], 2)

@ch("probability", 4)
def pr4_bayes(r):
    p = r.choice([0.001, 0.002, 0.005, 0.01, 0.02, 0.03, 0.05, 0.1, 0.15, 0.2])
    se, sp_ = r.choice([0.9, 0.95, 0.98, 0.99, 0.85, 0.8]), r.choice([0.9, 0.95, 0.97, 0.99, 0.995, 0.85])
    k = r.choice(["pos", "neg"])
    if k == "pos":
        v = p * se / (p * se + (1 - p) * (1 - sp_))
    else:
        v = p * (1 - se) / (p * (1 - se) + (1 - p) * sp_)
    return Q(f"A condition affects {p * 100:g}% of people. A test detects it with probability ${se}$ when present, and correctly gives a negative with probability ${sp_}$ when absent. A person tests {'positive' if k == 'pos' else 'negative'}. Find the probability they have the condition, to 3 s.f.", fmt(v), num(v, tol=v * 0.005 + 1e-9), fmt(v),
             ["Bayes: $P(D \\mid T) = \\dfrac{P(T \\mid D)P(D)}{P(T)}$.", f"$P(T) = {p}\\times{se if k == 'pos' else round(1 - se, 4)} + {round(1 - p, 4)}\\times{round(1 - sp_, 4) if k == 'pos' else sp_}$", f"$= {fmt(v)}$"], 5)

@ch("probability", 4)
def pr4_hyper(r):
    a, b = r.randint(3, 12), r.randint(3, 12)
    n_ = r.randint(2, min(6, a + b - 1))
    j = r.randint(max(0, n_ - b), min(n_, a))
    v = R(comb(a, j) * comb(b, n_ - j), comb(a + b, n_))
    return Q(f"A box holds {a} red and {b} blue balls. {n_} are drawn without replacement. Find the probability that exactly {j} are red.", L(v), num(v), C(v),
             [f"Choose ${j}$ red from ${a}$ and ${n_ - j}$ blue from ${b}$.", f"$\\dfrac{{\\binom{{{a}}}{{{j}}}\\binom{{{b}}}{{{n_ - j}}}}}{{\\binom{{{a + b}}}{{{n_}}}}}$", f"$= {L(v)}$"], 5)


# ================================================================ limits 4
@ch("limits", 4)
def li4_standard(r):
    a, b = nz(r, -6, 7), nz(r, -6, 7)
    k = r.choice(["cos", "exp", "log", "sinratio", "tanratio"])
    if k == "cos":
        tex, v = f"\\dfrac{{1 - \\cos {a if a != 1 else ''}x}}{{{b if b != 1 else ''}x^2}}", R(a * a, 2 * b)
    elif k == "exp":
        tex, v = f"\\dfrac{{e^{{{a}x}} - 1 - {a}x}}{{{b if b != 1 else ''}x^2}}", R(a * a, 2 * b)
    elif k == "log":
        tex, v = f"\\dfrac{{\\ln(1 {sgn(a)}x) {sgn(-a)}x}}{{{b if b != 1 else ''}x^2}}", R(-a * a, 2 * b)
    elif k == "sinratio":
        tex, v = f"\\dfrac{{\\sin {a}x}}{{\\sin {b}x}}", R(a, b)
    else:
        tex, v = f"\\dfrac{{\\tan {a}x - {a}x}}{{{b if b != 1 else ''}x^3}}", R(a ** 3, 3 * b)
    tex = tex.replace("{-1x", "{-x").replace(" 1x", " x").replace("{1x", "{x").replace("\\sin 1x", "\\sin x").replace("\\tan 1x", "\\tan x").replace("+ 1x", "+ x").replace("- 1x", "- x").replace("{-1}x", "-x").replace("\\cos -1x", "\\cos(-x)")
    return Q(f"Find $\\displaystyle\\lim_{{x \\to 0}} {tex}$.", L(v), num(v), C(v),
             ["Expand the numerator with Maclaurin series (or use L'Hôpital's rule).", "Keep terms up to the power in the denominator.", f"$= {L(v)}$"], 5)

@ch("limits", 4)
def li4_e_power(r):
    a, b = nz(r, -5, 6), nz(r, 1, 6)
    c_ = r.randint(1, 5)
    v = sp.exp(a * b)
    return Q(f"Find $\\displaystyle\\lim_{{n \\to \\infty}} \\left(1 + \\dfrac{{{a}}}{{{b * n if False else ''}n {sgn(c_)}}}\\right)^{{{b}n}}$.".replace("{1n", "{n"), L(v), num(v), C(v),
             [f"Take logs: ${b}n\\ln\\left(1 + \\dfrac{{{a}}}{{n {sgn(c_)}}}\\right) \\approx {b}n \\cdot \\dfrac{{{a}}}{{n}}$.", f"The log tends to ${a * b}$.", f"$= {L(v)}$"], 5)

@ch("limits", 4)
def li4_root_diff(r):
    a, b, c_ = r.randint(1, 9), nz(r, -9, 10), nz(r, -9, 10)
    if b == c_: return None
    v = R(b - c_, 2) / S(a) if a != 1 else R(b - c_, 2)
    v = sp.nsimplify(sp.radsimp(v))
    return Q(f"Find $\\displaystyle\\lim_{{x \\to \\infty}} \\left(\\sqrt{{{a if a > 1 else ''}x^2 {sgn(b)}x}} - \\sqrt{{{a if a > 1 else ''}x^2 {sgn(c_)}x}}\\right)$.".replace(" 1x", " x"), L(v), num(v), C(v),
             ["Multiply and divide by the conjugate (the sum of the roots).", f"Numerator $({b - c_})x$; denominator $\\approx 2\\sqrt{{{a}}}\\,x$.", f"$= {L(v)}$"], 5)


# ================================================================ groups 5
@ch("groups", 5)
def g5_product_order(r):
    n_, m = r.randint(4, 30), r.randint(4, 30)
    a, b = r.randint(1, n_ - 1), r.randint(1, m - 1)
    v = _lcm(n_ // gcd(a, n_), m // gcd(b, m))
    return Q(f"Find the order of $({a}, {b})$ in the group $\\mathbb{{Z}}_{{{n_}}} \\times \\mathbb{{Z}}_{{{m}}}$.", str(v), num(v), str(v),
             [f"Order of ${a}$ in $\\mathbb{{Z}}_{{{n_}}}$ is ${n_}/\\gcd({a}, {n_}) = {n_ // gcd(a, n_)}$.", f"Order of ${b}$ in $\\mathbb{{Z}}_{{{m}}}$ is ${m // gcd(b, m)}$.", f"The order of the pair is the lcm: ${v}$"], 6)

@ch("groups", 5)
def g5_count_cyclic(r):
    n_ = r.randint(6, 120)
    ds = [d for d in range(2, n_ + 1) if n_ % d == 0]
    d = r.choice(ds)
    v = int(sp.totient(d))
    return Q(f"How many elements of order ${d}$ are there in the cyclic group $C_{{{n_}}}$?", str(v), num(v), str(v),
             [f"A cyclic group of order $n$ has exactly one subgroup of each order $d \\mid n$.", f"That subgroup is cyclic of order ${d}$, with $\\varphi({d})$ generators.", f"$\\varphi({d}) = {v}$"], 5)

@ch("groups", 5)
def g5_perm_power(r):
    n_ = r.randint(6, 10)
    perm = list(range(1, n_ + 1))
    r.shuffle(perm)
    # cycles
    seen, cyc = set(), []
    for i in range(1, n_ + 1):
        if i in seen: continue
        c_, j = [], i
        while j not in seen:
            seen.add(j); c_.append(j); j = perm[j - 1]
        if len(c_) > 1: cyc.append(c_)
    if not cyc: return None
    k = r.randint(2, 12)
    lens = [len(c_) for c_ in cyc]
    order = 1
    for l_ in lens: order = _lcm(order, l_)
    v = order // gcd(order, k)
    ctex = "".join("(" + "\\,".join(map(str, c_)) + ")" for c_ in cyc)
    return Q(f"In $S_{{{n_}}}$ let $\\sigma = {ctex}$. Find the order of $\\sigma^{{{k}}}$.", str(v), num(v), str(v),
             [f"The order of $\\sigma$ is the lcm of the cycle lengths: ${order}$.", f"If $g$ has order $m$ then $g^k$ has order $m/\\gcd(m, k)$.", f"${order}/\\gcd({order}, {k}) = {v}$"], 6)


# ================================================================ numerical 4-5
def _fn_pool(r):
    return r.choice([
        (sp.exp(-x ** 2), "e^{-x^2}"), (sp.sqrt(1 + x ** 3), "\\sqrt{1 + x^3}"), (sp.log(1 + x ** 2), "\\ln(1 + x^2)"), (1 / (1 + x ** 4), "\\dfrac{1}{1 + x^4}"),
        (sp.sin(x ** 2), "\\sin(x^2)"), (sp.cos(sp.sqrt(x)), "\\cos\\sqrt x"), (x * sp.exp(-x), "xe^{-x}"), (sp.sqrt(x) * sp.exp(-x), "\\sqrt x\\,e^{-x}"),
        (sp.atan(x), "\\arctan x"), (1 / sp.sqrt(1 + x ** 2), "\\dfrac{1}{\\sqrt{1 + x^2}}"), (sp.exp(sp.sin(x)), "e^{\\sin x}"), (x ** 2 * sp.cos(x), "x^2\\cos x")])

@ch("numerical", 4)
def n4_trap(r):
    f, tex = _fn_pool(r)
    a = r.choice([0, 0.5, 1])
    b = a + r.choice([1, 1.5, 2])
    n_ = r.choice([3, 4, 5, 6, 8])
    h = (b - a) / n_
    fs = [float(f.subs(x, a + i * h)) for i in range(n_ + 1)]
    v = h / 2 * (fs[0] + fs[-1] + 2 * sum(fs[1:-1]))
    return Q(f"Use the trapezium rule with ${n_}$ strips to estimate $\\displaystyle\\int_{{{fmt(a, 3)}}}^{{{fmt(b, 3)}}} {tex}\\,dx$, to 4 s.f.", fmt(v, 4), num(v, tol=abs(v) * 0.0006 + 1e-5), fmt(v, 4),
             [f"$h = {fmt(h, 4)}$; work out $y_0, \\dots, y_{{{n_}}}$.", "$T = \\tfrac h2\\,[y_0 + y_n + 2(y_1 + \\cdots + y_{n-1})]$", f"$\\approx {fmt(v, 4)}$"], 4)

@ch("numerical", 4)
def n4_newton_two(r):
    a, b = nz(r, -6, 7), r.randint(1, 15)
    f = x ** 3 + a * x - b
    roots = [float(rt) for rt in sp.Poly(f, x).nroots() if abs(sp.im(rt)) < 1e-12]
    rt = r.choice(roots)
    x0 = round(rt + r.choice([-0.6, -0.4, 0.4, 0.6]), 1)
    fp = sp.diff(f, x)
    xs = [x0]
    for _ in range(2):
        d = float(fp.subs(x, xs[-1]))
        if abs(d) < 1e-6: return None
        xs.append(xs[-1] - float(f.subs(x, xs[-1])) / d)
    return Q(f"Apply Newton–Raphson twice to $f(x) = {L(f)}$ starting at $x_0 = {x0}$. Give $x_2$ to 4 d.p.", f"{xs[2]:.4f}", num(xs[2], tol=6e-5), f"{xs[2]:.4f}",
             [f"$f'(x) = {L(fp)}$; $x_{{n+1}} = x_n - f(x_n)/f'(x_n)$.", f"$x_1 = {xs[1]:.6f}$", f"$x_2 = {xs[2]:.4f}$"], 4)

@ch("numerical", 5)
def n5_richardson(r):
    f, tex = _fn_pool(r)
    a = r.choice([0, 0.5, 1])
    b = a + r.choice([1, 2])
    n_ = r.choice([2, 3, 4])
    def trap(m):
        h = (b - a) / m
        fs = [float(f.subs(x, a + i * h)) for i in range(m + 1)]
        return h / 2 * (fs[0] + fs[-1] + 2 * sum(fs[1:-1]))
    T1, T2 = trap(n_), trap(2 * n_)
    v = (4 * T2 - T1) / 3
    return Q(f"For $I = \\displaystyle\\int_{{{fmt(a, 3)}}}^{{{fmt(b, 3)}}} {tex}\\,dx$ the trapezium rule gives $T_{{{n_}}} = {T1:.6f}$ and $T_{{{2 * n_}}} = {T2:.6f}$. Use Richardson extrapolation to improve the estimate, to 5 s.f.", fmt(v, 5), num(v, tol=abs(v) * 0.00006 + 1e-6), fmt(v, 5),
             ["The trapezium error is roughly proportional to $h^2$.", "$I \\approx \\dfrac{4T_{2n} - T_n}{3}$", f"$\\approx {fmt(v, 5)}$"], 5)

@ch("numerical", 5)
def n5_simpson(r):
    f, tex = _fn_pool(r)
    a = r.choice([0, 0.5, 1])
    b = a + r.choice([1, 2, 3])
    n_ = r.choice([4, 6, 8])
    h = (b - a) / n_
    fs = [float(f.subs(x, a + i * h)) for i in range(n_ + 1)]
    v = h / 3 * (fs[0] + fs[-1] + 4 * sum(fs[1:-1:2]) + 2 * sum(fs[2:-1:2]))
    return Q(f"Use Simpson's rule with ${n_}$ strips to estimate $\\displaystyle\\int_{{{fmt(a, 3)}}}^{{{fmt(b, 3)}}} {tex}\\,dx$, to 5 s.f.", fmt(v, 5), num(v, tol=abs(v) * 0.00006 + 1e-6), fmt(v, 5),
             [f"$h = {fmt(h, 4)}$.", "$S = \\tfrac h3\\,[y_0 + y_n + 4(\\text{odd}) + 2(\\text{even})]$", f"$\\approx {fmt(v, 5)}$"], 5)

@ch("numerical", 5)
def n5_fixed_point_rate(r):
    a, b = r.randint(2, 9), r.randint(1, 9)
    # x = (x^3 + b)/a ... use g(x) = cbrt(a x + b); root of x^3 - a x - b
    roots = [float(rt) for rt in sp.Poly(x ** 3 - a * x - b, x).nroots() if abs(sp.im(rt)) < 1e-12 and float(sp.re(rt)) > 0]
    if not roots: return None
    al = max(roots)
    gp = a / (3 * (a * al + b) ** (2 / 3))
    return Q(f"The iteration $x_{{n+1}} = \\sqrt[3]{{{a}x_n + {b}}}$ converges to the positive root $\\alpha$ of $x^3 - {a}x - {b} = 0$. Find $g'(\\alpha)$, the asymptotic ratio of successive errors, to 3 s.f.", fmt(gp), num(gp, tol=gp * 0.005), fmt(gp),
             [f"$\\alpha \\approx {al:.6f}$ (e.g. by iterating).", f"$g'(x) = \\dfrac{{{a}}}{{3({a}x + {b})^{{2/3}}}}$", f"$g'(\\alpha) \\approx {fmt(gp)}$; since $|g'(\\alpha)| < 1$ the errors shrink by this factor each step."], 6)
