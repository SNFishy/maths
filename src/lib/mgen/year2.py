"""University Year 2 generators: chapters 47-55."""
import math
import sympy as sp
from scipy import stats as SS
from .core import *

I = sp.I


def vt(vv):
    return "\\begin{pmatrix}" + " \\\\ ".join(L(e_) for e_ in vv) + "\\end{pmatrix}"


def _f2(r):
    a_, b_, c_ = nz(r, -4, 4), nz(r, -4, 4), r.randint(-3, 3)
    return r.choice([a_ * x ** 2 * y + b_ * y ** 3, x ** 2 + a_ * x * y + b_ * y ** 2, sp.exp(a_ * x) * sp.sin(b_ * y), x * sp.log(y) + c_ * y, sp.sin(x * y) + a_ * x, x ** 3 * y ** 2 + b_ * x])


# ================================================================== 47 Multivariable calculus
@gen(47, "Partial derivatives")
def g_partial(r):
    f = _f2(r)
    var = r.choice([x, y])
    d = sp.diff(f, var)
    return Q(f"Find $\\dfrac{{\\partial f}}{{\\partial {var}}}$ for $f(x, y) = {L(f)}$.", L(d), expr(d), C(d), [f"Treat ${'y' if var == x else 'x'}$ as a constant.", f"$= {L(d)}$"], marks=2)


@gen(47, "Gradient and directional derivative")
def g_directional(r):
    f = x ** 2 + nz(r, -3, 3) * x * y + nz(r, -3, 3) * y ** 2
    P0 = (r.randint(-3, 3), r.randint(-3, 3))
    gv = [sp.diff(f, v0).subs({x: P0[0], y: P0[1]}) for v0 in (x, y)]
    u0 = r.choice([(3, 4), (4, 3), (1, 0), (0, 1), (-3, 4), (5, 12), (1, 1)])
    nrm = sp.sqrt(u0[0] ** 2 + u0[1] ** 2)
    D = (gv[0] * u0[0] + gv[1] * u0[1]) / nrm
    return Q(f"Find the directional derivative of $f = {L(f)}$ at $({P0[0]}, {P0[1]})$ in the direction of ${vt(u0)}$.", L(sp.radsimp(D)), exact_num(D), C(sp.radsimp(D)),
             [f"$\\nabla f = {vt(gv)}$ at the point", f"Unit vector $\\dfrac{{1}}{{{L(nrm)}}}{vt(u0)}$", f"$D_{{\\mathbf u}}f = {L(sp.radsimp(D))}$"], marks=3)


@gen(47, "Classifying stationary points")
def g_classify2(r):
    a_, b_ = r.choice([1, -1]), r.choice([1, -1])
    p0, q0 = r.randint(-3, 3), r.randint(-3, 3)
    kind = r.choice(["min", "max", "saddle"])
    if kind == "min":
        f = (x - p0) ** 2 + 2 * (y - q0) ** 2
    elif kind == "max":
        f = -(x - p0) ** 2 - 3 * (y - q0) ** 2
    else:
        f = (x - p0) ** 2 - (y - q0) ** 2
    f = sp.expand(f + r.randint(-5, 5))
    ans = {"min": "minimum", "max": "maximum", "saddle": "saddle point"}[kind]
    return Q(f"$f(x, y) = {L(f)}$ has one stationary point, at $({p0}, {q0})$. Is it a minimum, maximum or saddle point?", f"\\text{{{ans}}}", text(ans, ans.split()[0]), ans,
             [f"$f_{{xx}} = {sp.diff(f, x, 2)}$, $f_{{yy}} = {sp.diff(f, y, 2)}$, $f_{{xy}} = {sp.diff(f, x, y)}$", f"$D = f_{{xx}}f_{{yy}} - f_{{xy}}^2 = {sp.diff(f, x, 2) * sp.diff(f, y, 2) - sp.diff(f, x, y) ** 2}$", f"So it is a {ans}."], marks=3)


@gen(47, "Double integrals")
def g_double_int(r):
    f = r.choice([x * y, x ** 2 + y, x + 2 * y, x * y ** 2, sp.exp(x + y)])
    a0, b0, c0, d0 = 0, r.randint(1, 3), 0, r.randint(1, 3)
    kind = r.choice(["rect", "tri"])
    if kind == "rect":
        V = sp.integrate(f, (x, a0, b0), (y, c0, d0))
        return Q(f"Evaluate $\\displaystyle\\int_{{{c0}}}^{{{d0}}}\\int_{{{a0}}}^{{{b0}}} {L(f)}\\,dx\\,dy$.", L(V), exact_num(V), C(V), ["Integrate in $x$, then in $y$.", f"$= {L(V)}$"], marks=3)
    V = sp.integrate(f, (y, 0, x), (x, 0, b0))
    return Q(f"Evaluate $\\displaystyle\\iint_R {L(f)}\\,dA$ where $R$ is the triangle $0 \\le y \\le x \\le {b0}$.", L(V), exact_num(V), C(V), [f"$\\displaystyle\\int_0^{{{b0}}}\\int_0^x {L(f)}\\,dy\\,dx$", f"$= {L(V)}$"], marks=4)


@gen(47, "Polar coordinates in double integrals")
def g_polar_double(r):
    R0 = r.randint(1, 4)
    f = r.choice([x ** 2 + y ** 2, sp.Integer(1), sp.sqrt(x ** 2 + y ** 2), sp.exp(-(x ** 2 + y ** 2))])
    rr = sp.Symbol("r", positive=True)
    fp = f.subs({x: rr * sp.cos(th), y: rr * sp.sin(th)})
    V = sp.simplify(sp.integrate(sp.simplify(fp) * rr, (rr, 0, R0), (th, 0, 2 * sp.pi)))
    return Q(f"Evaluate $\\displaystyle\\iint_D {L(f)}\\,dA$ where $D$ is the disc $x^2 + y^2 \\le {R0 * R0}$.", L(V), exact_num(V), C(V), ["$dA = r\\,dr\\,d\\theta$", f"$= {L(V)}$"], marks=4)


@gen(47, "Lagrange multipliers")
def g_lagrange_mult(r):
    S = r.randint(2, 12)
    kind = r.choice(["xy", "sumsq"])
    if kind == "xy":
        V = sp.Rational(S * S, 4)
        return Q(f"Find the maximum of $f = xy$ subject to $x + y = {S}$.", L(V), exact_num(V), C(V), ["$\\nabla f = \\lambda\\nabla g$: $y = \\lambda$, $x = \\lambda$", f"$x = y = {L(sp.Rational(S, 2))}$", f"$f = {L(V)}$"], marks=4)
    V = sp.Rational(S * S, 2)
    return Q(f"Find the minimum of $x^2 + y^2$ subject to $x + y = {S}$.", L(V), exact_num(V), C(V), ["$2x = \\lambda$, $2y = \\lambda$ so $x = y$", f"$x = y = {L(sp.Rational(S, 2))}$", f"$= {L(V)}$"], marks=4)


@gen(47, "Jacobians")
def g_jacobian(r):
    kind = r.choice(["polar", "lin", "sph"])
    if kind == "lin":
        M = sp.Matrix(2, 2, lambda i, j: nz(r, -4, 4))
        d = M.det()
        return Q(f"Find the Jacobian $\\dfrac{{\\partial(x, y)}}{{\\partial(u, v)}}$ for $x = {L(M[0, 0] * u + M[0, 1] * v)}$, $y = {L(M[1, 0] * u + M[1, 1] * v)}$.", str(d), num(d), str(d), ["Determinant of the matrix of partial derivatives", f"$= {d}$"], marks=2)
    rr = sp.Symbol("r")
    if kind == "polar":
        return Q("Find the Jacobian $\\dfrac{\\partial(x, y)}{\\partial(r, \\theta)}$ for polar coordinates $x = r\\cos\\theta$, $y = r\\sin\\theta$.", "r", expr(rr), "r", ["$\\begin{vmatrix}\\cos\\theta & -r\\sin\\theta\\\\ \\sin\\theta & r\\cos\\theta\\end{vmatrix} = r$"], marks=2)
    return Q("Spherical coordinates $x = r\\sin\\phi\\cos\\theta$, $y = r\\sin\\phi\\sin\\theta$, $z = r\\cos\\phi$. The Jacobian is $r^2\\sin\\phi$. Use it to find the volume of a ball of radius 2.", "\\frac{32\\pi}{3}", exact_num(32 * sp.pi / 3), "32pi/3",
             ["$\\displaystyle\\int_0^{2\\pi}\\int_0^\\pi\\int_0^2 r^2\\sin\\phi\\,dr\\,d\\phi\\,d\\theta$", "$= \\frac{8}{3}\\cdot2\\cdot2\\pi = \\frac{32\\pi}{3}$"], marks=3)


# ================================================================== 48 Vector calculus
def _field(r):
    a_, b_, c_ = nz(r, -3, 3), nz(r, -3, 3), nz(r, -3, 3)
    return r.choice([(x * y, y * z, z * x), (a_ * x ** 2, b_ * y ** 2, c_ * z ** 2), (y * z, x * z, x * y), (x + y, y - z, a_ * z), (x ** 2 * y, b_ * y * z, x * z ** 2), (sp.sin(y), sp.cos(x), z)])


@gen(48, "Divergence")
def g_div(r):
    F = _field(r)
    d = sum(sp.diff(F[i], v0) for i, v0 in enumerate((x, y, z)))
    return Q(f"Find $\\nabla\\cdot\\mathbf F$ for $\\mathbf F = ({L(F[0])}, {L(F[1])}, {L(F[2])})$.", L(d), expr(d), C(d), ["$\\nabla\\cdot\\mathbf F = \\partial_x F_1 + \\partial_y F_2 + \\partial_z F_3$", f"$= {L(d)}$"], marks=2)


@gen(48, "Curl")
def g_curl(r):
    F = _field(r)
    cu = [sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x), sp.diff(F[1], x) - sp.diff(F[0], y)]
    P0 = [r.randint(-2, 2) for _ in range(3)]
    cv = [sp.nsimplify(c0.subs({x: P0[0], y: P0[1], z: P0[2]})) for c0 in cu]
    return Q(f"Find $\\nabla\\times\\mathbf F$ at $({P0[0]}, {P0[1]}, {P0[2]})$ for $\\mathbf F = ({L(F[0])}, {L(F[1])}, {L(F[2])})$. (Type three components.)", f"({', '.join(L(c0) for c0 in cv)})", tup([exact_num(c0) for c0 in cv]), f"({', '.join(C(c0) for c0 in cv)})",
             [f"$\\nabla\\times\\mathbf F = ({L(cu[0])}, {L(cu[1])}, {L(cu[2])})$", f"At the point: $({', '.join(L(c0) for c0 in cv)})$"], marks=3)


@gen(48, "Potential functions")
def g_potential(r):
    a_, b_, c_ = nz(r, -3, 3), nz(r, -3, 3), r.randint(-3, 3)
    phi = a_ * x ** 2 * y + b_ * y * z ** 2 + c_ * x * z
    F = [sp.diff(phi, v0) for v0 in (x, y, z)]
    return Q(f"$\\mathbf F = ({L(F[0])}, {L(F[1])}, {L(F[2])})$ is conservative. Find a potential $\\phi$ with $\\nabla\\phi = \\mathbf F$.", L(phi) + " + c", expr(phi, c_=True), C(phi) + " + c", ["Integrate $F_1$ with respect to $x$, then match the other components.", f"$\\phi = {L(phi)} + c$"], marks=3)


@gen(48, "Line integrals")
def g_line_int(r):
    a_, b_ = nz(r, -3, 3), nz(r, -3, 3)
    F = (a_ * y, b_ * x)
    kind = r.choice(["seg", "circle"])
    if kind == "seg":
        P1 = (r.randint(-3, 3), r.randint(-3, 3))
        P2 = (r.randint(-3, 3), r.randint(-3, 3))
        xt, yt = P1[0] + (P2[0] - P1[0]) * t, P1[1] + (P2[1] - P1[1]) * t
        V = sp.integrate(F[0].subs({x: xt, y: yt}) * sp.diff(xt, t) + F[1].subs({x: xt, y: yt}) * sp.diff(yt, t), (t, 0, 1))
        return Q(f"Evaluate $\\displaystyle\\int_C {L(a_ * y)}\\,dx + {L(b_ * x)}\\,dy$ along the straight line from $({P1[0]}, {P1[1]})$ to $({P2[0]}, {P2[1]})$.", L(V), exact_num(V), C(V), [f"Parametrise $x = {L(xt)}$, $y = {L(yt)}$, $0 \\le t \\le 1$", f"$= {L(V)}$"], marks=3)
    R0 = r.randint(1, 3)
    V = (b_ - a_) * sp.pi * R0 ** 2
    return Q(f"Evaluate $\\displaystyle\\oint_C {L(a_ * y)}\\,dx + {L(b_ * x)}\\,dy$ anticlockwise round the circle $x^2 + y^2 = {R0 * R0}$.", L(V), exact_num(V), C(V), ["Green's theorem: $\\displaystyle\\iint (\\partial_x Q - \\partial_y P)\\,dA$", f"$= ({b_} - ({a_}))\\pi({R0})^2 = {L(V)}$"], marks=3)


@gen(48, "The divergence theorem")
def g_div_thm(r):
    F = _field(r)
    s0 = r.randint(1, 3)
    d = sum(sp.diff(F[i], v0) for i, v0 in enumerate((x, y, z)))
    V = sp.integrate(d, (x, 0, s0), (y, 0, s0), (z, 0, s0))
    return Q(f"Use the divergence theorem to find the outward flux of $\\mathbf F = ({L(F[0])}, {L(F[1])}, {L(F[2])})$ through the surface of the cube $[0, {s0}]^3$.", L(V), exact_num(V), C(V),
             [f"$\\nabla\\cdot\\mathbf F = {L(d)}$", f"$\\displaystyle\\iiint_{{[0,{s0}]^3}} {L(d)}\\,dV = {L(V)}$"], marks=4)


@gen(48, "The Laplacian")
def g_laplacian(r):
    f = r.choice([x ** 2 * y + y ** 3, x ** 3 - 3 * x * y ** 2, sp.exp(x) * sp.cos(y), x ** 2 + y ** 2 + z ** 2, x * y * z + x ** 4])
    lap = sum(sp.diff(f, v0, 2) for v0 in (x, y, z))
    return Q(f"Find $\\nabla^2 f$ for $f = {L(f)}$.", L(sp.simplify(lap)), expr(lap), C(lap), ["$\\nabla^2 f = f_{xx} + f_{yy} + f_{zz}$", f"$= {L(sp.simplify(lap))}$"], marks=2)


# ================================================================== 49 Complex analysis
@gen(49, "Residues")
def g_residue(r):
    a_ = r.randint(1, 4)
    kind = r.choice(["simple", "double", "exp"])
    if kind == "simple":
        b_ = r.choice([v0 for v0 in range(-4, 5) if v0 != a_])
        f, z0 = 1 / ((z - a_) * (z - b_)), a_
    elif kind == "double":
        f, z0 = 1 / (z ** 2 * (z - a_)), 0
    else:
        f, z0 = sp.exp(a_ * z) / z ** 2, 0
    res = sp.residue(f, z, z0)
    return Q(f"Find the residue of $f(z) = {L(f)}$ at $z = {z0}$.", L(res), exact_num(res), C(res),
             [{"simple": "Simple pole: $\\lim (z - z_0)f(z)$", "double": "Double pole: $\\lim \\frac{d}{dz}[(z - z_0)^2 f(z)]$", "exp": "Laurent series: coefficient of $1/z$"}[kind], f"$= {L(res)}$"], marks=3)


@gen(49, "Contour integrals by residues")
def g_contour(r):
    a_, b_ = r.randint(1, 3), r.randint(4, 7)
    Rr = r.choice([2, 3]) if a_ < 2 else 3.5
    Rr = a_ + 0.5
    f = 1 / ((z - a_) * (z - b_))
    res = sp.residue(f, z, a_)
    V = sp.simplify(2 * sp.pi * I * res)
    return Q(f"Evaluate $\\displaystyle\\oint_{{|z| = {fmt(Rr)}}} \\frac{{dz}}{{(z - {a_})(z - {b_})}}$ (anticlockwise).", L(V), cplx(V), C(V), [f"Only $z = {a_}$ is inside the contour.", f"Residue $= {L(res)}$", f"$2\\pi i \\times {L(res)} = {L(V)}$"], marks=3)


@gen(49, "Real integrals by contour integration")
def g_real_contour(r):
    a_ = r.randint(1, 5)
    kind = r.choice(["one", "sq"])
    if kind == "one":
        V = sp.pi / a_
        return Q(f"Use contour integration to evaluate $\\displaystyle\\int_{{-\\infty}}^{{\\infty}} \\frac{{dx}}{{x^2 + {a_ * a_}}}$.", L(V), exact_num(V), C(V), [f"Close in the upper half plane: pole at $z = {a_}i$", f"Residue $\\dfrac{{1}}{{{2 * a_}i}}$, so $2\\pi i\\cdot\\dfrac{{1}}{{{2 * a_}i}} = {L(V)}$"], marks=4)
    V = sp.pi / (2 * a_ ** 3)
    return Q(f"Evaluate $\\displaystyle\\int_{{-\\infty}}^{{\\infty}} \\frac{{dx}}{{(x^2 + {a_ * a_})^2}}$.", L(V), exact_num(V), C(V), [f"Double pole at $z = {a_}i$", f"$= {L(V)}$"], marks=5)


@gen(49, "Cauchy-Riemann equations")
def g_cauchy_riemann(r):
    a_, b_ = nz(r, -3, 3), r.randint(-3, 3)
    kind = r.choice(["quad", "cubic"])
    if kind == "quad":
        uu, vv = a_ * (x ** 2 - y ** 2) + b_ * x, 2 * a_ * x * y + b_ * y
    else:
        uu, vv = x ** 3 - 3 * x * y ** 2, 3 * x ** 2 * y - y ** 3
    return Q(f"$u(x, y) = {L(uu)}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$.", L(vv) + " + c", expr(vv, c_=True), C(vv) + " + c", ["$v_y = u_x$ and $v_x = -u_y$", f"$v = {L(vv)} + c$"], marks=4)


@gen(49, "Complex exponential and logarithm")
def g_cx_exp(r):
    kind = r.choice(["exp", "log", "pow"])
    if kind == "exp":
        a_, th0 = r.randint(0, 2), r.choice([sp.pi / 2, sp.pi, sp.pi / 3, sp.pi / 4, sp.pi / 6])
        zv = sp.expand(sp.exp(a_) * (sp.cos(th0) + I * sp.sin(th0)))
        return Q(f"Write $e^{{{a_} + i{L(th0)}}}$ in the form $a + bi$ (exact).", L(zv), cplx(zv), C(zv), ["$e^{a + ib} = e^a(\\cos b + i\\sin b)$", f"$= {L(zv)}$"], marks=2)
    if kind == "log":
        w = r.choice([-1, I, -I, 1 + I, 2, -2, 1 - I])
        zv = sp.log(sp.Abs(w)) + I * sp.arg(w)
        return Q(f"Find the principal value of $\\operatorname{{Log}}({L(w)})$.", L(sp.expand(zv)), cplx(zv), C(sp.expand(zv)), ["$\\operatorname{Log} w = \\ln|w| + i\\operatorname{Arg} w$", f"$= {L(sp.expand(zv))}$"], marks=2)
    v_ = sp.exp(-sp.pi / 2)
    return Q("Find the principal value of $i^i$.", L(v_), exact_num(v_), C(v_), ["$i^i = e^{i\\operatorname{Log} i} = e^{i\\cdot i\\pi/2}$", "$= e^{-\\pi/2}$"], marks=2)


@gen(49, "Laurent series")
def g_laurent(r):
    k0 = r.randint(1, 3)
    f = r.choice([sp.sin(z) / z ** (2 * k0), sp.exp(z) / z ** k0, sp.cos(z) / z ** (2 * k0 - 1)])
    co = sp.series(f, z, 0, 3).removeO().coeff(z, -1)
    return Q(f"Find the coefficient of $z^{{-1}}$ in the Laurent series of ${L(f)}$ about $z = 0$.", L(co), exact_num(co), C(co), ["Expand the numerator as a power series and divide.", f"$= {L(co)}$"], marks=3)


# ================================================================== 50 Inner product spaces
@gen(50, "Inner products and norms")
def g_ip(r):
    kind = r.choice(["vec", "func"])
    if kind == "vec":
        a_, b_ = [r.randint(-4, 4) for _ in range(4)], [r.randint(-4, 4) for _ in range(4)]
        v_ = sum(p0 * q0 for p0, q0 in zip(a_, b_))
        return Q(f"Find $\\langle \\mathbf u, \\mathbf v\\rangle$ for $\\mathbf u = ({', '.join(map(str, a_))})$ and $\\mathbf v = ({', '.join(map(str, b_))})$ (standard inner product).", str(v_), num(v_), str(v_), [f"$\\sum u_iv_i = {v_}$"], marks=1)
    f, g_ = r.choice([(x, x ** 2), (1 + x, x), (x ** 2, x ** 2), (sp.Integer(1), x ** 3), (x, 1 - x)])
    v_ = sp.integrate(f * g_, (x, 0, 1))
    return Q(f"With $\\langle f, g\\rangle = \\displaystyle\\int_0^1 f(x)g(x)\\,dx$, find $\\langle {L(f)}, {L(g_)}\\rangle$.", L(v_), exact_num(v_), C(v_), [f"$\\displaystyle\\int_0^1 {L(sp.expand(f * g_))}\\,dx$", f"$= {L(v_)}$"], marks=2)


@gen(50, "Orthogonal projection")
def g_projection(r):
    u0 = sp.Matrix([r.randint(-3, 3) for _ in range(3)])
    v0 = sp.Matrix([r.randint(-4, 4) for _ in range(3)])
    if u0.norm() == 0:
        return None
    pr = (v0.dot(u0) / u0.dot(u0)) * u0
    return Q(f"Find the orthogonal projection of ${vt(v0)}$ onto ${vt(u0)}$. (Type three components.)", vt(pr), tup([exact_num(c0) for c0 in pr]), f"({', '.join(C(c0) for c0 in pr)})", ["$\\mathrm{proj}_{\\mathbf u}\\mathbf v = \\dfrac{\\mathbf v\\cdot\\mathbf u}{\\mathbf u\\cdot\\mathbf u}\\mathbf u$", f"$= {vt(pr)}$"], marks=3)


@gen(50, "Gram-Schmidt")
def g_gram_schmidt(r):
    v1 = sp.Matrix([r.randint(-2, 2) for _ in range(3)])
    v2 = sp.Matrix([r.randint(-3, 3) for _ in range(3)])
    if v1.norm() == 0 or v1.cross(v2).norm() == 0:
        return None
    w2 = v2 - (v2.dot(v1) / v1.dot(v1)) * v1
    return Q(f"Apply Gram–Schmidt to $\\mathbf v_1 = {vt(v1)}$, $\\mathbf v_2 = {vt(v2)}$. Find the second orthogonal vector $\\mathbf w_2$ (before normalising; any non-zero multiple is fine).", vt(w2), direc(list(w2)), f"({', '.join(C(c0) for c0 in w2)})",
             ["$\\mathbf w_2 = \\mathbf v_2 - \\dfrac{\\langle\\mathbf v_2, \\mathbf v_1\\rangle}{\\langle\\mathbf v_1, \\mathbf v_1\\rangle}\\mathbf v_1$", f"$= {vt(w2)}$"], marks=3)


@gen(50, "Least squares")
def g_least_squares(r):
    xs = sorted(r.sample(range(0, 10), r.randint(4, 6)))
    m0, c0 = r.choice([1, 2, -1, 0.5, 3]), r.randint(-3, 5)
    ys = [round(m0 * x0 + c0 + r.choice([-1, 0, 1]), 1) for x0 in xs]
    n0 = len(xs)
    Sx, Sy, Sxx, Sxy = sum(xs), sum(ys), sum(x0 * x0 for x0 in xs), sum(x0 * y0 for x0, y0 in zip(xs, ys))
    b = (n0 * Sxy - Sx * Sy) / (n0 * Sxx - Sx * Sx)
    return Q(f"Find the gradient of the least-squares line through the points " + ", ".join(f"$({x0}, {fmt(y0, 3)})$" for x0, y0 in zip(xs, ys)) + ". Give 3 s.f.", fmt(b), num(b), fmt(b),
             ["Normal equations $\\mathbf A^T\\mathbf A\\boldsymbol\\beta = \\mathbf A^T\\mathbf y$", f"$b = \\dfrac{{n\\sum xy - \\sum x\\sum y}}{{n\\sum x^2 - (\\sum x)^2}} = {fmt(b)}$"], marks=4)


@gen(50, "Orthogonal complements")
def g_orth_complement(r):
    n_ = r.randint(3, 7)
    k_ = r.randint(1, n_ - 1)
    v_ = n_ - k_
    return Q(f"$W$ is a subspace of $\\mathbb R^{{{n_}}}$ with $\\dim W = {k_}$. Find $\\dim W^\\perp$.", str(v_), num(v_), str(v_), ["$\\dim W + \\dim W^\\perp = n$", f"$= {v_}$"], marks=1)


# ================================================================== 51 Rings and fields
@gen(51, "Linear congruences")
def g_congruence(r):
    m_ = r.choice([7, 9, 11, 13, 15, 17, 20, 21, 23])
    a_ = r.choice([a0 for a0 in range(2, m_) if math.gcd(a0, m_) == 1])
    x0 = r.randint(1, m_ - 1)
    b_ = (a_ * x0) % m_
    return Q(f"Solve ${a_}x \\equiv {b_} \\pmod{{{m_}}}$, giving $x$ with $0 \\le x < {m_}$.", str(x0), num(x0), str(x0), [f"${a_}^{{-1}} \\equiv {pow(a_, -1, m_)} \\pmod{{{m_}}}$", f"$x \\equiv {pow(a_, -1, m_)}\\times{b_} \\equiv {x0}$"], marks=2)


@gen(51, "Chinese remainder theorem")
def g_crt(r):
    m1, m2 = r.choice([(3, 5), (4, 7), (5, 7), (3, 8), (7, 9), (5, 11), (4, 9)])
    x0 = r.randint(0, m1 * m2 - 1)
    return Q(f"Find the smallest non-negative $x$ with $x \\equiv {x0 % m1} \\pmod{{{m1}}}$ and $x \\equiv {x0 % m2} \\pmod{{{m2}}}$.", str(x0), num(x0), str(x0), ["The moduli are coprime, so there is a unique solution mod " + str(m1 * m2) + ".", f"$x = {x0}$"], marks=3)


@gen(51, "Polynomial gcd")
def g_poly_gcd(r):
    a0, b0, c0 = r.sample(range(-4, 5), 3)
    f = sp.expand((x - a0) * (x - b0) * (x - c0 + 0))
    g_ = sp.expand((x - a0) * (x - b0) * (x - r.choice([v0 for v0 in range(-6, 7) if v0 not in (a0, b0, c0)])))
    gg = sp.gcd(f, g_)
    return Q(f"Find the monic gcd of ${L(f)}$ and ${L(g_)}$ in $\\mathbb Q[x]$.", L(gg), expr(gg), C(gg), ["Euclidean algorithm for polynomials (or factorise).", f"$= {L(gg)}$"], marks=3)


@gen(51, "Units and zero divisors")
def g_units(r):
    n_ = r.randint(6, 40)
    kind = r.choice(["units", "zd"])
    u_ = sp.totient(n_)
    v_ = u_ if kind == "units" else n_ - 1 - u_
    return Q(f"How many {'units' if kind == 'units' else 'non-zero zero divisors'} does $\\mathbb Z_{{{n_}}}$ have?", str(v_), num(v_), str(v_),
             [f"Units: $\\varphi({n_}) = {u_}$", *(["Every non-zero non-unit in $\\mathbb Z_n$ is a zero divisor."] if kind == "zd" else []), f"$= {v_}$"], marks=2)


@gen(51, "Finite fields")
def g_finite_field(r):
    p_, k0 = r.choice([2, 3, 5, 7]), r.randint(1, 4)
    kind = r.choice(["size", "mult", "irr"])
    if kind == "size":
        v_ = p_ ** k0
        return Q(f"An irreducible polynomial of degree ${k0}$ over $\\mathbb F_{{{p_}}}$ defines a field $\\mathbb F_{{{p_}}}[x]/(f)$. How many elements does it have?", str(v_), num(v_), str(v_), [f"$p^k = {p_}^{{{k0}}} = {v_}$"], marks=1)
    if kind == "mult":
        v_ = p_ ** k0 - 1
        return Q(f"What is the order of the (cyclic) multiplicative group of $\\mathbb F_{{{p_ ** k0}}}$?", str(v_), num(v_), str(v_), [f"$q - 1 = {v_}$"], marks=1)
    co = [r.randint(0, p_ - 1) for _ in range(2)]
    f = x ** 2 + co[0] * x + co[1]
    roots = [a0 for a0 in range(p_) if (a0 * a0 + co[0] * a0 + co[1]) % p_ == 0]
    ans = "irreducible" if not roots else "reducible"
    return Q(f"Is ${L(f)}$ irreducible over $\\mathbb F_{{{p_}}}$?", f"\\text{{{ans}}}", text(ans, "yes" if ans == "irreducible" else "no"), ans, [f"A quadratic is reducible iff it has a root. Roots in $\\mathbb F_{{{p_}}}$: {', '.join(map(str, roots)) or 'none'}", f"So it is {ans}."], marks=2)


# ================================================================== 52 Multivariate distributions and limit theorems
@gen(52, "Covariance and correlation")
def g_covariance(r):
    sx, sy, rho = r.randint(1, 6), r.randint(1, 6), r.choice([0.2, 0.5, -0.3, 0.8, -0.6])
    a_, b_ = nz(r, -3, 3), nz(r, -3, 3)
    kind = r.choice(["cov", "var"])
    cov = rho * sx * sy
    if kind == "cov":
        return Q(f"$\\mathrm{{SD}}(X) = {sx}$, $\\mathrm{{SD}}(Y) = {sy}$ and $\\rho(X, Y) = {rho}$. Find $\\mathrm{{Cov}}(X, Y)$.", fmt(cov, 4), num(cov), fmt(cov, 4), ["$\\mathrm{Cov} = \\rho\\sigma_X\\sigma_Y$", f"$= {fmt(cov, 4)}$"], marks=1)
    V = a_ * a_ * sx * sx + b_ * b_ * sy * sy + 2 * a_ * b_ * cov
    return Q(f"$\\mathrm{{Var}}(X) = {sx * sx}$, $\\mathrm{{Var}}(Y) = {sy * sy}$, $\\mathrm{{Cov}}(X, Y) = {fmt(cov, 4)}$. Find $\\mathrm{{Var}}({L(a_ * x + b_ * y).replace('x', 'X').replace('y', 'Y')})$.", fmt(V, 5), num(V), fmt(V, 5),
             ["$\\mathrm{Var}(aX + bY) = a^2\\mathrm{Var}X + b^2\\mathrm{Var}Y + 2ab\\,\\mathrm{Cov}$", f"$= {fmt(V, 5)}$"], marks=2)


@gen(52, "Marginal and conditional distributions")
def g_joint_table(r):
    W = [[r.randint(1, 6) for _ in range(3)] for _ in range(2)]
    tot = sum(map(sum, W))
    j = r.randint(0, 2)
    kind = r.choice(["marg", "cond"])
    if kind == "marg":
        v_ = sp.Rational(W[0][j] + W[1][j], tot)
        return Q(f"The joint pmf of $X \\in \\{{0, 1\\}}$ and $Y \\in \\{{0, 1, 2\\}}$ is $P(X = i, Y = j) = w_{{ij}}/{tot}$ with weights row $X=0$: {W[0]}, row $X=1$: {W[1]}. Find $P(Y = {j})$.", L(v_), exact_num(v_), C(v_), ["Sum the column.", f"$= {L(v_)}$"], marks=2)
    v_ = sp.Rational(W[1][j], W[0][j] + W[1][j])
    return Q(f"The joint pmf of $X \\in \\{{0, 1\\}}$ and $Y \\in \\{{0, 1, 2\\}}$ is $P(X = i, Y = j) = w_{{ij}}/{tot}$ with weights row $X=0$: {W[0]}, row $X=1$: {W[1]}. Find $P(X = 1 \\mid Y = {j})$.", L(v_), exact_num(v_), C(v_), ["$P(X = 1, Y = j)/P(Y = j)$", f"$= {L(v_)}$"], marks=2)


@gen(52, "The central limit theorem")
def g_clt(r):
    mu, sd, n0 = r.randint(10, 60), r.randint(2, 15), r.choice([25, 36, 49, 64, 100])
    a0 = mu + r.choice([0.5, 1, 1.5, 2]) * sd / math.sqrt(n0) * r.choice([1, -1])
    v_ = SS.norm.cdf(a0, mu, sd / math.sqrt(n0))
    return Q(f"$X_1, \\ldots, X_{{{n0}}}$ are iid with mean ${mu}$ and SD ${sd}$. Use the CLT to estimate $P(\\bar X < {fmt(a0, 5)})$, to 3 s.f.", fmt(v_), num(v_, tol=0.003), fmt(v_), [f"$\\bar X \\approx N\\left({mu}, \\dfrac{{{sd}^2}}{{{n0}}}\\right)$", f"$z = {fmt((a0 - mu) / (sd / math.sqrt(n0)), 4)}$", f"$\\approx {fmt(v_)}$"], marks=3)


@gen(52, "Moment generating functions")
def g_mgf(r):
    kind = r.choice(["exp", "pois", "bin"])
    if kind == "exp":
        lm = r.randint(1, 5)
        M = lm / (lm - t)
        k0 = r.choice([1, 2])
        v_ = sp.diff(M, t, k0).subs(t, 0)
        return Q(f"$X$ has MGF $M(t) = {L(M)}$. Find $E(X{'^{'+str(k0)+'}' if k0>1 else ''})$.", L(v_), exact_num(v_), C(v_), [f"$E(X^k) = M^{{(k)}}(0)$", f"$= {L(v_)}$"], marks=2)
    if kind == "pois":
        lm = r.randint(1, 6)
        M = sp.exp(lm * (sp.exp(t) - 1))
        v_ = sp.diff(M, t, 2).subs(t, 0)
        return Q(f"$X$ has MGF $M(t) = {L(M)}$. Find $E(X^2)$.", L(v_), exact_num(v_), C(v_), ["Differentiate twice and set $t = 0$.", f"$= {L(v_)}$ (that is $\\lambda + \\lambda^2$)"], marks=3)
    n0, p0 = r.randint(3, 10), r.choice([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 4)])
    M = (1 - p0 + p0 * sp.exp(t)) ** n0
    v_ = sp.diff(M, t).subs(t, 0)
    return Q(f"$X$ has MGF $M(t) = {L(M)}$. Find $E(X)$.", L(v_), exact_num(v_), C(v_), ["$M'(0)$", f"$= {L(v_)}$"], marks=2)


@gen(52, "Chebyshev's inequality")
def g_chebyshev(r):
    k0 = r.choice([2, 3, 4, 5, 1.5])
    v_ = 1 / k0 ** 2
    return Q(f"Chebyshev's inequality gives an upper bound for $P(|X - \\mu| \\ge {fmt(k0)}\\sigma)$. Find it.", fmt(v_, 4), num(v_), fmt(v_, 4), ["$P(|X - \\mu| \\ge k\\sigma) \\le \\dfrac{1}{k^2}$", f"$= {fmt(v_, 4)}$"], marks=1)


@gen(52, "Sums of independent normals")
def g_sum_normals(r):
    m1, s1, m2, s2 = r.randint(10, 50), r.randint(2, 8), r.randint(10, 50), r.randint(2, 8)
    a0 = m1 + m2 + r.choice([-1, 1]) * r.randint(1, 10)
    v_ = SS.norm.cdf(a0, m1 + m2, math.sqrt(s1 * s1 + s2 * s2))
    return Q(f"$X \\sim N({m1}, {s1 * s1})$ and $Y \\sim N({m2}, {s2 * s2})$ are independent. Find $P(X + Y < {a0})$ to 4 d.p.", f"{v_:.4f}", num(v_, dpl=4, tol=0.0003 / max(v_, 1e-9)), f"{v_:.4f}", [f"$X + Y \\sim N({m1 + m2}, {s1 * s1 + s2 * s2})$", f"$= {v_:.4f}$"], marks=3)


# ================================================================== 53 Statistical inference
@gen(53, "Confidence intervals")
def g_ci(r):
    xbar, sd, n0 = round(r.uniform(10, 100), 1), r.randint(2, 20), r.choice([16, 25, 36, 50, 64, 100])
    lev = r.choice([0.9, 0.95, 0.99])
    z = SS.norm.ppf(0.5 + lev / 2)
    lo, hi = xbar - z * sd / math.sqrt(n0), xbar + z * sd / math.sqrt(n0)
    return Q(f"A sample of ${n0}$ from $N(\\mu, {sd}^2)$ has mean ${xbar}$. Find a ${int(lev * 100)}\\%$ confidence interval for $\\mu$ (3 s.f.). Type lower, upper.", f"({fmt(lo)}, {fmt(hi)})", tup([num(lo, tol=0.002), num(hi, tol=0.002)]), f"{fmt(lo)}, {fmt(hi)}",
             [f"$z = {z:.3f}$", f"$\\bar x \\pm z\\dfrac{{\\sigma}}{{\\sqrt n}} = {xbar} \\pm {fmt(z * sd / math.sqrt(n0), 4)}$", f"$({fmt(lo)}, {fmt(hi)})$"], marks=3)


@gen(53, "t-intervals")
def g_t_interval(r):
    n0 = r.choice([6, 8, 10, 12, 15, 20])
    xbar, s0 = round(r.uniform(5, 50), 2), round(r.uniform(1, 8), 2)
    tt = SS.t.ppf(0.975, n0 - 1)
    half = tt * s0 / math.sqrt(n0)
    return Q(f"A sample of ${n0}$ has $\\bar x = {xbar}$ and $s = {s0}$. Find the half-width of the $95\\%$ $t$-interval for $\\mu$ (3 s.f.).", fmt(half), num(half, tol=0.002), fmt(half), [f"$t_{{{n0 - 1}}}(0.975) = {tt:.3f}$", f"$t\\dfrac{{s}}{{\\sqrt n}} = {fmt(half)}$"], marks=3)


@gen(53, "Maximum likelihood estimates")
def g_mle_simple(r):
    kind = r.choice(["pois", "exp", "bern", "norm"])
    data = [r.randint(0, 6) for _ in range(r.randint(5, 8))] if kind == "pois" else [round(r.uniform(0.2, 5), 1) for _ in range(r.randint(4, 7))] if kind in ("exp", "norm") else [r.randint(0, 1) for _ in range(r.randint(6, 12))]
    mean = sum(data) / len(data)
    v_ = 1 / mean if kind == "exp" else mean
    lab = {"pois": "Poisson rate $\\lambda$", "exp": "exponential rate $\\lambda$", "bern": "Bernoulli parameter $p$", "norm": "normal mean $\\mu$"}[kind]
    return Q(f"Find the maximum likelihood estimate of the {lab} from the data {', '.join(map(str, data))}. (3 s.f.)", fmt(v_), num(v_), fmt(v_),
             ["Write the log-likelihood, differentiate and set to zero.", f"$\\hat{{}} = {'1/\\bar x' if kind == 'exp' else '\\bar x'} = {fmt(v_)}$"], marks=3)


@gen(53, "Sample size")
def g_sample_size(r):
    sd, E0 = r.randint(2, 20), r.choice([0.5, 1, 2, 0.25])
    lev = r.choice([0.95, 0.99, 0.9])
    z = SS.norm.ppf(0.5 + lev / 2)
    nn_ = math.ceil((z * sd / E0) ** 2)
    return Q(f"How large a sample is needed so that a ${int(lev * 100)}\\%$ confidence interval for $\\mu$ has half-width at most ${E0}$, when $\\sigma = {sd}$?", str(nn_), num(nn_), str(nn_), [f"$z\\dfrac{{\\sigma}}{{\\sqrt n}} \\le {E0}$", f"$n \\ge \\left(\\dfrac{{{z:.3f}\\times{sd}}}{{{E0}}}\\right)^2 = {(z * sd / E0) ** 2:.2f}$", f"$n = {nn_}$"], marks=3)


@gen(53, "Chi-squared goodness of fit")
def g_chisq(r):
    k0 = r.choice([4, 5, 6])
    N = k0 * r.randint(10, 30)
    obs = [N // k0 + r.randint(-8, 8) for _ in range(k0 - 1)]
    obs.append(N - sum(obs))
    if obs[-1] <= 0:
        return None
    E = N / k0
    X2 = sum((o - E) ** 2 / E for o in obs)
    return Q(f"A die-like experiment with ${k0}$ equally likely outcomes gives observed counts {', '.join(map(str, obs))}. Find the $\\chi^2$ test statistic (3 s.f.).", fmt(X2), num(X2), fmt(X2), [f"Expected count ${fmt(E, 4)}$ each", "$\\chi^2 = \\sum\\dfrac{(O - E)^2}{E}$", f"$= {fmt(X2)}$"], marks=3)


@gen(53, "Bias and mean squared error")
def g_mse(r):
    bias, var = r.choice([0, 0.5, 1, -2, 0.2]), r.choice([1, 2, 4, 0.5, 3])
    v_ = var + bias ** 2
    return Q(f"An estimator has bias ${bias}$ and variance ${var}$. Find its mean squared error.", fmt(v_, 4), num(v_), fmt(v_, 4), ["MSE $=$ Var $+$ bias$^2$", f"$= {fmt(v_, 4)}$"], marks=1)


# ================================================================== 54 Fourier series and PDEs
@gen(54, "Fourier coefficients")
def g_fourier(r):
    kind = r.choice(["x", "sq", "abs", "x2"])
    N = r.randint(1, 5)
    if kind == "x":
        v_, lab, f = 2 * (-1) ** (N + 1) / sp.Integer(N), f"b_{{{N}}}", "x"
    elif kind == "sq":
        v_, lab, f = (4 / (sp.pi * N) if N % 2 else sp.Integer(0)), f"b_{{{N}}}", "\\operatorname{sgn}(x)"
    elif kind == "abs":
        v_, lab, f = (-4 / (sp.pi * N ** 2) if N % 2 else sp.Integer(0)), f"a_{{{N}}}", "|x|"
    else:
        v_, lab, f = 4 * (-1) ** N / sp.Integer(N * N), f"a_{{{N}}}", "x^2"
    return Q(f"For $f(x) = {f}$ on $(-\\pi, \\pi)$ extended $2\\pi$-periodically, find the Fourier coefficient ${lab}$.", L(v_), exact_num(v_), C(v_),
             [f"${'b_n = \\frac1\\pi\\int_{-\\pi}^{\\pi} f\\sin nx\\,dx' if lab[0] == 'b' else 'a_n = \\frac1\\pi\\int_{-\\pi}^{\\pi} f\\cos nx\\,dx'}$", f"$= {L(v_)}$"], marks=3)


@gen(54, "Parseval and series sums")
def g_parseval(r):
    kind = r.choice(["z2", "z4", "alt"])
    v_ = {"z2": sp.pi ** 2 / 6, "z4": sp.pi ** 4 / 90, "alt": sp.pi ** 2 / 12}[kind]
    s0 = {"z2": "\\sum_{n=1}^\\infty \\frac{1}{n^2}", "z4": "\\sum_{n=1}^\\infty \\frac{1}{n^4}", "alt": "\\sum_{n=1}^\\infty \\frac{(-1)^{n+1}}{n^2}"}[kind]
    return Q(f"Use Fourier series to find the exact value of $\\displaystyle{s0}$.", L(v_), exact_num(v_), C(v_), [{"z2": "Parseval with $f(x) = x$", "z4": "Parseval with $f(x) = x^2$", "alt": "Fourier series of $x^2$ at $x = 0$"}[kind], f"$= {L(v_)}$"], marks=4)


@gen(54, "Heat equation")
def g_heat(r):
    Ln, kk, N = r.choice([1, 2, sp.pi]), r.choice([1, 2, sp.Rational(1, 2)]), r.randint(1, 4)
    lamN = kk * (N * sp.pi / Ln) ** 2
    return Q(f"For $u_t = {"" if kk==1 else L(kk)}u_{{xx}}$ on $0 < x < {L(Ln)}$ with $u = 0$ at both ends, the mode $\\sin\\dfrac{{{N}\\pi x}}{{{L(Ln)}}}$ decays like $e^{{-\\lambda t}}$. Find $\\lambda$.", L(lamN), exact_num(lamN), C(lamN),
             ["Separate variables: $T' = -k(n\\pi/L)^2 T$", f"$\\lambda = {L(lamN)}$"], marks=3)


@gen(54, "Wave equation")
def g_wave(r):
    c_, x0, t0 = r.randint(1, 4), r.choice([0, 1, 2]), r.choice([0.5, 1, 2])
    f = r.choice([sp.exp(-x ** 2), sp.sin(x), 1 / (1 + x ** 2)])
    v_ = (f.subs(x, x0 + c_ * t0) + f.subs(x, x0 - c_ * t0)) / 2
    return Q(f"Use d'Alembert's formula for $u_{{tt}} = {"" if c_==1 else c_ * c_}u_{{xx}}$ with $u(x, 0) = {L(f)}$ and $u_t(x, 0) = 0$ to find $u({x0}, {t0})$ (4 s.f.).", fmt(float(v_), 4), num(float(v_)), fmt(float(v_), 4),
             [f"$u = \\tfrac12[f(x + {c_}t) + f(x - {c_}t)]$", f"$= {fmt(float(v_), 4)}$"], marks=3)


@gen(54, "Even and odd functions")
def g_even_odd(r):
    S = [("x^3", "only sine terms", "odd"), ("x^2", "only cosine terms (and a constant)", "even"), ("|x|", "only cosine terms (and a constant)", "even"), ("x\\cos x", "only sine terms", "odd"), ("e^x", "both sine and cosine terms", "neither")]
    f, ans, why = r.choice(S)
    it = mcq(f"The Fourier series of $f(x) = {f}$ on $(-\\pi, \\pi)$ contains:", ans.capitalize(), [a0.capitalize() for a0 in ["only sine terms", "only cosine terms (and a constant)", "both sine and cosine terms", "no terms"] if a0 != ans], f"$f$ is {why}.", r)
    it["kind"] = "mcq"
    return it


# ================================================================== 55 Numerical analysis
@gen(55, "Bisection")
def g_bisection_steps(r):
    a0, b0, tol = 0, r.choice([1, 2, 4]), r.choice([0.01, 0.001, 1e-4, 1e-5])
    N = math.ceil(math.log2((b0 - a0) / tol))
    return Q(f"How many bisection steps guarantee an interval of width at most ${tol}$ starting from $[{a0}, {b0}]$?", str(N), num(N), str(N), ["Width after $n$ steps: $(b - a)/2^n$", f"$2^n \\ge {fmt((b0 - a0) / tol, 6)}$, $n = {N}$"], marks=2)


@gen(55, "Lagrange interpolation")
def g_interp(r):
    xs = sorted(r.sample(range(-2, 5), 3))
    ys = [r.randint(-6, 8) for _ in xs]
    Pp = sp.interpolate(list(zip(xs, ys)), x)
    xq = r.choice([v0 for v0 in range(-2, 6) if v0 not in xs])
    v_ = Pp.subs(x, xq)
    return Q(f"Find the value at $x = {xq}$ of the quadratic interpolating " + ", ".join(f"$({a0}, {b0})$" for a0, b0 in zip(xs, ys)) + ".", L(v_), exact_num(v_), C(v_), [f"$p(x) = {L(sp.expand(Pp))}$", f"$p({xq}) = {L(v_)}$"], marks=3)


@gen(55, "Runge-Kutta")
def g_rk2(r):
    f = r.choice([x + y, y, x * y, y - x ** 2])
    h0, Y0 = r.choice([0.1, 0.2]), r.randint(1, 2)
    k1 = float(f.subs({x: 0, y: Y0}))
    k2 = float(f.subs({x: h0, y: Y0 + h0 * k1}))
    y1 = Y0 + h0 / 2 * (k1 + k2)
    return Q(f"Use one step of Heun's method (RK2) with $h = {h0}$ on $y' = {L(f)}$, $y(0) = {Y0}$. Give $y_1$ to 5 d.p.", f"{y1:.5f}", num(y1, dpl=5), f"{y1:.5f}", [f"$k_1 = {k1:.5f}$", f"$k_2 = f(h, y_0 + hk_1) = {k2:.5f}$", f"$y_1 = y_0 + \\tfrac h2(k_1 + k_2) = {y1:.5f}$"], marks=3)


@gen(55, "Jacobi iteration")
def g_jacobi(r):
    a_, b_ = r.randint(4, 8), r.randint(4, 8)
    c_, d_ = r.randint(-2, 2), r.randint(-2, 2)
    e_, f_ = r.randint(-10, 10), r.randint(-10, 10)
    x1, y1 = sp.Rational(e_, a_), sp.Rational(f_, b_)
    return Q(f"One Jacobi iteration from $(0, 0)$ for ${a_}x {sgn(c_)}y = {e_}$, ${d_}x + {b_}y = {f_}$. Find $(x_1, y_1)$.".replace("+ 1y", "+ y").replace("- 1y", "- y"), f"({L(x1)}, {L(y1)})", tup([exact_num(x1), exact_num(y1)]), f"({C(x1)}, {C(y1)})",
             ["Solve each equation for its diagonal unknown using the old values.", f"$({L(x1)}, {L(y1)})$"], marks=2)


@gen(55, "Order of convergence and error")
def g_error_order(r):
    kind = r.choice(["trap", "simp", "euler"])
    fac = r.choice([2, 3, 4, 10])
    v_ = {"trap": fac ** 2, "simp": fac ** 4, "euler": fac}[kind]
    name = {"trap": "the composite trapezium rule (error $O(h^2)$)", "simp": "composite Simpson's rule (error $O(h^4)$)", "euler": "Euler's method (global error $O(h)$)"}[kind]
    return Q(f"For {name}, by what factor does the error shrink when $h$ is divided by ${fac}$?", str(v_), num(v_), str(v_), [f"Error $\\propto h^p$, so the factor is ${fac}^p = {v_}$"], marks=1)
