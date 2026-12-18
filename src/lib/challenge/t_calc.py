"""Challenge templates: differentiation, integration, differential equations, limits, multivariable calculus, numerical methods."""
import math
from .base import *

R = sp.Rational
S = sp.sqrt

def _poly(r, deg=3, lo=-6, hi=6):
    cs = [r.randint(lo, hi) for _ in range(deg + 1)]
    cs[0] = nz(r, lo, hi)
    return sum(c * x ** (deg - i) for i, c in enumerate(cs))

# ================================================================ differentiation
@ch("differentiation", 1)
def df_power(r):
    a, n1, b, n2 = nz(r, -8, 8), r.choice([R(1, 2), R(3, 2), -1, -2, R(-1, 2), 4, 5]), nz(r, -8, 8), r.choice([2, 3, R(2, 3), -3])
    if n1 == n2: return None
    f = a * x ** n1 + b * x ** n2
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = {L(f)}$.", L(d), expr(d), C(d), ["$\\dfrac{d}{dx}x^n = nx^{n-1}$ for any rational $n$.", "Apply it to each term.", f"$\\dfrac{{dy}}{{dx}} = {L(d)}$"], 2)

@ch("differentiation", 1)
def df_gradient_at(r):
    f = _poly(r, 3, -4, 4)
    a = r.randint(-3, 3)
    v = sp.diff(f, x).subs(x, a)
    return Q(f"Find the gradient of $y = {L(f)}$ at the point where $x = {a}$.", str(v), num(v), str(v), [f"$\\dfrac{{dy}}{{dx}} = {L(sp.diff(f, x))}$", f"Substitute $x = {a}$.", f"$= {v}$"], 2)

@ch("differentiation", 2)
def df_chain(r):
    a, b, n_ = nz(r, -5, 5), r.randint(-6, 6), r.choice([3, 4, 5, -1, -2, R(1, 2), R(3, 2)])
    inner = a * x ** 2 + b
    f = inner ** n_
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = ({L(inner)})^{{{L(n_)}}}$.", L(sp.factor(d)), expr(d), C(d), ["Chain rule: $\\dfrac{dy}{dx} = n(\\text{inside})^{n-1} \\times (\\text{inside})'$.", f"Inside derivative ${L(sp.diff(inner, x))}$.", f"$= {L(sp.factor(d))}$"], 3)

@ch("differentiation", 2)
def df_product(r):
    k, a = nz(r, -4, 4), r.choice([1, 2, 3])
    g = r.choice([sp.exp(k * x), sp.sin(k * x), sp.cos(k * x), sp.log(x)])
    f = x ** a * g
    d = sp.diff(f, x)
    return Q(f"Differentiate $y = {L(f)}$.", L(sp.simplify(d)), expr(d), C(d), ["Product rule: $(uv)' = u'v + uv'$.", f"$u = {L(x ** a)}$, $v = {L(g)}$.", f"$= {L(sp.expand(d))}$"], 3)

@ch("differentiation", 3)
def df_quotient(r):
    a, b, c_, d_ = nz(r, -5, 5), r.randint(-6, 6), nz(r, -4, 4), r.randint(-6, 6)
    if a * d_ - b * c_ == 0: return None
    f = (a * x + b) / (c_ * x ** 2 + d_)
    dv = sp.diff(f, x)
    x0 = r.randint(-2, 3)
    if c_ * x0 ** 2 + d_ == 0: return None
    v = dv.subs(x, x0)
    return Q(f"Find $f'({x0})$ for $f(x) = {L(f)}$.", L(v), num(v), C(v), ["Quotient rule: $\\left(\\dfrac uv\\right)' = \\dfrac{u'v - uv'}{v^2}$.", f"$f'(x) = {L(sp.simplify(dv))}$", f"$f'({x0}) = {L(v)}$"], 3)

@ch("differentiation", 3)
def df_implicit(r):
    a, b, c_ = nz(r, 1, 4), r.randint(-3, 3), nz(r, 1, 4)
    x0, y0 = nz(r, -3, 3), nz(r, -3, 3)
    k = a * x0 ** 2 + b * x0 * y0 + c_ * y0 ** 2
    if k == 0: return None
    Fx, Fy = 2 * a * x0 + b * y0, b * x0 + 2 * c_ * y0
    if Fy == 0: return None
    v = R(-Fx, Fy)
    return Q(f"Find $\\dfrac{{dy}}{{dx}}$ at $({x0}, {y0})$ on the curve ${L(a * x ** 2 + b * x * y + c_ * y ** 2)} = {k}$.", L(v), num(v), C(v),
             ["Differentiate implicitly, using the product rule on the $xy$ term.", f"$\\dfrac{{dy}}{{dx}} = -\\dfrac{{{L(2 * a * x + b * y)}}}{{{L(b * x + 2 * c_ * y)}}}$", f"$= {L(v)}$"], 4)

@ch("differentiation", 4)
def df_stationary_trig(r):
    a, b = r.choice([(1, 1), (1, S(3)), (S(3), 1), (2, 2)])
    # y = a sin x + b cos x on 0..2pi: stationary where tan x = a/b
    th = sp.atan(a / b)
    sols = sorted([th, th + sp.pi], key=float)
    return Q(f"Find the $x$-coordinates of the stationary points of $y = {L(a)}\\sin x + {L(b)}\\cos x$ for $0 \\le x < 2\\pi$." .replace("1\\sin", "\\sin").replace("+ 1\\cos", "+ \\cos"), ", ".join(L(s_) for s_ in sols), sset([float(s_) for s_ in sols]), ", ".join(C(s_) for s_ in sols),
             [f"$\\dfrac{{dy}}{{dx}} = {L(a)}\\cos x - {L(b)}\\sin x = 0$.", f"$\\tan x = {L(sp.nsimplify(a / b))}$", f"$x = {', '.join(L(s_) for s_ in sols)}$"], 4)

@ch("differentiation", 4)
def df_rates(r):
    k = r.choice(["sphere", "cube", "circle"])
    rate, val = r.randint(2, 20), r.randint(2, 10)
    if k == "sphere":
        v = R(rate, 4 * val * val) / sp.pi; q = f"Air is pumped into a spherical balloon at ${rate}$ cm³ s⁻¹. Find the rate of increase of the radius when $r = {val}$ cm."
        w = ["$V = \\tfrac43\\pi r^3$, $\\dfrac{dV}{dr} = 4\\pi r^2$.", f"$\\dfrac{{dr}}{{dt}} = \\dfrac{{{rate}}}{{4\\pi({val})^2}}$"]
    elif k == "cube":
        v = R(rate, 3 * val * val); q = f"The volume of a cube increases at ${rate}$ cm³ s⁻¹. Find the rate of increase of its edge when the edge is ${val}$ cm."
        w = ["$V = x^3$, $\\dfrac{dV}{dx} = 3x^2$.", f"$\\dfrac{{dx}}{{dt}} = \\dfrac{{{rate}}}{{3({val})^2}}$"]
    else:
        v = R(rate, 2 * val) / sp.pi; q = f"The area of a circular ripple grows at ${rate}$ cm² s⁻¹. Find the rate of increase of its radius when $r = {val}$ cm."
        w = ["$A = \\pi r^2$, $\\dfrac{dA}{dr} = 2\\pi r$.", f"$\\dfrac{{dr}}{{dt}} = \\dfrac{{{rate}}}{{2\\pi({val})}}$"]
    return Q(q, L(v), num(v), C(v), w + [f"$= {L(v)}$ (exact)"], 4)

@ch("differentiation", 5)
def df_parametric_second(r):
    a, b = nz(r, 1, 4), nz(r, 1, 4)
    t0 = r.randint(1, 3)
    xt, yt = a * t ** 2, b * t ** 3
    dydx = sp.diff(yt, t) / sp.diff(xt, t)
    d2 = sp.diff(dydx, t) / sp.diff(xt, t)
    v = sp.simplify(d2.subs(t, t0))
    return Q(f"A curve has $x = {L(xt)}$, $y = {L(yt)}$. Find $\\dfrac{{d^2y}}{{dx^2}}$ at $t = {t0}$.", L(v), num(v), C(v),
             [f"$\\dfrac{{dy}}{{dx}} = \\dfrac{{dy/dt}}{{dx/dt}} = {L(sp.simplify(dydx))}$", "$\\dfrac{d^2y}{dx^2} = \\dfrac{d}{dt}\\left(\\dfrac{dy}{dx}\\right) \\div \\dfrac{dx}{dt}$", f"$= {L(v)}$"], 5)

@ch("differentiation", 5)
def df_optimise_box(r):
    W, H = r.choice([(12, 12), (16, 10), (20, 12), (24, 9), (30, 18), (18, 18), (10, 6)])
    X_ = sp.Symbol("x")
    V = X_ * (W - 2 * X_) * (H - 2 * X_)
    crit = [c for c in sp.solve(sp.diff(V, X_), X_) if c.is_real and 0 < c < min(W, H) / 2]
    if not crit: return None
    c = crit[0]; v = sp.simplify(V.subs(X_, c))
    return Q(f"Squares of side $x$ cm are cut from the corners of a ${W}$ cm by ${H}$ cm sheet, and the sides folded up to make an open box. Find the maximum volume, to 3 s.f.", fmt(float(v)), num(float(v), tol=0.005 * float(v)), fmt(float(v)),
             [f"$V = x({W} - 2x)({H} - 2x)$", f"$\\dfrac{{dV}}{{dx}} = 0$ gives $x = {fmt(float(c))}$ (the root that makes sense).", f"$V_{{max}} = {fmt(float(v))}$ cm³"], 5)

# ================================================================ integration
@ch("integration", 1)
def in_power(r):
    a, n1, b = nz(r, -9, 9), r.choice([2, 3, 4, R(1, 2), R(-1, 2), -2, -3]), nz(r, -9, 9)
    f = a * x ** n1 + b
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int ({L(f)})\\,dx$.", L(F) + " + c", expr(F, True), C(F) + " + c", ["$\\int x^n\\,dx = \\dfrac{x^{n+1}}{n+1} + c$, $n \\ne -1$.", "Integrate term by term.", f"$= {L(F)} + c$"], 2)

@ch("integration", 1)
def in_definite_poly(r):
    f = _poly(r, 2, -5, 5)
    a, b = sorted(r.sample(range(-3, 5), 2))
    v = sp.integrate(f, (x, a, b))
    return Q(f"Evaluate $\\displaystyle\\int_{{{a}}}^{{{b}}} ({L(f)})\\,dx$.", L(v), num(v), C(v), [f"Antiderivative ${L(sp.integrate(f, x))}$.", f"Evaluate at ${b}$ minus at ${a}$.", f"$= {L(v)}$"], 2)

@ch("integration", 2)
def in_exp_trig(r):
    k, m_ = nz(r, -5, 5), nz(r, -6, 6)
    f = r.choice([m_ * sp.exp(k * x), m_ * sp.sin(k * x), m_ * sp.cos(k * x), m_ / (k * x + 3)])
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, True), C(F) + " + c", ["Reverse the chain rule: divide by the coefficient of $x$.", f"$\\int f(kx)\\,dx = \\tfrac1k F(kx)$", f"$= {L(F)} + c$"], 2)

@ch("integration", 2)
def in_area(r):
    p_, q_ = sorted(r.sample(range(-4, 6), 2))
    a = r.choice([1, 2, 3])
    f = -a * (x - p_) * (x - q_)
    v = sp.integrate(f, (x, p_, q_))
    return Q(f"Find the area enclosed by $y = {L(sp.expand(f))}$ and the $x$-axis.", L(v), num(v), C(v), [f"The curve meets the axis at $x = {p_}$ and $x = {q_}$.", f"$\\int_{{{p_}}}^{{{q_}}} ({L(sp.expand(f))})\\,dx$", f"$= {L(v)}$"], 3)

@ch("integration", 3)
def in_parts(r):
    k = nz(r, -3, 3)
    a = r.choice([1, 2])
    g = r.choice([sp.exp(k * x), sp.sin(k * x), sp.cos(k * x)])
    f = x ** a * g
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(sp.simplify(F)) + " + c", expr(F, True), C(F) + " + c",
             [f"Integration by parts with $u = {L(x ** a)}$." + (" Apply it twice." if a == 2 else ""), "$\\int u\\,dv = uv - \\int v\\,du$", f"$= {L(sp.expand(F))} + c$"], 4)

@ch("integration", 3)
def in_sub(r):
    a, b, n_ = nz(r, 1, 4), r.randint(1, 6), r.choice([2, 3, 4, R(1, 2)])
    f = x * (a * x ** 2 + b) ** n_
    lo, hi = 0, r.randint(1, 2)
    v = sp.simplify(sp.integrate(f, (x, lo, hi)))
    return Q(f"Use a substitution to evaluate $\\displaystyle\\int_{{{lo}}}^{{{hi}}} x({L(a * x ** 2 + b)})^{{{L(n_)}}}\\,dx$.", L(v), num(v), C(v),
             [f"Let $u = {L(a * x ** 2 + b)}$, $du = {2 * a}x\\,dx$.", f"Limits: $u = {b}$ to $u = {a * hi * hi + b}$.", f"$= {L(v)}$"], 4)

@ch("integration", 4)
def in_pf(r):
    p_, q_ = r.sample([v for v in range(-4, 5) if v], 2)
    A, B = nz(r, -4, 4), nz(r, -4, 4)
    f = sp.together(A / (x - p_) + B / (x - q_))
    lo = max(p_, q_) + 1; hi = lo + r.randint(1, 3)
    v = sp.simplify(sp.integrate(A / (x - p_) + B / (x - q_), (x, lo, hi)))
    v = sp.logcombine(sp.expand_log(v, force=True), force=True)
    n_, d_ = sp.fraction(f)
    return Q(f"Evaluate $\\displaystyle\\int_{{{lo}}}^{{{hi}}} \\dfrac{{{L(sp.expand(n_))}}}{{{L(sp.expand(d_))}}}\\,dx$, giving an exact answer.", L(v), num(v), C(v),
             [f"Partial fractions: $\\dfrac{{{A}}}{{x {sgn(-p_)}}} + \\dfrac{{{B}}}{{x {sgn(-q_)}}}$.", f"$= [{A}\\ln\\lvert x {sgn(-p_)}\\rvert + {B}\\ln\\lvert x {sgn(-q_)}\\rvert]_{{{lo}}}^{{{hi}}}$", f"$= {L(v)}$"], 4)

@ch("integration", 4)
def in_volume(r):
    k = r.choice(["sqrt", "exp", "poly", "recip"])
    a = r.randint(1, 4)
    if k == "sqrt": f, lo, hi = S(a * x), 0, r.randint(1, 4)
    elif k == "exp": f, lo, hi = sp.exp(x / a), 0, r.randint(1, 3)
    elif k == "poly": f, lo, hi = x ** 2 + a, 0, r.randint(1, 2)
    else: f, lo, hi = a / x, 1, r.randint(2, 5)
    v = sp.simplify(sp.pi * sp.integrate(f ** 2, (x, lo, hi)))
    return Q(f"The region under $y = {L(f)}$ from $x = {lo}$ to $x = {hi}$ is rotated through $2\\pi$ about the $x$-axis. Find the exact volume.", L(v), num(v), C(v),
             ["$V = \\pi\\int y^2\\,dx$", f"$y^2 = {L(sp.expand(f ** 2))}$", f"$V = {L(v)}$"], 4)

@ch("integration", 5)
def in_reduction(r):
    n_ = r.randint(3, 7)
    kind = r.choice(["xnex", "sin"])
    if kind == "xnex":
        v = sp.integrate(x ** n_ * sp.exp(-x), (x, 0, 1))
        q = f"Let $I_n = \\displaystyle\\int_0^1 x^ne^{{-x}}\\,dx$. Show $I_n = nI_{{n-1}} - e^{{-1}}$ and hence find $I_{{{n_}}}$ exactly."
        w = ["Integrate by parts with $u = x^n$.", "$I_0 = 1 - e^{-1}$; apply the reduction formula repeatedly."]
    else:
        v = sp.integrate(sp.sin(x) ** n_, (x, 0, sp.pi / 2))
        q = f"Let $I_n = \\displaystyle\\int_0^{{\\pi/2}} \\sin^n x\\,dx$, so $I_n = \\dfrac{{n-1}}{{n}}I_{{n-2}}$. Find $I_{{{n_}}}$ exactly."
        w = ["$I_0 = \\tfrac\\pi2$, $I_1 = 1$.", "Step down two at a time."]
    v = sp.simplify(v)
    return Q(q, L(v), num(v), C(v), w + [f"$I_{{{n_}}} = {L(v)}$"], 5)

@ch("integration", 5)
def in_tricky(r):
    a = r.randint(1, 5)
    k = r.choice(["arctan", "kingprop", "lnx", "gauss"])
    if k == "arctan": f, lo, hi = 1 / (x ** 2 + a * a), 0, a
    elif k == "kingprop": f, lo, hi = sp.sin(x) ** a / (sp.sin(x) ** a + sp.cos(x) ** a), 0, sp.pi / 2
    elif k == "lnx": f, lo, hi = sp.log(x) / x ** 2, 1, sp.oo
    else: f, lo, hi = x * sp.exp(-a * x ** 2), 0, sp.oo
    v = sp.pi / 4 if k == "kingprop" else sp.simplify(sp.integrate(f, (x, lo, hi)))
    hint = {"arctan": "Use $\\int\\dfrac{dx}{x^2 + a^2} = \\tfrac1a\\arctan\\tfrac xa$.", "kingprop": "Use $x \\mapsto \\tfrac\\pi2 - x$: $I$ equals the same integral with sin and cos swapped, and the two add to $\\int 1\\,dx$.",
            "lnx": "Integrate by parts, then take the limit as the upper bound tends to infinity.", "gauss": f"Substitute $u = {a}x^2$, then let the upper limit tend to infinity."}[k]
    return Q(f"Evaluate $\\displaystyle\\int_{{{L(lo)}}}^{{{L(hi)}}} {L(f)}\\,dx$ exactly.", L(v), num(v), C(v), [hint, "Simplify.", f"$= {L(v)}$"], 5)

# ================================================================ differential equations
@ch("diffeq", 1)
def de_direct(r):
    f = _poly(r, 2, -6, 6)
    x0, y0 = r.randint(-2, 2), r.randint(-6, 6)
    F = sp.integrate(f, x)
    sol = F - F.subs(x, x0) + y0
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} = {L(f)}$ given $y = {y0}$ when $x = {x0}$.", f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}", ["Integrate both sides.", f"$y = {L(F)} + c$; use the condition to find $c$.", f"$y = {L(sol)}$"], 2)

@ch("diffeq", 1)
def de_exp_growth(r):
    k, y0 = r.choice([2, 3, -1, -2, R(1, 2), -R(1, 2)]), r.randint(1, 9)
    sol = y0 * sp.exp(k * x)
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} = {L(k * y)}$ with $y(0) = {y0}$.", f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}", ["Separate: $\\int\\dfrac{dy}{y} = \\int k\\,dx$.", f"$\\ln y = {L(k * x)} + c$", f"$y = {L(sol)}$"], 2)

@ch("diffeq", 2)
def de_separable(r):
    a, y0 = r.choice([1, 2, 3]), r.randint(1, 5)
    kind = r.choice(["xy", "x/y"])
    if kind == "xy":
        sol = y0 * sp.exp(a * x ** 2 / 2); q = f"$\\dfrac{{dy}}{{dx}} = {L(a * x * y)}$"
    else:
        sol = S(a * x ** 2 + y0 ** 2); q = f"$\\dfrac{{dy}}{{dx}} = \\dfrac{{{L(a * x)}}}{{y}}$"
    return Q(f"Solve {q} with $y(0) = {y0}$, $y > 0$.", f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}", ["Separate the variables and integrate.", "Use $y(0)$ to find the constant.", f"$y = {L(sol)}$"], 3)

@ch("diffeq", 2)
def de_newton_cool(r):
    T0, Ta, T1, t1 = r.choice([(90, 20, 60, 5), (100, 20, 70, 10), (80, 15, 50, 4), (95, 25, 65, 6)])
    Tt = r.choice([30, 35, 40])
    k = math.log((T0 - Ta) / (T1 - Ta)) / t1
    v = math.log((T0 - Ta) / (Tt - Ta)) / k
    return Q(f"A drink cools according to $\\dfrac{{dT}}{{dt}} = -k(T - {Ta})$. It is ${T0}°$C at $t = 0$ and ${T1}°$C at $t = {t1}$ minutes. Find when it reaches ${Tt}°$C, to 3 s.f.", fmt(v), num(v, tol=0.005 * v), fmt(v),
             [f"$T = {Ta} + {T0 - Ta}e^{{-kt}}$.", f"$k = \\tfrac{{1}}{{{t1}}}\\ln\\tfrac{{{T0 - Ta}}}{{{T1 - Ta}}} = {k:.4f}$", f"$t = {fmt(v)}$ min"], 4)

@ch("diffeq", 3)
def de_if(r):
    a = r.choice([1, 2, 3, -1, -2])
    b = r.randint(1, 6)
    # y' + a y = b, y(0)=0 -> y = b/a (1 - e^{-a x})
    sol = R(b, a) * (1 - sp.exp(-a * x))
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} {sgn(a)}y = {b}$ with $y(0) = 0$." .replace("+ 1y", "+ y").replace("- 1y", "- y"), f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}", [f"Integrating factor $e^{{{a}x}}$.", f"$(ye^{{{a}x}})' = {b}e^{{{a}x}}$", f"$y = {L(sol)}$"], 4)

@ch("diffeq", 3)
def de_second_homog(r):
    m1, m2 = r.sample([-3, -2, -1, 1, 2, 3], 2)
    p_, q_ = -(m1 + m2), m1 * m2
    x0 = r.choice([1, 2])
    # y = e^{m1 x} + e^{m2 x}, ask y(x0) given y(0) = 2, y'(0) = m1 + m2
    v = sp.exp(m1 * x0) + sp.exp(m2 * x0)
    return Q(f"$y'' {sgn(p_)}y' {sgn(q_)}y = 0$ with $y(0) = 2$ and $y'(0) = {m1 + m2}$. Find $y({x0})$ exactly." .replace("+ 1y", "+ y").replace("- 1y", "- y"), L(v), num(v), C(v),
             [f"Auxiliary equation $m^2 {sgn(p_)}m {sgn(q_)} = 0$: $m = {m1}, {m2}$.", f"$y = Ae^{{{m1}x}} + Be^{{{m2}x}}$ with $A + B = 2$, ${m1}A + {m2}B = {m1 + m2}$, so $A = B = 1$.", f"$y({x0}) = {L(v)}$"], 3)

@ch("diffeq", 4)
def de_second_ivp(r):
    m1, m2 = r.sample([-3, -2, -1, 1, 2], 2)
    p_, q_ = -(m1 + m2), m1 * m2
    y0, v0 = r.randint(-3, 4), r.randint(-4, 4)
    A, B = sp.symbols("A B")
    s_ = sp.solve([A + B - y0, m1 * A + m2 * B - v0], [A, B])
    sol = s_[A] * sp.exp(m1 * x) + s_[B] * sp.exp(m2 * x)
    return Q(f"Solve $y'' {sgn(p_)}y' {sgn(q_)}y = 0$ with $y(0) = {y0}$, $y'(0) = {v0}$." .replace("+ 1y", "+ y").replace("- 1y", "- y"), f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}",
             [f"$y = Ae^{{{m1}x}} + Be^{{{m2}x}}$", f"$A + B = {y0}$, ${m1}A + {m2}B = {v0}$", f"$y = {L(sol)}$"], 4)

@ch("diffeq", 4)
def de_shm(r):
    w = r.randint(1, 6)
    a, v0 = r.randint(1, 5), r.randint(0, 6)
    sol = a * sp.cos(w * x) + R(v0, w) * sp.sin(w * x)
    return Q(f"Solve $\\ddot y + {w * w}y = 0$ with $y(0) = {a}$ and $\\dot y(0) = {v0}$, writing $x$ for time.", f"y = {L(sol)}", eqn(y - sol), f"y = {C(sol)}",
             [f"Auxiliary roots $\\pm{w}i$: $y = A\\cos {w}x + B\\sin {w}x$.", f"$A = {a}$, ${w}B = {v0}$.", f"$y = {L(sol)}$"], 4)

@ch("diffeq", 5)
def de_forced(r):
    m1, m2 = r.sample([-3, -2, -1, 1, 2], 2)
    p_, q_ = -(m1 + m2), m1 * m2
    k = r.choice([v for v in [-2, -1, 1, 3, 4] if v not in (m1, m2)])
    c_ = r.randint(1, 6)
    pi_ = R(c_, k * k + p_ * k + q_) * sp.exp(k * x)
    return Q(f"Find a particular integral of $y'' {sgn(p_)}y' {sgn(q_)}y = {c_}e^{{{k}x}}$." .replace("+ 1y", "+ y").replace("- 1y", "- y"), f"y = {L(pi_)}", eqn(y - pi_), f"y = {C(pi_)}",
             [f"Try $y = Ce^{{{k}x}}$ ($e^{{{k}x}}$ is not in the complementary function).", f"$C({k * k} {sgn(p_ * k)} {sgn(q_)}) = {c_}$", f"$y = {L(pi_)}$"], 5)

@ch("diffeq", 5)
def de_logistic(r):
    K, P0, rr = r.choice([100, 200, 500, 1000]), r.choice([10, 20, 50]), r.choice([R(1, 2), 1, R(1, 4), 2])
    tgt = r.choice([K // 2, 3 * K // 4])
    t_ = sp.log((tgt * (K - P0)) / (P0 * (K - tgt))) / rr
    v = float(t_)
    return Q(f"A population satisfies $\\dfrac{{dP}}{{dt}} = {L(rr)}P\\left(1 - \\dfrac{{P}}{{{K}}}\\right)$ with $P(0) = {P0}$. Find when $P = {tgt}$, to 3 s.f.", fmt(v), num(v, tol=0.005 * v), fmt(v),
             [f"Solution: $P = \\dfrac{{{K}}}{{1 + Ae^{{-{L(rr)}t}}}}$ with $A = {L(R(K - P0, P0))}$.", f"Set $P = {tgt}$ and solve for $t$.", f"$t = {fmt(v)}$"], 5)

# ================================================================ limits and convergence
@ch("limits", 1)
def li_rational(r):
    a, b, c_, d = nz(r, -6, 6), r.randint(-9, 9), nz(r, -6, 6), r.randint(-9, 9)
    n_ = r.choice([1, 2, 3])
    v = R(a, c_)
    return Q(f"Find $\\displaystyle\\lim_{{x\\to\\infty}} \\dfrac{{{L(a * x ** n_ + b)}}}{{{L(c_ * x ** n_ + d)}}}$.", L(v), num(v), C(v), [f"Divide top and bottom by $x^{{{n_}}}$.", "The constant terms over $x^n$ tend to 0.", f"$= {L(v)}$"], 1)

@ch("limits", 1)
def li_factor(r):
    a, b = nz(r, -5, 5), nz(r, -5, 5)
    if a == b: return None
    v = a - b
    return Q(f"Find $\\displaystyle\\lim_{{x\\to{a}}} \\dfrac{{{L(sp.expand((x - a) * (x - b)))}}}{{x {sgn(-a)}}}$.", str(v), num(v), str(v), ["Factorise the numerator.", f"Cancel $(x {sgn(-a)})$ to leave $x {sgn(-b)}$.", f"$= {v}$"], 2)

@ch("limits", 2)
def li_small(r):
    a, b = nz(r, 1, 6), nz(r, 1, 6)
    k = r.choice(["sin", "tan", "1-cos", "exp"])
    if k == "sin": f, v = sp.sin(a * x) / (b * x), R(a, b)
    elif k == "tan": f, v = sp.tan(a * x) / sp.sin(b * x), R(a, b)
    elif k == "1-cos": f, v = (1 - sp.cos(a * x)) / x ** 2, R(a * a, 2)
    else: f, v = (sp.exp(a * x) - 1) / (b * x), R(a, b)
    return Q(f"Find $\\displaystyle\\lim_{{x\\to 0}} {L(f)}$.", L(v), num(v), C(v), ["Use the small-$x$ approximations (or Maclaurin series).", "Keep the leading terms.", f"$= {L(v)}$"], 2)

@ch("limits", 2)
def li_geometric_series(r):
    p_, q_ = r.randint(1, 5), r.randint(2, 7)
    if p_ >= q_: return None
    a = r.randint(1, 9)
    v = R(a * p_, q_) / (1 - R(p_, q_))
    nn = sp.Symbol("n")
    return Q(f"Find $\\displaystyle\\sum_{{n=1}}^{{\\infty}} {a}\\left(\\dfrac{{{p_}}}{{{q_}}}\\right)^n$.", L(v), num(v), C(v), [f"Geometric with first term ${L(R(a * p_, q_))}$ and ratio ${L(R(p_, q_))}$.", "$S = \\dfrac{a}{1 - r}$", f"$= {L(v)}$"], 2)

@ch("limits", 3)
def li_conj(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    v = R(a - b, 2)
    return Q(f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\left(\\sqrt{{n^2 + {a}n}} - \\sqrt{{n^2 + {b}n}}\\right)$.", L(v), num(v), C(v), ["Multiply and divide by the conjugate.", f"$= \\dfrac{{{a - b}n}}{{\\sqrt{{n^2 + {a}n}} + \\sqrt{{n^2 + {b}n}}}}$", f"$\\to {L(v)}$"], 3)

@ch("limits", 3)
def li_e_limit(r):
    a, b = nz(r, -4, 4), r.randint(1, 4)
    v = sp.exp(a * b)
    return Q(f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\left(1 {sgn(a)}\\dfrac{{1}}{{n}}\\right)^{{{b}n}}$." .replace("+ 1\\dfrac", "+ \\dfrac").replace("- 1\\dfrac", "- \\dfrac") if abs(a) == 1 else f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\left(1 {sgn(a)}\\dfrac{{{abs(a)}}}{{n}}\\right)^{{{b}n}}$." .replace(f"{sgn(a)}", "+" if a > 0 else "-"), L(v), num(v), C(v),
             ["$\\left(1 + \\dfrac an\\right)^n \\to e^a$.", f"Raise to the power ${b}$.", f"$= {L(v)}$"], 3)

@ch("limits", 4)
def li_lhopital(r):
    k = r.choice(["xlnx", "sinx-x", "ln1+x", "tan-sin"])
    a = r.randint(1, 4)
    if k == "xlnx": f, pt = x ** a * sp.log(x), 0
    elif k == "sinx-x": f, pt = (sp.sin(a * x) - a * x) / x ** 3, 0
    elif k == "ln1+x": f, pt = (sp.log(1 + a * x) - a * x) / x ** 2, 0
    else: f, pt = (sp.tan(a * x) - sp.sin(a * x)) / x ** 3, 0
    v = sp.limit(f, x, pt, "+")
    return Q(f"Find $\\displaystyle\\lim_{{x\\to 0^+}} {L(f)}$.", L(v), num(v), C(v), ["Use L'Hôpital's rule or Maclaurin series.", "Expand to enough terms for the leading behaviour.", f"$= {L(v)}$"], 4)

@ch("limits", 4)
def li_telescoping_inf(r):
    k = r.randint(1, 4)
    nn = sp.Symbol("n")
    v = sp.summation(1 / (nn * (nn + k)), (nn, 1, sp.oo))
    return Q(f"Find $\\displaystyle\\sum_{{n=1}}^{{\\infty}} \\dfrac{{1}}{{n(n + {k})}}$.", L(v), num(v), C(v), [f"$\\dfrac1{{n(n + {k})}} = \\dfrac1{{{k}}}\\left(\\dfrac1n - \\dfrac1{{n + {k}}}\\right)$", "The partial sums telescope.", f"$= {L(v)}$"], 4)

@ch("limits", 5)
def li_power_series_radius(r):
    a, p_ = r.randint(2, 9), r.choice([1, 2, 3])
    v = R(1, a)
    return Q(f"Find the radius of convergence of $\\displaystyle\\sum_{{n=1}}^{{\\infty}} n^{{{p_}}}{a}^nx^n$.", L(v), num(v), C(v), ["Ratio test: $\\left\\lvert\\dfrac{a_{n+1}}{a_n}\\right\\rvert \\to " + f"{a}\\lvert x\\rvert$.", f"Converges when ${a}\\lvert x\\rvert < 1$.", f"$R = {L(v)}$"], 4)

@ch("limits", 5)
def li_series_value(r):
    k = r.choice(["n/2^n", "n^2/2^n", "1/n!", "(-1)^n/n", "1/n^2"])
    nn = sp.Symbol("n")
    a = r.choice([2, 3, 4])
    if k == "n/2^n": e, v = nn / sp.Integer(a) ** nn, sp.summation(nn / sp.Integer(a) ** nn, (nn, 1, sp.oo))
    elif k == "n^2/2^n": e, v = nn ** 2 / sp.Integer(a) ** nn, sp.summation(nn ** 2 / sp.Integer(a) ** nn, (nn, 1, sp.oo))
    elif k == "1/n!": e, v = sp.Integer(a) ** nn / sp.factorial(nn), sp.exp(a) - 1
    elif k == "(-1)^n/n": e, v = (-1) ** (nn + 1) / (nn * sp.Integer(a) ** nn), sp.log(1 + R(1, a))
    else: e, v = 1 / nn ** 2, sp.pi ** 2 / 6
    v = sp.simplify(v)
    return Q(f"Find the exact value of $\\displaystyle\\sum_{{n=1}}^{{\\infty}} {L(e)}$.", L(v), num(v), C(v), ["Relate it to a known series: differentiate a geometric series, or use $e^x$, $\\ln(1 + x)$ or the Basel sum.", "Substitute the right value of $x$.", f"$= {L(v)}$"], 5)

@ch("limits", 5)
def li_squeeze(r):
    a, b = r.randint(1, 9), r.randint(2, 9)
    k = r.choice(["sin", "cos", "floor"])
    nn = sp.Symbol("n")
    if k == "floor":
        v = R(a, 1)
        q = f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\dfrac{{\\lfloor {a}n \\rfloor}}{{n}}$."
    else:
        v = 0
        q = f"Find $\\displaystyle\\lim_{{n\\to\\infty}} \\dfrac{{{a}\\{k}(n^{{{b}}})}}{{n}}$."
    return Q(q, L(v), num(v), C(v), ["Squeeze: bound the expression above and below by sequences with the same limit.", "Both bounds tend to the same value.", f"$= {L(v)}$"], 3)

# ================================================================ multivariable calculus
@ch("multivar", 1)
def mv_partial(r):
    a, b, c_, p_, q_ = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5), r.randint(1, 3), r.randint(1, 3)
    f = a * x ** p_ * y ** q_ + b * x ** 2 + c_ * y
    k = r.choice(["x", "y"])
    d = sp.diff(f, x if k == "x" else y)
    return Q(f"Find $\\dfrac{{\\partial f}}{{\\partial {k}}}$ for $f(x, y) = {L(f)}$.", L(d), expr(d), C(d), [f"Treat {'$y$' if k == 'x' else '$x$'} as a constant.", "Differentiate term by term.", f"$= {L(d)}$"], 1)

@ch("multivar", 2)
def mv_gradient(r):
    a, b, c_ = nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4)
    f = a * x ** 2 * y + b * y ** 2 + c_ * x
    x0, y0 = r.randint(-2, 2), r.randint(-2, 2)
    g = (sp.diff(f, x).subs({x: x0, y: y0}), sp.diff(f, y).subs({x: x0, y: y0}))
    return Q(f"Find $\\nabla f$ at $({x0}, {y0})$ for $f = {L(f)}$.", f"({g[0]}, {g[1]})", tup(list(g)), f"({g[0]}, {g[1]})", [f"$f_x = {L(sp.diff(f, x))}$, $f_y = {L(sp.diff(f, y))}$.", "Substitute the point.", f"$({g[0]}, {g[1]})$"], 2)

@ch("multivar", 2)
def mv_double_rect(r):
    a, b = r.randint(1, 3), r.randint(1, 3)
    f = r.choice([x * y, x ** 2 + y, x + y ** 2, x * y ** 2, 2 * x + 3 * y])
    v = sp.integrate(f, (x, 0, a), (y, 0, b))
    return Q(f"Evaluate $\\displaystyle\\int_0^{{{b}}}\\!\\int_0^{{{a}}} ({L(f)})\\,dx\\,dy$.", L(v), num(v), C(v), ["Integrate in $x$ first, treating $y$ as constant.", "Then integrate the result in $y$.", f"$= {L(v)}$"], 2)

@ch("multivar", 3)
def mv_directional(r):
    a, b = nz(r, -3, 3), nz(r, -3, 3)
    f = a * x ** 2 + b * x * y + y ** 3
    x0, y0 = r.randint(-2, 2), r.randint(-2, 2)
    u = r.choice([(3, 4), (4, 3), (1, 0), (0, 1), (-3, 4), (5, 12)])
    n_ = math.hypot(*u)
    gx, gy = sp.diff(f, x).subs({x: x0, y: y0}), sp.diff(f, y).subs({x: x0, y: y0})
    v = R(int(gx * u[0] + gy * u[1]), int(n_))
    return Q(f"Find the directional derivative of $f = {L(f)}$ at $({x0}, {y0})$ in the direction of $({u[0]}, {u[1]})$.", L(v), num(v), C(v), [f"$\\nabla f = ({gx}, {gy})$ at the point.", f"Unit vector $\\tfrac{{1}}{{{int(n_)}}}({u[0]}, {u[1]})$.", f"$D_{{\\mathbf u}}f = {L(v)}$"], 3)

@ch("multivar", 3)
def mv_stationary(r):
    a, b = r.choice([1, 2, 3]), r.choice([1, 2, 3])
    p_, q_ = r.randint(-3, 3), r.randint(-3, 3)
    s_ = r.choice([1, -1])
    f = sp.expand(a * (x - p_) ** 2 + s_ * b * (y - q_) ** 2)
    kind = "minimum" if s_ > 0 else "saddle point"
    return Q(f"Find the stationary point of $f(x, y) = {L(f)}$.", f"({p_}, {q_})", tup([p_, q_]), f"({p_}, {q_})", ["Set $f_x = 0$ and $f_y = 0$.", f"$x = {p_}$, $y = {q_}$", f"$({p_}, {q_})$, a {kind}"], 3)

@ch("multivar", 4)
def mv_polar_integral(r):
    a = r.randint(1, 4)
    k = r.choice(["r2", "disc", "gauss"])
    if k == "r2": v = sp.pi * a ** 4 / 2; q = f"Evaluate $\\displaystyle\\iint_D (x^2 + y^2)\\,dA$ where $D$ is the disc $x^2 + y^2 \\le {a * a}$."
    elif k == "disc": v = 2 * sp.pi * a ** 3 / 3; q = f"Evaluate $\\displaystyle\\iint_D \\sqrt{{x^2 + y^2}}\\,dA$ where $D$ is the disc $x^2 + y^2 \\le {a * a}$."
    else: v = sp.pi * (1 - sp.exp(-a * a)); q = f"Evaluate $\\displaystyle\\iint_D e^{{-(x^2 + y^2)}}\\,dA$ where $D$ is the disc $x^2 + y^2 \\le {a * a}$."
    return Q(q, L(v), num(v), C(v), ["Change to polar coordinates: $dA = r\\,dr\\,d\\theta$.", f"$r$ from $0$ to ${a}$, $\\theta$ from $0$ to $2\\pi$.", f"$= {L(v)}$"], 4)

@ch("multivar", 4)
def mv_lagrange(r):
    a, b, c_ = nz(r, 1, 5), nz(r, 1, 5), r.randint(2, 20)
    # max of xy subject to a x + b y = c  -> x = c/2a, y = c/2b, max = c^2/(4ab)
    v = R(c_ * c_, 4 * a * b)
    return Q(f"Find the maximum of $xy$ subject to ${L(a * x + b * y)} = {c_}$.", L(v), num(v), C(v), [f"Lagrange: $y = {a}\\lambda$, $x = {b}\\lambda$.", f"So $x = {L(R(c_, 2 * a))}$, $y = {L(R(c_, 2 * b))}$.", f"Maximum $= {L(v)}$"], 4)

@ch("multivar", 5)
def mv_triangle_region(r):
    a = r.randint(1, 4)
    f = r.choice([x, y, x * y, x + y, sp.Integer(1)])
    v = sp.integrate(f, (y, 0, a - x), (x, 0, a))
    return Q(f"Evaluate $\\displaystyle\\iint_T {L(f)}\\,dA$ where $T$ is the triangle with vertices $(0,0)$, $({a},0)$, $(0,{a})$.", L(v), num(v), C(v), [f"$y$ runs from $0$ to ${a} - x$, then $x$ from $0$ to ${a}$.", "Integrate the inner integral first.", f"$= {L(v)}$"], 4)

@ch("multivar", 5)
def mv_jacobian(r):
    a, b, c_, d = nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4)
    J = a * d - b * c_
    if J == 0: return None
    area = r.randint(1, 9)
    res = abs(J) * area
    return Q(f"Under $x = {L(a * u + b * v)}$, $y = {L(c_ * u + d * v)}$, a region of area ${area}$ in the $uv$-plane maps to a region in the $xy$-plane. Find its area.", str(res), num(res), str(res), ["The Jacobian $\\dfrac{\\partial(x, y)}{\\partial(u, v)}$ is the determinant of the coefficients.", f"$J = {J}$", f"Area $= \\lvert J\\rvert \\times {area} = {res}$"], 3)

# ================================================================ numerical methods
@ch("numerical", 1)
def nu_sign_change(r):
    a, b = r.randint(-5, 5), r.randint(-9, 9)
    f = x ** 3 + a * x + b
    for k in range(-5, 6):
        if f.subs(x, k) * f.subs(x, k + 1) < 0:
            return Q(f"Show that $f(x) = {L(f)}$ has a root between two consecutive integers, and give the smaller of those integers (try from ${k - 2}$ upwards).", str(k), num(k), str(k),
                     [f"$f({k}) = {f.subs(x, k)}$, $f({k + 1}) = {f.subs(x, k + 1)}$.", "Sign change and $f$ is continuous.", f"Root between ${k}$ and ${k + 1}$"], 2)
    return None

@ch("numerical", 1)
def nu_iterate(r):
    a, b = r.randint(2, 9), r.randint(1, 5)
    x0 = r.randint(1, 3)
    xs = [x0]
    for _ in range(3): xs.append((a * xs[-1] + b) ** (1 / 3))
    return Q(f"Use $x_{{n+1}} = \\sqrt[3]{{{a}x_n + {b}}}$ with $x_0 = {x0}$ to find $x_3$ to 4 d.p.", f"{xs[3]:.4f}", num(xs[3], tol=0.00006), f"{xs[3]:.4f}", [f"$x_1 = {xs[1]:.5f}$", f"$x_2 = {xs[2]:.5f}$", f"$x_3 = {xs[3]:.4f}$"], 2)

@ch("numerical", 2)
def nu_trapezium(r):
    k = r.choice(["sqrt", "recip", "exp", "ln"])
    a, n_ = r.randint(0, 2), r.choice([2, 4])
    h = R(1, 2) if n_ == 4 else 1
    b = a + n_ * h
    f = {"sqrt": S(1 + x ** 2), "recip": 1 / (1 + x), "exp": sp.exp(-x ** 2), "ln": sp.log(2 + x)}[k]
    ys = [float(f.subs(x, a + i * h)) for i in range(n_ + 1)]
    v = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    return Q(f"Use the trapezium rule with ${n_}$ strips to estimate $\\displaystyle\\int_{{{a}}}^{{{L(b)}}} {L(f)}\\,dx$, to 4 s.f.", fmt(v, 4), num(v, tol=0.0006 * abs(v)), fmt(v, 4),
             [f"$h = {L(h)}$; $y$-values: {', '.join(f'{yv:.4f}' for yv in ys)}.", "$\\tfrac h2[y_0 + y_n + 2(y_1 + \\cdots + y_{n-1})]$", f"$\\approx {fmt(v, 4)}$"], 3)

@ch("numerical", 2)
def nu_newton_one(r):
    a, b = r.randint(2, 30), r.choice([2, 3])
    x0 = round(a ** (1 / b)) + r.choice([0, 1])
    f = x ** b - a
    x1 = x0 - float(f.subs(x, x0)) / float(sp.diff(f, x).subs(x, x0))
    return Q(f"Apply one step of Newton's method to $f(x) = {L(f)}$ with $x_0 = {x0}$. Give $x_1$ to 4 d.p.", f"{x1:.4f}", num(x1, tol=0.00006), f"{x1:.4f}", [f"$f'(x) = {L(sp.diff(f, x))}$", f"$x_1 = {x0} - \\dfrac{{f({x0})}}{{f'({x0})}}$", f"$x_1 = {x1:.4f}$"], 2)

@ch("numerical", 3)
def nu_newton_root(r):
    a, b = r.randint(-6, 6), r.randint(-9, 9)
    f = x ** 3 + a * x + b
    roots = [float(z) for z in sp.Poly(f, x).nroots() if abs(sp.im(z)) < 1e-12]
    if not roots: return None
    rt = max(roots)
    return Q(f"Use Newton's method to find the largest real root of ${L(f)} = 0$ to 4 d.p.", f"{rt:.4f}", num(rt, tol=0.00006), f"{rt:.4f}", [f"$x_{{n+1}} = x_n - \\dfrac{{{L(f).replace('x', 'x_n')}}}{{{L(sp.diff(f, x)).replace('x', 'x_n')}}}$", "Start from a sign-change estimate and iterate until the 4th d.p. is stable.", f"$x = {rt:.4f}$"], 4)

@ch("numerical", 3)
def nu_simpson(r):
    k = r.choice(["sin", "exp", "recip", "sqrt"])
    f = {"sin": sp.sin(x), "exp": sp.exp(x ** 2 / 4), "recip": 1 / (1 + x ** 2), "sqrt": S(x + 1)}[k]
    a, b = 0, r.choice([1, 2])
    h = R(b, 4)
    ys = [float(f.subs(x, a + i * h)) for i in range(5)]
    v = float(h) / 3 * (ys[0] + 4 * ys[1] + 2 * ys[2] + 4 * ys[3] + ys[4])
    return Q(f"Use Simpson's rule with 4 strips to estimate $\\displaystyle\\int_0^{{{b}}} {L(f)}\\,dx$, to 5 s.f.", fmt(v, 5), num(v, tol=0.00006 * abs(v)), fmt(v, 5),
             [f"$h = {L(h)}$", "$\\tfrac h3[y_0 + 4y_1 + 2y_2 + 4y_3 + y_4]$", f"$\\approx {fmt(v, 5)}$"], 3)

@ch("numerical", 4)
def nu_euler(r):
    a, h, n_ = r.choice([1, 2, -1]), r.choice([0.1, 0.2, 0.25]), r.choice([2, 3, 4])
    y0 = r.randint(1, 3)
    fxy = lambda X_, Y_: X_ + a * Y_
    X_, Y_ = 0.0, float(y0)
    for _ in range(n_): Y_ += h * fxy(X_, Y_); X_ += h
    return Q(f"Use Euler's method with $h = {h}$ to estimate $y({fmt(n_ * h)})$ for $\\dfrac{{dy}}{{dx}} = x {sgn(a)}y$, $y(0) = {y0}$, to 4 s.f." .replace("+ 1y", "+ y").replace("- 1y", "- y"), fmt(Y_, 4), num(Y_, tol=0.0006 * abs(Y_)), fmt(Y_, 4),
             ["$y_{n+1} = y_n + hf(x_n, y_n)$", f"Repeat ${n_}$ times.", f"$y \\approx {fmt(Y_, 4)}$"], 3)

@ch("numerical", 4)
def nu_iter_converge(r):
    a, b = r.randint(2, 6), r.randint(1, 4)
    # g(x) = (x^2 + b)/a : fixed points x^2 - a x + b = 0 ; converges where |g'| = |2x/a| < 1
    disc = a * a - 4 * b
    if disc <= 0: return None
    r1, r2 = (a - math.sqrt(disc)) / 2, (a + math.sqrt(disc)) / 2
    good = r1 if abs(2 * r1 / a) < 1 else (r2 if abs(2 * r2 / a) < 1 else None)
    if good is None: return None
    return Q(f"The iteration $x_{{n+1}} = \\dfrac{{x_n^2 + {b}}}{{{a}}}$ has two fixed points. Find, to 4 d.p., the one it converges to when started close to it.", f"{good:.4f}", num(good, tol=0.00006), f"{good:.4f}",
             [f"Fixed points solve $x^2 - {a}x + {b} = 0$: ${r1:.4f}$ and ${r2:.4f}$.", f"$g'(x) = \\dfrac{{2x}}{{{a}}}$; convergence needs $\\lvert g'\\rvert < 1$.", f"Converges to ${good:.4f}$"], 4)

@ch("numerical", 5)
def nu_trap_error(r):
    a = r.randint(1, 3)
    n_ = r.choice([2, 4, 5, 10])
    # exact vs trapezium for x^2 on [0, a]: error = a^3/(6 n^2)
    v = R(a ** 3, 6 * n_ * n_)
    return Q(f"The trapezium rule with ${n_}$ equal strips is used to estimate $\\displaystyle\\int_0^{{{a}}} x^2\\,dx$. Find the exact error (estimate minus true value).", L(v), num(v), C(v),
             [f"Error formula $\\dfrac{{(b - a)h^2}}{{12}}f''(\\xi)$ with $f'' = 2$ (constant) and $h = {L(R(a, n_))}$.", f"$= \\dfrac{{{a} \\times ({L(R(a, n_))})^2}}{{12}} \\times 2$", f"$= {L(v)}$"], 5)

@ch("numerical", 5)
def nu_newton_sqrt(r):
    a = r.choice([2, 3, 5, 6, 7, 10, 11, 13])
    x0 = r.randint(1, 3)
    xs = [R(x0)]
    for _ in range(2): xs.append((xs[-1] + a / xs[-1]) / 2)
    return Q(f"Newton's method for $x^2 - {a} = 0$ gives $x_{{n+1}} = \\tfrac12\\left(x_n + \\dfrac{{{a}}}{{x_n}}\\right)$. Starting at $x_0 = {x0}$, find $x_2$ as an exact fraction.", L(xs[2]), num(xs[2]), C(xs[2]),
             [f"$x_1 = {L(xs[1])}$", f"$x_2 = \\tfrac12\\left({L(xs[1])} + \\dfrac{{{a}}}{{{L(xs[1])}}}\\right)$", f"$= {L(xs[2])}$"], 4)
