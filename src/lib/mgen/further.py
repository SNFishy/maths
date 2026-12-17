"""Further Maths (OCR H245) generators: chapters 28-36."""
import math
import sympy as sp
from .core import *

I = sp.I


def zt(zv):
    """LaTeX for a complex number a + bi."""
    zv = sp.nsimplify(sp.expand(zv))
    return sp.latex(zv).replace("i", "i")


def zc(zv):
    return C(sp.expand(zv))


# ================================================================== 28 Complex numbers
@gen(28, "Arithmetic with complex numbers")
def g_cx_arith(r):
    z1 = r.randint(-6, 6) + r.randint(-6, 6) * I
    z2 = r.randint(-6, 6) + nz(r, -6, 6) * I
    op = r.choice(["*", "/", "+", "conj"])
    if op == "*":
        res, q = sp.expand(z1 * z2), f"({zt(z1)})({zt(z2)})"
    elif op == "/":
        res, q = sp.expand(sp.radsimp(z1 / z2)), f"\\dfrac{{{zt(z1)}}}{{{zt(z2)}}}"
    elif op == "+":
        res, q = sp.expand(2 * z1 - z2), f"2({zt(z1)}) - ({zt(z2)})"
    else:
        res, q = sp.expand(z1 * sp.conjugate(z2)), f"({zt(z1)})\\overline{{({zt(z2)})}}"
    return Q(f"Write ${q}$ in the form $a + bi$.", zt(res), cplx(res), zc(res),
             [{"*": "Expand and use $i^2 = -1$.", "/": "Multiply top and bottom by the conjugate of the denominator.", "+": "Collect real and imaginary parts.", "conj": "Conjugate: change the sign of the imaginary part, then expand."}[op], f"$= {zt(res)}$"], marks=2)


@gen(28, "Modulus and argument")
def g_cx_modarg(r):
    a_, b_ = nz(r, -8, 8), nz(r, -8, 8)
    mod = sp.sqrt(a_ * a_ + b_ * b_)
    arg = math.atan2(b_, a_)
    return Q(f"Find the modulus and argument of $z = {zt(a_ + b_ * I)}$. Give the argument in radians in $(-\\pi, \\pi]$ to 3 s.f. (Type modulus, argument.)", f"|z| = {L(mod)},\\ \\arg z = {fmt(arg)}",
             tup([exact_num(mod), num(arg, tol=0.002)]), f"{C(mod)}, {fmt(arg)}", [f"$|z| = \\sqrt{{{a_}^2 + {b_}^2}} = {L(mod)}$", "Draw it on an Argand diagram to get the quadrant right.", f"$\\arg z = {fmt(arg)}$"], marks=3)


@gen(28, "Roots of quadratics with complex roots")
def g_cx_quad(r):
    p_, q2 = r.randint(-5, 5), r.randint(1, 6)
    roots = [p_ + q2 * I, p_ - q2 * I]
    f = sp.expand((x - roots[0]) * (x - roots[1]))
    return Q(f"Solve ${L(f)} = 0$.", f"x = {zt(roots[0])}, {zt(roots[1])}", cset(roots), f"{zc(roots[0])}, {zc(roots[1])}",
             [f"Discriminant ${sp.Poly(f).all_coeffs()[1] ** 2 - 4 * sp.Poly(f).all_coeffs()[2]} < 0$", f"$x = {p_} \\pm {q2}i$"], marks=2)


@gen(28, "Square roots of a complex number")
def g_cx_sqrt(r):
    a_, b_ = nz(r, -5, 5), nz(r, -5, 5)
    w_ = a_ + b_ * I
    z2 = sp.expand(w_ ** 2)
    return Q(f"Find the square roots of ${zt(z2)}$.", f"\\pm({zt(w_)})", cset([w_, -w_]), f"{zc(w_)}, {zc(-w_)}",
             [f"$(a + bi)^2 = {zt(z2)}$: $a^2 - b^2 = {sp.re(z2)}$ and $2ab = {sp.im(z2)}$", f"$a = {a_}$, $b = {b_}$ (or both negated)"], marks=4)


@gen(28, "Roots of unity and de Moivre")
def g_demoivre(r):
    rr = r.choice([1, 2, sp.sqrt(2), 3])
    th0 = r.choice([sp.pi / 6, sp.pi / 4, sp.pi / 3, sp.pi / 2, 2 * sp.pi / 3])
    N = r.randint(2, 6)
    zv = sp.expand(sp.nsimplify(rr ** N * (sp.cos(N * th0) + I * sp.sin(N * th0))))
    return Q(f"Use de Moivre's theorem to write $\\left[{L(rr)}\\left(\\cos{L(th0)} + i\\sin{L(th0)}\\right)\\right]^{{{N}}}$ in the form $a + bi$.", zt(zv), cplx(zv), zc(zv),
             [f"$= {L(rr ** N)}\\left(\\cos{L(N * th0)} + i\\sin{L(N * th0)}\\right)$", f"$= {zt(zv)}$"], marks=3)


@gen(28, "Loci on an Argand diagram")
def g_cx_locus(r):
    a_, b_, rad = r.randint(-5, 5), r.randint(-5, 5), r.randint(1, 6)
    F = (x - a_) ** 2 + (y - b_) ** 2 - rad ** 2
    return Q(f"Find the Cartesian equation of the locus $|z {'-' if a_ >= 0 else '+'} {abs(a_)} {'-' if b_ >= 0 else '+'} {abs(b_)}i| = {rad}$, with $z = x + iy$.", f"(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad * rad}", eqn(F),
             f"(x - ({a_}))^2 + (y - ({b_}))^2 = {rad * rad}", [f"A circle centre $({a_}, {b_})$, radius ${rad}$", f"$(x {sgn(-a_)})^2 + (y {sgn(-b_)})^2 = {rad * rad}$"], marks=2)


# ================================================================== 29 Matrices
def _m(r, n_=2, lo=-5, hi=5):
    return sp.Matrix(n_, n_, lambda i, j: r.randint(lo, hi))


@gen(29, "Matrix multiplication")
def g_mat_mul(r):
    A, B = _m(r), _m(r)
    P = A * B
    return Q(f"Find $\\mathbf{{AB}}$ where $\\mathbf{{A}} = {L(A)}$ and $\\mathbf{{B}} = {L(B)}$. (Type rows like 1 2; 3 4.)", L(P), mat(P), matC(P), ["Row of $\\mathbf A$ times column of $\\mathbf B$.", f"$= {L(P)}$"], marks=2)


@gen(29, "Determinants")
def g_det(r):
    n_ = r.choice([2, 3])
    A = _m(r, n_, -4, 4)
    d = A.det()
    return Q(f"Find the determinant of ${L(A)}$.", str(d), num(d), str(d), ["Expand along the first row." if n_ == 3 else "$ad - bc$", f"$= {d}$"], marks=2 if n_ == 2 else 3)


@gen(29, "Inverse matrices")
def g_inverse(r):
    A = _m(r)
    if A.det() == 0:
        return None
    Ai = A.inv()
    return Q(f"Find the inverse of ${L(A)}$. (Type rows like 1 2; 3 4; fractions are fine.)", L(Ai), mat(Ai), matC(Ai), [f"$\\det = {A.det()}$", "Swap the leading diagonal, negate the other, divide by the determinant.", f"$= {L(Ai)}$"], marks=3)


@gen(29, "Singular matrices")
def g_singular_k(r):
    a_, b_, c_ = nz(r, -6, 6), nz(r, -6, 6), nz(r, -6, 6)
    k0 = sp.Rational(b_ * c_, a_)
    kk = sp.Symbol("k")
    return Q(f"Find $k$ such that $\\begin{{pmatrix}} {a_} & {b_} \\\\ {c_} & k \\end{{pmatrix}}$ is singular.", L(k0), exact_num(k0), C(k0), [f"$\\det = {a_}k - ({b_})({c_}) = 0$", f"$k = {L(k0)}$"], marks=2)


@gen(29, "Transformations")
def g_transform(r):
    kind = r.choice(["rot", "ref", "enl"])
    if kind == "rot":
        ang = r.choice([90, 180, 270, 60, 30, 45])
        M = sp.Matrix([[sp.cos(sp.pi * ang / 180), -sp.sin(sp.pi * ang / 180)], [sp.sin(sp.pi * ang / 180), sp.cos(sp.pi * ang / 180)]])
        desc = f"a rotation of ${ang}°$ anticlockwise about the origin"
    elif kind == "ref":
        line, M = r.choice([("y = x", sp.Matrix([[0, 1], [1, 0]])), ("y = -x", sp.Matrix([[0, -1], [-1, 0]])), ("the x-axis", sp.Matrix([[1, 0], [0, -1]])), ("the y-axis", sp.Matrix([[-1, 0], [0, 1]]))])
        desc = f"a reflection in {line}"
    else:
        kk = r.choice([2, 3, -2, sp.Rational(1, 2)])
        M = sp.Matrix([[kk, 0], [0, kk]])
        desc = f"an enlargement, scale factor ${L(kk)}$, centre the origin"
    return Q(f"Write down the matrix for {desc}.", L(M), mat(M), matC(M), ["Find the images of $(1, 0)$ and $(0, 1)$; they are the columns.", f"$= {L(M)}$"], marks=2)


@gen(29, "Solving 3×3 systems")
def g_mat_solve(r):
    A = _m(r, 3, -3, 3)
    if A.det() == 0:
        return None
    sol = sp.Matrix([r.randint(-4, 4) for _ in range(3)])
    bv = A * sol
    eqs = [f"{L(sum(A[i, j] * v0 for j, v0 in enumerate((x, y, z))))} = {bv[i]}" for i in range(3)]
    return Q(f"Solve $\\;{eqs[0]},\\ {eqs[1]},\\ {eqs[2]}$. Give $(x, y, z)$.", f"({sol[0]}, {sol[1]}, {sol[2]})", tup(list(sol)), f"({sol[0]}, {sol[1]}, {sol[2]})",
             [f"Write as $\\mathbf{{A}}\\mathbf{{x}} = \\mathbf{{b}}$ with $\\det\\mathbf{{A}} = {A.det()} \\ne 0$", "$\\mathbf{x} = \\mathbf{A}^{-1}\\mathbf{b}$", f"$({sol[0]}, {sol[1]}, {sol[2]})$"], marks=4)


# ================================================================== 30 Induction and roots of polynomials
@gen(30, "Sums of standard series")
def g_std_sums(r):
    N = r.randint(5, 40)
    kind = r.choice(["r", "r2", "r3", "mix"])
    if kind == "r":
        v_, e = N * (N + 1) // 2, "r"
    elif kind == "r2":
        v_, e = N * (N + 1) * (2 * N + 1) // 6, "r^2"
    elif kind == "r3":
        v_, e = (N * (N + 1) // 2) ** 2, "r^3"
    else:
        a_, b_ = r.randint(1, 4), r.randint(-5, 5)
        v_ = a_ * N * (N + 1) * (2 * N + 1) // 6 + b_ * N * (N + 1) // 2
        e = f"{a_}r^2 {sgn(b_)}r"
    return Q(f"Evaluate $\\displaystyle\\sum_{{r=1}}^{{{N}}} {e}$.", str(v_), num(v_), str(v_), ["Use $\\sum r = \\tfrac12 n(n+1)$, $\\sum r^2 = \\tfrac16 n(n+1)(2n+1)$, $\\sum r^3 = \\tfrac14 n^2(n+1)^2$.", f"$= {v_}$"], marks=2)


@gen(30, "Method of differences")
def g_differences(r):
    N = r.randint(5, 50)
    v_ = sp.Rational(N, N + 1)
    return Q(f"Use the method of differences, with $\\dfrac{{1}}{{r(r+1)}} = \\dfrac{{1}}{{r}} - \\dfrac{{1}}{{r+1}}$, to find $\\displaystyle\\sum_{{r=1}}^{{{N}}} \\dfrac{{1}}{{r(r+1)}}$.", L(v_), exact_num(v_), C(v_),
             ["Terms cancel in pairs (telescoping).", f"$= 1 - \\dfrac{{1}}{{{N + 1}}} = {L(v_)}$"], marks=3)


@gen(30, "Sums and products of roots")
def g_roots_sym(r):
    co = [r.choice([1, 2]), r.randint(-6, 6), r.randint(-6, 6), r.randint(-6, 6)]
    a_, b_, c_, d_ = co
    kind = r.choice(["sum", "pairs", "prod", "sumsq"])
    s1, s2, s3 = sp.Rational(-b_, a_), sp.Rational(c_, a_), sp.Rational(-d_, a_)
    v_ = {"sum": s1, "pairs": s2, "prod": s3, "sumsq": s1 ** 2 - 2 * s2}[kind]
    lab = {"sum": "\\alpha + \\beta + \\gamma", "pairs": "\\alpha\\beta + \\beta\\gamma + \\gamma\\alpha", "prod": "\\alpha\\beta\\gamma", "sumsq": "\\alpha^2 + \\beta^2 + \\gamma^2"}[kind]
    f = sum(co[i] * x ** (3 - i) for i in range(4))
    return Q(f"The roots of ${L(f)} = 0$ are $\\alpha, \\beta, \\gamma$. Find ${lab}$.", L(v_), exact_num(v_), C(v_),
             [f"$\\sum\\alpha = -\\dfrac{{b}}{{a}} = {L(s1)}$, $\\sum\\alpha\\beta = \\dfrac{{c}}{{a}} = {L(s2)}$, $\\alpha\\beta\\gamma = -\\dfrac{{d}}{{a}} = {L(s3)}$",
              *(["$\\sum\\alpha^2 = (\\sum\\alpha)^2 - 2\\sum\\alpha\\beta$"] if kind == "sumsq" else []), f"$= {L(v_)}$"], marks=2 if kind != "sumsq" else 3)


@gen(30, "Transforming equations")
def g_roots_transform(r):
    co = [1, r.randint(-5, 5), r.randint(-5, 5), r.randint(-6, 6)]
    kk = r.choice([2, 3, -1])
    f = sum(co[i] * x ** (3 - i) for i in range(4))
    g_ = sp.expand(f.subs(x, x / kk) * kk ** 3)
    return Q(f"The roots of ${L(f)} = 0$ are $\\alpha, \\beta, \\gamma$. Find a cubic equation with integer coefficients whose roots are ${kk}\\alpha, {kk}\\beta, {kk}\\gamma$.", f"{L(g_)} = 0", eqn(g_), f"{C(g_)} = 0",
             [f"Substitute $x = \\dfrac{{u}}{{{kk}}}$ (then write $x$ for $u$).", f"${L(g_)} = 0$"], marks=3)


@gen(30, "Proof by induction: divisibility")
def g_induction_div(r):
    a_, b_ = r.choice([(5, 1), (7, 1), (3, 1), (11, 1), (6, 1), (9, 1), (4, 1)])
    d_ = a_ - b_
    nn = r.randint(1, 6)
    v_ = (a_ ** nn - b_ ** nn) // d_
    return Q(f"Prove by induction that ${a_}^n - 1$ is divisible by ${d_}$ for all positive integers $n$. As a check, find $({a_}^{{{nn}}} - 1) \\div {d_}$.", str(v_), num(v_), str(v_),
             [f"Base case $n = 1$: ${a_} - 1 = {d_}$, divisible by ${d_}$.", f"Assume ${a_}^k - 1 = {d_}m$. Then ${a_}^{{k+1}} - 1 = {a_}({a_}^k - 1) + {a_ - 1} = {d_}({a_}m + 1)$.",
              "True for $n = 1$ and true for $k$ ⇒ true for $k + 1$, so true for all $n$.", f"Check: ${v_}$"], marks=5, ms=["Base case shown ✓", "Assumption stated for $n = k$ ✓", f"${a_}^{{k+1}} - 1$ written in terms of ${a_}^k - 1$ ✓", f"Shown to be a multiple of ${d_}$ ✓", f"Answer: ${v_}$ ✓"])


# ================================================================== 31 Further vectors
def _v3(r, lo=-5, hi=5):
    return sp.Matrix([r.randint(lo, hi) for _ in range(3)])


def vt(vv):
    return "\\begin{pmatrix}" + " \\\\ ".join(L(e_) for e_ in vv) + "\\end{pmatrix}"


@gen(31, "Scalar product and angles")
def g_angle_vec(r):
    a_, b_ = _v3(r), _v3(r)
    if a_.norm() == 0 or b_.norm() == 0:
        return None
    cs = float(a_.dot(b_) / (a_.norm() * b_.norm()))
    ang = math.degrees(math.acos(max(-1, min(1, cs))))
    return Q(f"Find the angle between ${vt(a_)}$ and ${vt(b_)}$, in degrees to 1 d.p.", f"{ang:.1f}°", num(ang, dpl=1), f"{ang:.1f}",
             [f"$\\mathbf a\\cdot\\mathbf b = {a_.dot(b_)}$", f"$|\\mathbf a| = {L(a_.norm())}$, $|\\mathbf b| = {L(b_.norm())}$", f"$\\cos\\theta = {fmt(cs, 4)}$, $\\theta = {ang:.1f}°$"], marks=3)


@gen(31, "Vector product")
def g_cross(r):
    a_, b_ = _v3(r), _v3(r)
    c_ = a_.cross(b_)
    return Q(f"Find ${vt(a_)} \\times {vt(b_)}$. (Type the three components.)", vt(c_), tup(list(c_)), f"({c_[0]}, {c_[1]}, {c_[2]})", ["Use the determinant with $\\mathbf i, \\mathbf j, \\mathbf k$ in the top row.", f"$= {vt(c_)}$"], marks=2)


@gen(31, "Equation of a plane")
def g_plane(r):
    nv, P0 = _v3(r), _v3(r)
    if nv.norm() == 0:
        return None
    d_ = nv.dot(P0)
    F = nv[0] * x + nv[1] * y + nv[2] * z - d_
    return Q(f"Find the Cartesian equation of the plane through $({P0[0]}, {P0[1]}, {P0[2]})$ with normal ${vt(nv)}$.", f"{L(F + d_)} = {d_}", eqn(F), f"{C(F + d_)} = {d_}",
             [f"$\\mathbf r\\cdot\\mathbf n = \\mathbf a\\cdot\\mathbf n = {d_}$", f"${L(F + d_)} = {d_}$"], marks=2)


@gen(31, "Distance from a point to a plane")
def g_point_plane(r):
    nv, P0 = _v3(r, -4, 4), _v3(r)
    if nv.norm() == 0:
        return None
    d_ = r.randint(-10, 10)
    dist = abs(nv.dot(P0) - d_) / nv.norm()
    return Q(f"Find the distance from $({P0[0]}, {P0[1]}, {P0[2]})$ to the plane ${L(nv[0] * x + nv[1] * y + nv[2] * z)} = {d_}$.", L(sp.radsimp(dist)), exact_num(dist), C(sp.radsimp(dist)),
             [f"$d = \\dfrac{{|ax_0 + by_0 + cz_0 - d|}}{{\\sqrt{{a^2 + b^2 + c^2}}}}$", f"$= \\dfrac{{{abs(nv.dot(P0) - d_)}}}{{{L(nv.norm())}}} = {L(sp.radsimp(dist))}$"], marks=3)


@gen(31, "Intersection of a line and a plane")
def g_line_plane(r):
    nv, A, dv = _v3(r, -3, 3), _v3(r), _v3(r, -3, 3)
    if nv.dot(dv) == 0:
        return None
    lam = r.randint(-3, 3)
    P = A + lam * dv
    d_ = nv.dot(P)
    return Q(f"Find where the line $\\mathbf r = {vt(A)} + \\lambda{vt(dv)}$ meets the plane ${L(nv[0] * x + nv[1] * y + nv[2] * z)} = {d_}$.", f"({P[0]}, {P[1]}, {P[2]})", tup(list(P)), f"({P[0]}, {P[1]}, {P[2]})",
             ["Substitute the line into the plane.", f"$\\lambda = {lam}$", f"$({P[0]}, {P[1]}, {P[2]})$"], marks=3)


# ================================================================== 32 Series and Maclaurin
@gen(32, "Maclaurin series")
def g_maclaurin(r):
    a_ = nz(r, -3, 3)
    f = r.choice([sp.exp(a_ * x), sp.sin(a_ * x), sp.cos(a_ * x), sp.log(1 + a_ * x) if a_ > 0 else sp.log(1 - x), 1 / (1 - a_ * x), sp.exp(x) * sp.sin(x), sp.sqrt(1 + x), sp.atan(x)])
    s_ = sp.series(f, x, 0, 4).removeO()
    return Q(f"Find the Maclaurin series of ${L(f)}$ up to and including the $x^3$ term.", La(s_), expr(s_), C(s_), ["$f(x) = f(0) + f'(0)x + \\dfrac{f''(0)}{2!}x^2 + \\dfrac{f'''(0)}{3!}x^3 + \\cdots$", f"$= {La(s_)}$"], marks=4)


@gen(32, "Limits using series")
def g_series_limit(r):
    a_, b_ = r.randint(1, 4), r.randint(1, 4)
    f = r.choice([(sp.exp(a_ * x) - 1) / sp.sin(b_ * x), (1 - sp.cos(a_ * x)) / x ** 2, (sp.sin(a_ * x) - a_ * x) / x ** 3, sp.log(1 + a_ * x) / (b_ * x)])
    lim = sp.limit(f, x, 0)
    return Q(f"Use Maclaurin series to find $\\displaystyle\\lim_{{x \\to 0}} {L(f)}$.", L(lim), exact_num(lim), C(lim), ["Replace each function by its series and cancel the lowest power of $x$.", f"$= {L(lim)}$"], marks=3)


@gen(32, "Validity of a series")
def g_series_valid(r):
    a_ = r.choice([2, 3, 4, 5, sp.Rational(1, 2)])
    f = r.choice(["ln", "geo"])
    lim = 1 / sp.Rational(a_)
    txt = f"\\ln(1 + {L(a_)}x)" if f == "ln" else f"\\dfrac{{1}}{{1 - {L(a_)}x}}"
    return Q(f"For which values of $x$ is the Maclaurin series of ${txt}$ valid? Type the inequality.", f"{'-' + L(lim) + ' < x \\le ' + L(lim) if f == 'ln' else '|x| < ' + L(lim)}",
             ineq(f"x > -{C(lim)} and x <= {C(lim)}" if f == "ln" else f"x > -{C(lim)} and x < {C(lim)}", [lim, -lim]), f"-{C(lim)} < x {'<=' if f == 'ln' else '<'} {C(lim)}",
             [f"{'$\\ln(1 + u)$ is valid for $-1 < u \\le 1$' if f == 'ln' else 'Geometric series: valid for $|u| < 1$'}", f"with $u = {L(a_)}x$."], marks=2)


# ================================================================== 33 Polar coordinates
@gen(33, "Polar to Cartesian")
def g_polar_point(r):
    rr, th0 = r.randint(1, 8), r.choice([sp.pi / 6, sp.pi / 4, sp.pi / 3, 2 * sp.pi / 3, 3 * sp.pi / 4, 5 * sp.pi / 6, sp.pi])
    P = (sp.nsimplify(rr * sp.cos(th0)), sp.nsimplify(rr * sp.sin(th0)))
    return Q(f"Convert the polar point $\\left({rr}, {L(th0)}\\right)$ to Cartesian coordinates.", f"({L(P[0])}, {L(P[1])})", tup([exact_num(P[0]), exact_num(P[1])]), f"({C(P[0])}, {C(P[1])})",
             ["$x = r\\cos\\theta$, $y = r\\sin\\theta$", f"$({L(P[0])}, {L(P[1])})$"], marks=2)


@gen(33, "Area enclosed by a polar curve")
def g_polar_area(r):
    a_ = r.randint(1, 5)
    kind = r.choice(["circle", "cardioid", "rose", "spiral"])
    if kind == "cardioid":
        rr, lo, hi = a_ * (1 + sp.cos(th)), 0, 2 * sp.pi
    elif kind == "rose":
        kk = r.choice([2, 3])
        rr, lo, hi = a_ * sp.sin(kk * th), 0, sp.pi / kk
    elif kind == "spiral":
        rr, lo, hi = a_ * th, 0, sp.pi
    else:
        rr, lo, hi = 2 * a_ * sp.cos(th), -sp.pi / 2, sp.pi / 2
    A = sp.simplify(sp.integrate(rr ** 2 / 2, (th, lo, hi)))
    return Q(f"Find the area enclosed by the curve $r = {L(rr)}$ for ${L(lo)} \\le \\theta \\le {L(hi)}$.", L(A), exact_num(A), C(A), ["$A = \\tfrac12\\displaystyle\\int r^2\\,d\\theta$", f"$= {L(A)}$"], marks=4)


@gen(33, "Polar equations of lines and circles")
def g_polar_cart_eq(r):
    a_ = r.randint(1, 6)
    kind = r.choice(["circle", "line"])
    if kind == "circle":
        F = x ** 2 + y ** 2 - 2 * a_ * x
        return Q(f"Find the Cartesian equation of $r = {2 * a_}\\cos\\theta$.", L(F) + " = 0", eqn(F), C(F) + " = 0", ["Multiply by $r$: $r^2 = " + str(2 * a_) + "r\\cos\\theta$", f"${L(F + 2 * a_ * x)} = {2 * a_}x$"], marks=2)
    F = y - a_
    return Q(f"Find the Cartesian equation of $r\\sin\\theta = {a_}$.", f"y = {a_}", eqn(F), f"y = {a_}", ["$y = r\\sin\\theta$", f"$y = {a_}$"], marks=1)


# ================================================================== 34 Hyperbolic functions
@gen(34, "Evaluating hyperbolic functions")
def g_hyp_eval(r):
    a_ = r.choice([sp.log(2), sp.log(3), sp.log(5), sp.log(sp.Rational(3, 2))])
    fn = r.choice([sp.sinh, sp.cosh, sp.tanh])
    v_ = sp.nsimplify(sp.simplify(fn(a_).rewrite(sp.exp)))
    return Q(f"Find the exact value of $\\{fn.__name__}({L(a_)})$.", L(v_), exact_num(v_), C(v_), [{"sinh": "$\\sinh x = \\tfrac12(e^x - e^{-x})$", "cosh": "$\\cosh x = \\tfrac12(e^x + e^{-x})$", "tanh": "$\\tanh x = \\dfrac{e^{2x} - 1}{e^{2x} + 1}$"}[fn.__name__], f"$= {L(v_)}$"], marks=2)


@gen(34, "Inverse hyperbolic functions")
def g_hyp_inv(r):
    v0 = r.choice([2, 3, 4, sp.Rational(5, 3), sp.Rational(5, 4)])
    fn = r.choice(["arsinh", "arcosh"])
    val = sp.log(v0 + sp.sqrt(v0 ** 2 + 1)) if fn == "arsinh" else sp.log(v0 + sp.sqrt(v0 ** 2 - 1))
    return Q(f"Find $\\operatorname{{{fn}}}\\,{L(v0)}$ in logarithmic form.", L(val), exact_num(val), C(val),
             [f"$\\operatorname{{{fn}}}\\,x = \\ln\\left(x + \\sqrt{{x^2 {'+' if fn == 'arsinh' else '-'} 1}}\\right)$", f"$= {L(val)}$"], marks=2)


@gen(34, "Hyperbolic equations")
def g_hyp_eq(r):
    kk = r.choice([sp.Rational(5, 4), sp.Rational(5, 3), sp.Rational(13, 12), sp.Rational(17, 8), 2, 3])
    sols = [sp.log(kk + sp.sqrt(kk ** 2 - 1)), -sp.log(kk + sp.sqrt(kk ** 2 - 1))]
    return Q(f"Solve $\\cosh x = {L(kk)}$, giving exact answers.", ", ".join(L(sp.simplify(s0)) for s0 in sols), sset([exact_num(s0) for s0 in sols]), ", ".join(C(s0) for s0 in sols),
             ["$x = \\pm\\operatorname{arcosh}$ of the value", f"$x = \\pm\\ln\\left({L(kk)} + \\sqrt{{{L(kk ** 2 - 1)}}}\\right)$"], marks=3)


@gen(34, "Calculus with hyperbolic functions")
def g_hyp_calc(r):
    a_ = r.randint(1, 4)
    f = r.choice([sp.sinh(a_ * x), sp.cosh(a_ * x), sp.tanh(a_ * x), x * sp.cosh(x)])
    kind = r.choice(["d", "i"]) if f != x * sp.cosh(x) else "d"
    if kind == "d":
        d = sp.diff(f, x)
        return Q(f"Differentiate ${L(f)}$.", L(d), expr(d), C(d), [f"$= {L(d)}$"], marks=1)
    F = sp.integrate(f, x)
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c", [f"$= {L(F)} + c$"], marks=2)


# ================================================================== 35 Further calculus
@gen(35, "Volumes of revolution")
def g_volume(r):
    f = r.choice([x ** 2, sp.sqrt(x), x + 1, x ** 3, sp.exp(x), 2 * x - x ** 2])
    a0, b0 = 0, r.choice([1, 2])
    V = sp.simplify(sp.pi * sp.integrate(f ** 2, (x, a0, b0)))
    return Q(f"The region under $y = {L(f)}$ from $x = {a0}$ to $x = {b0}$ is rotated through $2\\pi$ about the $x$-axis. Find the exact volume.", L(V), exact_num(V), C(V),
             ["$V = \\pi\\displaystyle\\int y^2\\,dx$", f"$= \\pi\\displaystyle\\int_{{{a0}}}^{{{b0}}} {L(sp.expand(f ** 2))}\\,dx = {L(V)}$"], marks=4)


@gen(35, "Improper integrals")
def g_improper(r):
    a_ = r.randint(1, 4)
    f = r.choice([sp.exp(-a_ * x), 1 / x ** 2, 1 / (x + a_) ** 2, x * sp.exp(-x), 1 / sp.sqrt(x)])
    lo, hi = (1, sp.oo) if f == 1 / x ** 2 else (0, 1) if f == 1 / sp.sqrt(x) else (0, sp.oo)
    V = sp.integrate(f, (x, lo, hi))
    return Q(f"Evaluate $\\displaystyle\\int_{{{L(lo)}}}^{{{L(hi)}}} {L(f)}\\,dx$.", L(V), exact_num(V), C(V), ["Replace the problem limit by $t$ and let $t$ tend to it.", f"$= {L(V)}$"], marks=3)


@gen(35, "Mean value of a function")
def g_mean_value(r):
    f = r.choice([x ** 2, sp.sin(x), x ** 3 + 1, sp.exp(x), 1 / x])
    a0, b0 = (1, 2) if f == 1 / x else (0, r.choice([1, 2, 3])) if f != sp.sin(x) else (0, sp.pi)
    V = sp.simplify(sp.integrate(f, (x, a0, b0)) / (b0 - a0))
    return Q(f"Find the mean value of ${L(f)}$ over $[{L(a0)}, {L(b0)}]$.", L(V), exact_num(V), C(V), ["Mean value $= \\dfrac{1}{b - a}\\displaystyle\\int_a^b f(x)\\,dx$", f"$= {L(V)}$"], marks=3)


@gen(35, "Integrals giving inverse trig functions")
def g_inv_trig_int(r):
    a_ = r.randint(1, 5)
    kind = r.choice(["tan", "sin"])
    if kind == "tan":
        f, F = 1 / (a_ ** 2 + x ** 2), sp.atan(x / a_) / a_
    else:
        f, F = 1 / sp.sqrt(a_ ** 2 - x ** 2), sp.asin(x / a_)
    return Q(f"Find $\\displaystyle\\int {L(f)}\\,dx$.", L(F) + " + c", expr(F, c_=True), C(F) + " + c", ["Standard integral (formula book).", f"$= {L(F)} + c$"], marks=2)


# ================================================================== 36 Differential equations
@gen(36, "Integrating factor")
def g_int_factor(r):
    p_, q2, Y0 = r.randint(1, 4), r.randint(1, 6), r.randint(0, 5)
    yy = sp.Function("y")
    sol = sp.dsolve(sp.Eq(yy(x).diff(x) + p_ * yy(x), q2), yy(x), ics={yy(0): Y0}).rhs
    return Q(f"Solve $\\dfrac{{dy}}{{dx}} + {L(p_ * y)} = {q2}$ with $y = {Y0}$ when $x = 0$.", f"y = {L(sol)}", expr(sol), C(sol),
             [f"Integrating factor $e^{{{p_}x}}$", f"$\\dfrac{{d}}{{dx}}(ye^{{{p_}x}}) = {q2}e^{{{p_}x}}$", f"$y = {L(sol)}$"], marks=5)


@gen(36, "Second-order homogeneous equations")
def g_second_order(r):
    kind = r.choice(["real", "repeated", "complex"])
    if kind == "real":
        m1, m2 = r.sample(range(-4, 5), 2)
        b_, c_ = -(m1 + m2), m1 * m2
        gs = f"y = Ae^{{{m1}x}} + Be^{{{m2}x}}"
    elif kind == "repeated":
        m1 = nz(r, -4, 4)
        b_, c_ = -2 * m1, m1 * m1
        gs = f"y = (A + Bx)e^{{{m1}x}}"
    else:
        p_, q2 = r.randint(-3, 3), r.randint(1, 4)
        b_, c_ = -2 * p_, p_ * p_ + q2 * q2
        gs = f"y = e^{{{p_}x}}(A\\cos {q2}x + B\\sin {q2}x)"
    A_, B_ = r.randint(-3, 3), r.randint(-3, 3)
    yy = sp.Function("y")
    sol = sp.dsolve(sp.Eq(yy(x).diff(x, 2) + b_ * yy(x).diff(x) + c_ * yy(x), 0), yy(x), ics={yy(0): A_, yy(x).diff(x).subs(x, 0): B_}).rhs
    return Q(f"Solve $\\dfrac{{d^2y}}{{dx^2}} {sgn(b_) if b_ else ''}\\dfrac{{dy}}{{dx}} {sgn(c_)}y = 0$ given $y(0) = {A_}$ and $y'(0) = {B_}$.".replace(" + 1\\dfrac", " + \\dfrac").replace(" - 1\\dfrac", " - \\dfrac"),
             f"y = {L(sol)}", expr(sol), C(sol), [f"Auxiliary equation $m^2 {sgn(b_)}m {sgn(c_)} = 0$", f"General solution ${gs}$", f"Use the initial conditions: $y = {L(sol)}$"], marks=6)


@gen(36, "Simple harmonic motion")
def g_shm(r):
    w0, A_ = r.choice([1, 2, 3, 4, 0.5]), r.randint(1, 10)
    kind = r.choice(["period", "vmax", "amax"])
    v_ = {"period": 2 * math.pi / w0, "vmax": A_ * w0, "amax": A_ * w0 ** 2}[kind]
    return Q(f"A particle moves with $\\ddot x = -{fmt(w0 ** 2) if w0 != 1 else ''}x$ and amplitude ${A_}$ m. Find its {({'period': 'period', 'vmax': 'maximum speed', 'amax': 'maximum acceleration'})[kind]} (3 s.f.).", fmt(v_), num(v_), fmt(v_),
             [f"$\\omega = {fmt(w0)}$", {"period": "$T = \\dfrac{2\\pi}{\\omega}$", "vmax": "$v_{max} = a\\omega$", "amax": "$a_{max} = a\\omega^2$"}[kind], f"$= {fmt(v_)}$"], marks=2)


@gen(36, "Particular integrals")
def g_particular(r):
    b_, c_ = r.randint(1, 5), r.randint(1, 6)
    kind = r.choice(["const", "lin", "exp"])
    if kind == "const":
        k0 = r.randint(1, 12)
        rhs, pi = sp.Integer(k0), sp.Rational(k0, c_)
    elif kind == "lin":
        p_, q2 = r.randint(1, 5), r.randint(-5, 5)
        rhs = p_ * x + q2
        A_, B_ = sp.symbols("A B")
        s0 = sp.solve(sp.Poly(sp.expand(b_ * A_ + c_ * (A_ * x + B_) - rhs), x).all_coeffs(), [A_, B_])
        pi = s0[A_] * x + s0[B_]
    else:
        kk = r.choice([1, 2, 3, -1])
        if kk * kk + b_ * kk + c_ == 0:
            return None
        rhs = sp.exp(kk * x)
        pi = sp.exp(kk * x) / (kk * kk + b_ * kk + c_)
    return Q(f"Find a particular integral of $y'' + {b_ if b_ > 1 else ''}y' + {L(c_ * y)} = {L(rhs)}$.", f"y = {L(pi)}", expr(pi), C(pi), ["Try the same form as the right-hand side.", "Substitute and compare coefficients.", f"$y = {L(pi)}$"], marks=4)
