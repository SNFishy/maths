"""Challenge templates: vectors, complex, matrices, number theory, probability, distributions, statistics, kinematics, forces, groups."""
import math, itertools
from fractions import Fraction as Fr
from .base import *

R = sp.Rational
S = sp.sqrt
Matrix = sp.Matrix

def _vec(r, lo=-6, hi=6, nzv=True):
    while True:
        v_ = [r.randint(lo, hi) for _ in range(3)]
        if not nzv or any(v_): return v_

def _vt(v_):
    return "\\begin{pmatrix}" + "\\\\ ".join(L(c) for c in v_) + "\\end{pmatrix}"

# ================================================================ vectors
@ch("vectors", 1)
def ve_mag(r):
    v_ = _vec(r)
    m_ = S(sum(c * c for c in v_))
    return Q(f"Find the magnitude of ${_vt(v_)}$.", L(m_), num(m_), C(m_), ["$\\lvert\\mathbf v\\rvert = \\sqrt{x^2 + y^2 + z^2}$", f"$= \\sqrt{{{sum(c * c for c in v_)}}}$", f"$= {L(m_)}$"], 1)

@ch("vectors", 1)
def ve_dot(r):
    a, b = _vec(r), _vec(r)
    v = sum(p * q for p, q in zip(a, b))
    return Q(f"Find ${_vt(a)}\\cdot{_vt(b)}$.", str(v), num(v), str(v), ["Multiply matching components and add.", " + ".join(f"({p})({q})" for p, q in zip(a, b)), f"$= {v}$"], 1)

@ch("vectors", 2)
def ve_angle(r):
    a, b = _vec(r, -4, 4), _vec(r, -4, 4)
    d = sum(p * q for p, q in zip(a, b)); na, nb = math.sqrt(sum(c * c for c in a)), math.sqrt(sum(c * c for c in b))
    ang = math.degrees(math.acos(d / (na * nb)))
    return Q(f"Find the angle between ${_vt(a)}$ and ${_vt(b)}$, to 1 d.p.", f"{ang:.1f}°", num(ang, tol=0.06), f"{ang:.1f}", [f"$\\cos\\theta = \\dfrac{{\\mathbf a\\cdot\\mathbf b}}{{\\lvert\\mathbf a\\rvert\\lvert\\mathbf b\\rvert}} = \\dfrac{{{d}}}{{{na:.4f} \\times {nb:.4f}}}$", "Take inverse cosine.", f"${ang:.1f}°$"], 3)

@ch("vectors", 2)
def ve_perp_k(r):
    a = _vec(r, -5, 5)
    b = [r.randint(-5, 5), r.randint(-5, 5), None]
    if a[2] == 0: return None
    k = R(-(a[0] * b[0] + a[1] * b[1]), a[2])
    return Q(f"Find $k$ so that ${_vt(a)}$ and ${_vt([b[0], b[1], 'k'])}$ are perpendicular.", L(k), num(k), C(k), ["Perpendicular means the scalar product is $0$.", f"${a[0] * b[0] + a[1] * b[1]} {sgn(a[2])}k = 0$", f"$k = {L(k)}$"], 2)

@ch("vectors", 3)
def ve_cross(r):
    a, b = _vec(r, -4, 4), _vec(r, -4, 4)
    c = list(Matrix(a).cross(Matrix(b)))
    if not any(c): return None
    return Q(f"Find ${_vt(a)}\\times{_vt(b)}$, giving $(x, y, z)$.", f"({c[0]}, {c[1]}, {c[2]})", tup(c), f"({c[0]}, {c[1]}, {c[2]})", ["Use the determinant with $\\mathbf i, \\mathbf j, \\mathbf k$ in the top row.", f"$= ({a[1]}\\cdot{b[2]} - {a[2]}\\cdot{b[1]}, \\ldots)$", f"$({c[0]}, {c[1]}, {c[2]})$"], 3)

@ch("vectors", 3)
def ve_plane(r):
    P = [_vec(r, -4, 4, False) for _ in range(3)]
    n_ = Matrix(P[1]) - Matrix(P[0]); m_ = Matrix(P[2]) - Matrix(P[0])
    nn = n_.cross(m_)
    if not any(nn): return None
    g = sp.gcd_list([abs(c) for c in nn if c]) or 1
    nn = nn / g
    d = nn.dot(Matrix(P[0]))
    e = nn[0] * x + nn[1] * y + nn[2] * z - d
    return Q(f"Find a Cartesian equation of the plane through $({','.join(map(str, P[0]))})$, $({','.join(map(str, P[1]))})$ and $({','.join(map(str, P[2]))})$.", f"{L(e + d)} = {d}", eqn(e), f"{C(e + d)} = {d}",
             ["Find two direction vectors in the plane and take their cross product for the normal.", f"Normal $({nn[0]}, {nn[1]}, {nn[2]})$.", f"${L(e + d)} = {d}$"], 4)

@ch("vectors", 4)
def ve_point_plane(r):
    nn = _vec(r, -4, 4)
    d = r.randint(-10, 10)
    P = _vec(r, -5, 5, False)
    v = R(abs(sum(a * b for a, b in zip(nn, P)) - d), 1) / S(sum(c * c for c in nn))
    v = sp.radsimp(v)
    return Q(f"Find the exact distance from $({','.join(map(str, P))})$ to the plane ${L(nn[0] * x + nn[1] * y + nn[2] * z)} = {d}$.", L(v), num(v), C(v), ["Distance $= \\dfrac{\\lvert ax_0 + by_0 + cz_0 - d\\rvert}{\\sqrt{a^2 + b^2 + c^2}}$", f"$= \\dfrac{{{abs(sum(a * b for a, b in zip(nn, P)) - d)}}}{{\\sqrt{{{sum(c * c for c in nn)}}}}}$", f"$= {L(v)}$"], 4)

@ch("vectors", 4)
def ve_line_plane(r):
    nn = _vec(r, -3, 3); a = _vec(r, -4, 4, False); dvec = _vec(r, -3, 3)
    den = sum(p * q for p, q in zip(nn, dvec))
    if den == 0: return None
    lam = r.randint(-3, 3)
    P = [a[i] + lam * dvec[i] for i in range(3)]
    d = sum(p * q for p, q in zip(nn, P))
    return Q(f"Find where the line $\\mathbf r = {_vt(a)} + \\lambda{_vt(dvec)}$ meets the plane ${L(nn[0] * x + nn[1] * y + nn[2] * z)} = {d}$.", f"({P[0]}, {P[1]}, {P[2]})", tup(P), f"({P[0]}, {P[1]}, {P[2]})",
             ["Substitute the line's general point into the plane.", f"$\\lambda = {lam}$", f"$({P[0]}, {P[1]}, {P[2]})$"], 3)

@ch("vectors", 5)
def ve_skew(r):
    a, b = _vec(r, -3, 3, False), _vec(r, -3, 3, False)
    d1, d2 = _vec(r, -2, 2), _vec(r, -2, 2)
    nn = Matrix(d1).cross(Matrix(d2))
    if not any(nn): return None
    v = sp.radsimp(abs((Matrix(b) - Matrix(a)).dot(nn)) / S(nn.dot(nn)))
    if v == 0: return None
    return Q(f"Find the shortest distance between the skew lines $\\mathbf r = {_vt(a)} + \\lambda{_vt(d1)}$ and $\\mathbf r = {_vt(b)} + \\mu{_vt(d2)}$.", L(v), num(v), C(v),
             [f"Common perpendicular $\\mathbf n = \\mathbf d_1\\times\\mathbf d_2 = ({nn[0]}, {nn[1]}, {nn[2]})$.", "Distance $= \\dfrac{\\lvert(\\mathbf b - \\mathbf a)\\cdot\\mathbf n\\rvert}{\\lvert\\mathbf n\\rvert}$", f"$= {L(v)}$"], 5)

@ch("vectors", 5)
def ve_volume(r):
    a, b, c = _vec(r, -3, 4), _vec(r, -3, 4), _vec(r, -3, 4)
    v = abs(Matrix([a, b, c]).det())
    if v == 0: return None
    k = r.choice(["par", "tet"])
    val = v if k == "par" else R(v, 6)
    return Q(f"Find the volume of the {'parallelepiped' if k == 'par' else 'tetrahedron'} with edges from one vertex along ${_vt(a)}$, ${_vt(b)}$ and ${_vt(c)}$.", L(val), num(val), C(val),
             ["Scalar triple product $\\mathbf a\\cdot(\\mathbf b\\times\\mathbf c)$ (a 3×3 determinant).", f"$\\lvert\\det\\rvert = {v}$", f"Volume $= {L(val)}$" + (" (one sixth)" if k == "tet" else "")], 4)

# ================================================================ complex numbers
def _zt(z_):
    return L(sp.nsimplify(z_))

@ch("complex", 1)
def cx_mult(r):
    a, b, c, d = [nz(r, -6, 6) for _ in range(4)]
    z_ = (a + b * sp.I) * (c + d * sp.I)
    z_ = sp.expand(z_)
    return Q(f"Simplify $({_zt(a + b * sp.I)})({_zt(c + d * sp.I)})$.", _zt(z_), cplx(z_), C(z_), ["Expand and use $i^2 = -1$.", f"Real part ${a * c} - ({b * d})$, imaginary part ${a * d} + {b * c}$.", f"$= {_zt(z_)}$"], 2)

@ch("complex", 1)
def cx_divide(r):
    a, b, c, d = [nz(r, -6, 6) for _ in range(4)]
    z_ = sp.simplify((a + b * sp.I) / (c + d * sp.I))
    z_ = sp.expand(z_)
    return Q(f"Write $\\dfrac{{{_zt(a + b * sp.I)}}}{{{_zt(c + d * sp.I)}}}$ in the form $x + iy$.", _zt(z_), cplx(z_), C(z_), [f"Multiply top and bottom by ${_zt(c - d * sp.I)}$.", f"Denominator ${c * c + d * d}$.", f"$= {_zt(z_)}$"], 2)

@ch("complex", 2)
def cx_modarg(r):
    a, b = r.choice([(1, 1), (1, -1), (-1, 1), (1, S(3)), (S(3), 1), (-S(3), 1), (2, 2), (0, 3), (-2, 0), (-1, -S(3))])
    k = r.choice([1, 2, 3])
    z_ = k * (a + b * sp.I)
    arg = sp.atan2(sp.im(z_), sp.re(z_))
    return Q(f"Find $\\arg({_zt(z_)})$ in the interval $(-\\pi, \\pi]$.", L(arg), num(arg), C(arg), ["Plot the point to find its quadrant.", f"Reference angle from $\\tan^{{-1}}\\left\\lvert\\tfrac{{y}}{{x}}\\right\\rvert$.", f"$\\arg z = {L(arg)}$"], 2)

@ch("complex", 2)
def cx_quad(r):
    p_, q_ = nz(r, -6, 6), r.randint(1, 6)
    z1, z2 = p_ + q_ * sp.I, p_ - q_ * sp.I
    e = sp.expand((x - z1) * (x - z2))
    return Q(f"Solve ${L(e).replace('x', 'z')} = 0$.", f"{_zt(z1)}, {_zt(z2)}", {"t": "cset", "items": [cplx(z1), cplx(z2)]}, f"{C(z1)}, {C(z2)}", ["Use the quadratic formula; the discriminant is negative.", f"$z = {p_} \\pm {q_}i$", f"$z = {_zt(z1)}$ or ${_zt(z2)}$"], 3)

@ch("complex", 3)
def cx_demoivre(r):
    a, b = r.choice([(1, 1), (1, -1), (1, S(3)), (S(3), 1), (-1, 1), (S(3), -1)])
    n_ = r.randint(3, 9)
    z_ = sp.expand(sp.simplify((a + b * sp.I) ** n_))
    return Q(f"Use de Moivre's theorem to find $({_zt(a + b * sp.I)})^{{{n_}}}$ in the form $x + iy$.", _zt(z_), cplx(z_), C(z_), ["Write in modulus-argument form first.", f"Raise the modulus to the power ${n_}$ and multiply the argument by ${n_}$.", f"$= {_zt(z_)}$"], 4)

@ch("complex", 3)
def cx_locus_circle(r):
    a, b, rr = r.randint(-5, 5), r.randint(-5, 5), r.randint(1, 6)
    k = r.choice(["max", "min"])
    d0 = math.hypot(a, b)
    v = (d0 + rr) if k == "max" else abs(d0 - rr)
    v = sp.nsimplify(S(a * a + b * b) + rr) if k == "max" else sp.Abs(S(a * a + b * b) - rr)
    return Q(f"$z$ lies on the circle $\\lvert z - ({_zt(a + b * sp.I)})\\rvert = {rr}$. Find the {'greatest' if k == 'max' else 'least'} possible value of $\\lvert z\\rvert$.", L(v), num(v), C(v),
             [f"The centre is $({a}, {b})$, at distance $\\sqrt{{{a * a + b * b}}}$ from the origin.", f"{'Add' if k == 'max' else 'Subtract'} the radius along the line through the origin.", f"$= {L(v)}$"], 4)

@ch("complex", 4)
def cx_roots_unity(r):
    n_ = r.choice([3, 4, 5, 6, 8])
    k = r.randint(1, n_ - 1)
    z_ = sp.exp(2 * sp.pi * sp.I * k / n_)
    z_ = sp.nsimplify(sp.expand_complex(z_))
    s = sum(sp.exp(2 * sp.pi * sp.I * j * k / n_) for j in range(n_))
    return Q(f"Let $\\omega = e^{{2\\pi i/{n_}}}$. Find $\\omega^{{{k}}}$ in the form $x + iy$, exactly.", _zt(z_), cplx(z_), C(z_), [f"$\\omega^{{{k}}} = \\cos\\tfrac{{{2 * k}\\pi}}{{{n_}}} + i\\sin\\tfrac{{{2 * k}\\pi}}{{{n_}}}$", "Use exact trig values.", f"$= {_zt(z_)}$"], 3)

@ch("complex", 4)
def cx_cubic_root(r):
    p_, q_, c = nz(r, -4, 4), r.randint(1, 4), nz(r, -4, 4)
    e = sp.expand((x - c) * (x ** 2 - 2 * p_ * x + p_ * p_ + q_ * q_))
    z1 = p_ + q_ * sp.I
    return Q(f"Given that $z = {_zt(z1)}$ is a root of ${L(e).replace('x', 'z')} = 0$, find the real root.", str(c), num(c), str(c),
             [f"The conjugate ${_zt(p_ - q_ * sp.I)}$ is also a root (real coefficients).", f"Their quadratic factor is $z^2 {sgn(-2 * p_)}z + {p_ * p_ + q_ * q_}$.", f"Divide: real root $z = {c}$"], 4)

@ch("complex", 5)
def cx_nth_roots(r):
    n_ = r.choice([3, 4, 6])
    m_ = r.choice([1, 8, 16, 27, 64])
    sgn_ = r.choice([1, -1])
    w = sgn_ * m_
    roots = sp.solve(x ** n_ - w, x)
    items = [cplx(sp.nsimplify(sp.expand_complex(z_))) for z_ in roots]
    return Q(f"Solve $z^{{{n_}}} = {w}$, giving all roots in the form $x + iy$.", ", ".join(_zt(sp.expand_complex(z_)) for z_ in roots), {"t": "cset", "items": items}, ", ".join(C(sp.expand_complex(z_)) for z_ in roots),
             [f"Write ${w} = {abs(w)}e^{{i({'0' if w > 0 else '\\pi'} + 2k\\pi)}}$.", f"Roots: modulus ${L(sp.Integer(abs(w)) ** R(1, n_))}$, arguments spaced by $\\tfrac{{2\\pi}}{{{n_}}}$.", "Convert each to $x + iy$."], 5)

@ch("complex", 5)
def cx_sum_cos(r):
    n_ = r.choice([5, 7, 9])
    v = R(-1, 2)
    k = r.choice(["cos", "prod"])
    if k == "cos":
        q = f"Using the {n_}th roots of unity, find $\\displaystyle\\sum_{{k=1}}^{{{(n_ - 1) // 2}}} \\cos\\dfrac{{2k\\pi}}{{{n_}}}$."
        w = [f"The {n_} roots of unity sum to $0$.", "Their real parts: $1 + 2\\sum\\cos\\frac{2k\\pi}{n} = 0$."]
    else:
        v = sp.Integer(n_)
        q = f"Find $\\displaystyle\\prod_{{k=1}}^{{{n_ - 1}}} \\left(1 - \\omega^k\\right)$ where $\\omega = e^{{2\\pi i/{n_}}}$."
        w = [f"$\\dfrac{{z^{{{n_}}} - 1}}{{z - 1}} = \\prod(z - \\omega^k) = 1 + z + \\cdots + z^{{{n_ - 1}}}$.", "Put $z = 1$."]
    return Q(q, L(v), num(v), C(v), w + [f"$= {L(v)}$"], 5)

# ================================================================ matrices
def _mt(M_):
    return L(sp.Matrix(M_))

@ch("matrices", 1)
def mx_det2(r):
    M_ = [[r.randint(-9, 9) for _ in range(2)] for _ in range(2)]
    v = sp.Matrix(M_).det()
    return Q(f"Find $\\det{_mt(M_)}$.", str(v), num(v), str(v), ["$ad - bc$", f"$({M_[0][0]})({M_[1][1]}) - ({M_[0][1]})({M_[1][0]})$", f"$= {v}$"], 1)

@ch("matrices", 1)
def mx_product(r):
    A = [[r.randint(-4, 4) for _ in range(2)] for _ in range(2)]; B = [[r.randint(-4, 4) for _ in range(2)] for _ in range(2)]
    P = sp.Matrix(A) * sp.Matrix(B)
    return Q(f"Find ${_mt(A)}{_mt(B)}$.", L(P), mat(P.tolist()), "; ".join(", ".join(str(c) for c in row) for row in P.tolist()), ["Row of the first times column of the second.", "Do each of the four entries.", f"$= {L(P)}$"], 2)

@ch("matrices", 2)
def mx_inverse2(r):
    M_ = [[r.randint(-6, 6) for _ in range(2)] for _ in range(2)]
    d = sp.Matrix(M_).det()
    if d == 0: return None
    I_ = sp.Matrix(M_).inv()
    return Q(f"Find the inverse of ${_mt(M_)}$.", L(I_), mat(I_.tolist()), "; ".join(", ".join(C(c) for c in row) for row in I_.tolist()), [f"$\\det = {d}$.", "Swap the diagonal, negate the off-diagonal, divide by the determinant.", f"$= {L(I_)}$"], 2)

@ch("matrices", 2)
def mx_det3(r):
    M_ = [[r.randint(-4, 4) for _ in range(3)] for _ in range(3)]
    v = sp.Matrix(M_).det()
    return Q(f"Find $\\det{_mt(M_)}$.", str(v), num(v), str(v), ["Expand along the first row (or a row with zeros).", "Each minor is a 2×2 determinant; alternate signs $+ - +$.", f"$= {v}$"], 3)

@ch("matrices", 3)
def mx_eigen2(r):
    l1, l2 = r.sample(range(-4, 6), 2)
    P = sp.Matrix([[1, r.randint(-2, 2)], [r.randint(-2, 2), 1]])
    if P.det() == 0: return None
    A = P * sp.diag(l1, l2) * P.inv()
    if any(not c.is_integer for c in A): return None
    return Q(f"Find the eigenvalues of ${L(A)}$.", f"{min(l1, l2)}, {max(l1, l2)}", sset([l1, l2]), f"{l1}, {l2}", ["Solve $\\det(A - \\lambda I) = 0$.", f"$\\lambda^2 - {A.trace()}\\lambda + {A.det()} = 0$", f"$\\lambda = {l1}, {l2}$"], 3)

@ch("matrices", 3)
def mx_singular_k(r):
    a, b, c = r.randint(-4, 4), r.randint(-4, 4), r.randint(-4, 4)
    kk = sp.Symbol("k")
    M_ = sp.Matrix([[1, a, b], [kk, 2, c], [3, 1, kk]])
    sols = [s_ for s_ in sp.solve(M_.det(), kk) if s_.is_real]
    if not sols or any(not s_.is_rational for s_ in sols): return None
    return Q(f"Find the values of $k$ for which ${L(M_)}$ is singular.", ", ".join(L(s_) for s_ in sols), sset([float(s_) for s_ in sols]), ", ".join(f"k = {C(s_)}" for s_ in sols), ["Singular means the determinant is $0$.", f"$\\det = {L(sp.expand(M_.det()))}$", f"$k = {', '.join(L(s_) for s_ in sols)}$"], 4)

@ch("matrices", 4)
def mx_power(r):
    l1, l2 = r.sample([-2, -1, 2, 3], 2)
    P = sp.Matrix([[1, 1], [r.choice([0, 1, 2, -1]), r.choice([2, 3, -1])]])
    if P.det() == 0: return None
    A = P * sp.diag(l1, l2) * P.inv()
    if any(not c.is_integer for c in A): return None
    n_ = r.randint(4, 8)
    An = A ** n_
    return Q(f"Use diagonalisation (or otherwise) to find ${L(A)}^{{{n_}}}$.", L(An), mat(An.tolist()), "; ".join(", ".join(str(c) for c in row) for row in An.tolist()), [f"Eigenvalues ${l1}$, ${l2}$.", f"$A^n = PD^nP^{{-1}}$ with $D^{{{n_}}} = \\operatorname{{diag}}({l1 ** n_}, {l2 ** n_})$.", f"$= {L(An)}$"], 4)

@ch("matrices", 4)
def mx_system(r):
    sol = [r.randint(-4, 4) for _ in range(3)]
    M_ = sp.Matrix([[r.randint(-3, 3) for _ in range(3)] for _ in range(3)])
    if M_.det() == 0: return None
    b = M_ * sp.Matrix(sol)
    eqs = ", ".join(f"${L(M_[i, 0] * x + M_[i, 1] * y + M_[i, 2] * z)} = {b[i]}$" for i in range(3))
    return Q(f"Solve {eqs}, giving $(x, y, z)$.", f"({', '.join(map(str, sol))})", tup(sol), f"({', '.join(map(str, sol))})", ["Use elimination or the inverse matrix.", f"$\\det = {M_.det()} \\ne 0$, so there is a unique solution.", f"$({', '.join(map(str, sol))})$"], 4)

@ch("matrices", 5)
def mx_rank_null(r):
    a, b = r.randint(-3, 3), r.randint(-3, 3)
    rows = [[1, a, b, r.randint(-2, 2)], [2, 2 * a, 2 * b, r.randint(-2, 2)]]
    rows.append([rows[0][i] + rows[1][i] for i in range(4)])
    M_ = sp.Matrix(rows)
    rk = M_.rank()
    nul = 4 - rk
    k = r.choice(["rank", "nullity"])
    v = rk if k == "rank" else nul
    return Q(f"Find the {k} of ${L(M_)}$.", str(v), num(v), str(v), ["Row reduce and count the non-zero rows (the rank).", f"Rank $= {rk}$; rank–nullity: nullity $= 4 - {rk} = {nul}$.", f"{k.capitalize()} $= {v}$"], 4)

@ch("matrices", 5)
def mx_trace_det(r):
    l = [r.randint(-3, 4) for _ in range(3)]
    k = r.choice(["det", "trace", "detinv", "tr2"])
    v = {"det": l[0] * l[1] * l[2], "trace": sum(l), "detinv": R(1, l[0] * l[1] * l[2]) if l[0] * l[1] * l[2] else None, "tr2": sum(c * c for c in l)}[k]
    if v is None: return None
    lab = {"det": "\\det A", "trace": "\\operatorname{tr}A", "detinv": "\\det(A^{-1})", "tr2": "\\operatorname{tr}(A^2)"}[k]
    return Q(f"A $3\\times3$ matrix $A$ has eigenvalues ${l[0]}$, ${l[1]}$, ${l[2]}$. Find ${lab}$.", L(v), num(v), C(v), ["$\\det$ is the product of the eigenvalues; the trace is their sum.", "$A^2$ has eigenvalues $\\lambda^2$; $A^{-1}$ has $\\lambda^{-1}$.", f"$= {L(v)}$"], 3)

# ================================================================ proof and number theory
@ch("numbertheory", 1)
def nt_hcf(r):
    a, b = r.randint(20, 400), r.randint(20, 400)
    v = math.gcd(a, b)
    k = r.choice(["hcf", "lcm"])
    v = v if k == "hcf" else a * b // v
    return Q(f"Find the {'highest common factor' if k == 'hcf' else 'lowest common multiple'} of ${a}$ and ${b}$.", str(v), num(v), str(v), ["Use prime factorisation or Euclid's algorithm.", f"$\\gcd = {math.gcd(a, b)}$" + ("; $\\text{lcm} = ab/\\gcd$" if k == "lcm" else ""), f"$= {v}$"], 1)

@ch("numbertheory", 1)
def nt_mod(r):
    a, n_, m_ = r.randint(2, 12), r.randint(10, 200), r.choice([3, 5, 7, 9, 10, 11, 13])
    v = pow(a, n_, m_)
    return Q(f"Find the remainder when ${a}^{{{n_}}}$ is divided by ${m_}$.", str(v), num(v), str(v), [f"Find the cycle of powers of ${a}$ mod ${m_}$.", "Reduce the exponent using the cycle length.", f"$= {v}$"], 3)

@ch("numbertheory", 2)
def nt_divisors(r):
    n_ = r.randint(30, 2000)
    k = r.choice(["count", "sum"])
    v = sp.divisor_count(n_) if k == "count" else sp.divisor_sigma(n_)
    f = sp.factorint(n_)
    return Q(f"Find the {'number' if k == 'count' else 'sum'} of the positive divisors of ${n_}$.", str(v), num(v), str(v), [f"${n_} = {' \\times '.join(f'{p}^{{{e}}}' for p, e in f.items())}$", "Number: $\\prod(e + 1)$. Sum: $\\prod\\dfrac{p^{e+1} - 1}{p - 1}$.", f"$= {v}$"], 3)

@ch("numbertheory", 2)
def nt_last_digit(r):
    a, n_ = r.randint(2, 99), r.randint(50, 2026)
    v = pow(a, n_, 10)
    return Q(f"Find the last digit of ${a}^{{{n_}}}$.", str(v), num(v), str(v), ["Last digits of powers repeat with period dividing 4.", f"Use ${n_} \\bmod 4 = {n_ % 4}$.", f"$= {v}$"], 2)

@ch("numbertheory", 3)
def nt_linear_congruence(r):
    m_ = r.choice([7, 11, 13, 17, 19, 23])
    a, b = r.randint(2, m_ - 1), r.randint(1, m_ - 1)
    v = (b * pow(a, -1, m_)) % m_
    return Q(f"Solve ${a}x \\equiv {b} \\pmod{{{m_}}}$, giving the least non-negative $x$.", str(v), num(v), str(v), [f"Find the inverse of ${a}$ mod ${m_}$: ${pow(a, -1, m_)}$.", f"$x \\equiv {b} \\times {pow(a, -1, m_)}$", f"$x = {v}$"], 3)

@ch("numbertheory", 3)
def nt_bezout(r):
    a, b = r.randint(20, 150), r.randint(20, 150)
    g = math.gcd(a, b)
    _, s_, t_ = sp.gcdex(a, b)
    return Q(f"Find $\\gcd({a}, {b})$ and integers $s, t$ with ${a}s + {b}t = \\gcd$. Give $\\gcd$.", str(g), num(g), str(g), ["Euclid's algorithm, then work backwards.", f"One choice: $s = {s_}$, $t = {t_}$.", f"$\\gcd = {g}$"], 3)

@ch("numbertheory", 4)
def nt_crt(r):
    m1, m2 = r.sample([3, 4, 5, 7, 8, 9, 11], 2)
    if math.gcd(m1, m2) != 1: return None
    a1, a2 = r.randint(0, m1 - 1), r.randint(0, m2 - 1)
    v = next(k for k in range(m1 * m2) if k % m1 == a1 and k % m2 == a2)
    return Q(f"Find the smallest non-negative $x$ with $x \\equiv {a1} \\pmod{{{m1}}}$ and $x \\equiv {a2} \\pmod{{{m2}}}$.", str(v), num(v), str(v), ["Chinese remainder theorem: list values for the larger modulus and test.", f"Solution is unique mod ${m1 * m2}$.", f"$x = {v}$"], 4)

@ch("numbertheory", 4)
def nt_fermat(r):
    p_ = r.choice([7, 11, 13, 17, 19, 23, 29, 31])
    a, n_ = r.randint(2, p_ - 1), r.randint(100, 10 ** 6)
    v = pow(a, n_, p_)
    return Q(f"Use Fermat's little theorem to find ${a}^{{{n_}}} \\bmod {p_}$.", str(v), num(v), str(v), [f"${a}^{{{p_ - 1}}} \\equiv 1 \\pmod{{{p_}}}$.", f"${n_} \\bmod {p_ - 1} = {n_ % (p_ - 1)}$.", f"$= {v}$"], 4)

@ch("numbertheory", 5)
def nt_totient(r):
    n_ = r.randint(20, 3000)
    v = sp.totient(n_)
    return Q(f"Find Euler's totient $\\varphi({n_})$.", str(v), num(v), str(v), [f"${n_} = {' \\times '.join(f'{p}^{{{e}}}' for p, e in sp.factorint(n_).items())}$", "$\\varphi(n) = n\\prod_{p \\mid n}\\left(1 - \\tfrac1p\\right)$", f"$= {v}$"], 4)

@ch("numbertheory", 5)
def nt_trailing_zeros(r):
    n_ = r.randint(30, 2000)
    k = r.choice(["zeros", "p"])
    if k == "zeros":
        v = sum(n_ // 5 ** i for i in range(1, 8)); q = f"How many zeros does ${n_}!$ end with?"
    else:
        p_ = r.choice([2, 3, 7]); v = sum(n_ // p_ ** i for i in range(1, 15)); q = f"Find the highest power of ${p_}$ dividing ${n_}!$."
    return Q(q, str(v), num(v), str(v), ["Legendre's formula: $\\sum_{i\\ge1}\\lfloor n/p^i\\rfloor$.", "Zeros come from factors of 10, limited by the factors of 5.", f"$= {v}$"], 5)

@ch("numbertheory", 5)
def nt_diophantine(r):
    a, b = r.randint(3, 15), r.randint(3, 15)
    if math.gcd(a, b) != 1: return None
    c_ = r.randint(a * b, 6 * a * b)
    cnt = sum(1 for xx in range(1, c_ // a + 1) if (c_ - a * xx) > 0 and (c_ - a * xx) % b == 0)
    return Q(f"How many solutions in positive integers does ${a}x + {b}y = {c_}$ have?", str(cnt), num(cnt), str(cnt), [f"Find one solution, then the general solution steps $x$ by ${b}$ and $y$ by $-{a}$.", "Count those with both $x, y > 0$.", f"$= {cnt}$"], 5)

# ================================================================ probability and counting
@ch("probability", 1)
def pr_arrange(r):
    w = r.choice(["APPLE", "BANANA", "LETTER", "SUCCESS", "STATISTICS", "MISSISSIPPI", "PEPPER", "COFFEE", "BALLOON", "COMMITTEE", "ALGEBRA", "CALCULUS", "GEOMETRY", "MATRIX", "VECTOR", "PROOF"])
    from collections import Counter
    v = math.factorial(len(w))
    for c in Counter(w).values(): v //= math.factorial(c)
    return Q(f"How many different arrangements are there of the letters of {w}?", str(v), num(v), str(v), [f"${len(w)}!$ arrangements if all letters were different.", "Divide by the factorial of each repeat count.", f"$= {v}$"], 2)

@ch("probability", 1)
def pr_two_dice(r):
    k = r.choice(["eq", "ge"])
    s_ = r.randint(2, 12) if k == "eq" else r.randint(3, 12)
    cnt = sum(1 for a in range(1, 7) for b in range(1, 7) if (a + b == s_ if k == "eq" else a + b >= s_))
    v = R(cnt, 36)
    return Q(f"Two fair dice are rolled. Find $P(\\text{{total}} {'=' if k == 'eq' else '\\ge'} {s_})$.", L(v), num(v), C(v), ["36 equally likely outcomes.", f"Count: ${cnt}$.", f"$= {L(v)}$"], 1)

@ch("probability", 2)
def pr_choose(r):
    n_, k = r.randint(6, 20), None
    k = r.randint(2, min(6, n_ - 1))
    a = r.randint(1, k)
    m_ = r.randint(a, n_ - (k - a))
    v = R(sp.binomial(m_, a) * sp.binomial(n_ - m_, k - a), sp.binomial(n_, k))
    return Q(f"A group has ${m_}$ women and ${n_ - m_}$ men. ${k}$ people are chosen at random. Find P(exactly ${a}$ women).", L(v), num(v), C(v), [f"$\\dbinom{{{m_}}}{{{a}}}\\dbinom{{{n_ - m_}}}{{{k - a}}}$ favourable.", f"$\\dbinom{{{n_}}}{{{k}}}$ total.", f"$= {L(v)}$"], 3)

@ch("probability", 2)
def pr_conditional(r):
    a, b, c = r.randint(5, 40), r.randint(5, 40), r.randint(5, 40)
    d = r.randint(5, 40)
    v = R(a, a + c)
    return Q(f"In a survey: ${a}$ people like tea and coffee, ${b}$ like tea only, ${c}$ like coffee only and ${d}$ like neither. Find P(likes tea | likes coffee).", L(v), num(v), C(v), [f"Coffee drinkers: ${a} + {c} = {a + c}$.", f"Of those, ${a}$ like tea.", f"$= {L(v)}$"], 2)

@ch("probability", 3)
def pr_bayes(r):
    p_ = r.choice([R(1, 100), R(1, 50), R(1, 20), R(1, 10), R(1, 200)])
    se = r.choice([R(9, 10), R(95, 100), R(99, 100), R(4, 5)])
    fp = r.choice([R(1, 20), R(1, 10), R(1, 50), R(1, 100)])
    v = p_ * se / (p_ * se + (1 - p_) * fp)
    return Q(f"A condition affects ${L(p_)}$ of people. A test detects it with probability ${L(se)}$ and gives a false positive with probability ${L(fp)}$. Find P(condition | positive) as an exact fraction.", L(v), num(v), C(v),
             ["Bayes: P(C | +) = P(+ | C)P(C) / P(+).", f"P(+) $= {L(p_)}\\times{L(se)} + {L(1 - p_)}\\times{L(fp)}$", f"$= {L(v)}$"], 3)

@ch("probability", 3)
def pr_expect(r):
    vals = sorted(r.sample(range(-5, 10), 3))
    ps = r.choice([(R(1, 2), R(1, 3), R(1, 6)), (R(1, 4), R(1, 4), R(1, 2)), (R(1, 5), R(2, 5), R(2, 5)), (R(1, 10), R(3, 10), R(3, 5))])
    k = r.choice(["E", "Var"])
    E = sum(v_ * p for v_, p in zip(vals, ps)); E2 = sum(v_ * v_ * p for v_, p in zip(vals, ps))
    v = E if k == "E" else E2 - E * E
    tbl = ", ".join(f"P(X = {v_}) = {L(p)}" for v_, p in zip(vals, ps))
    return Q(f"$X$ takes the values {', '.join(map(str, vals))} with ${tbl}$. Find ${'E(X)' if k == 'E' else '\\operatorname{Var}(X)'}$.", L(v), num(v), C(v), ["$E(X) = \\sum xp$, $\\operatorname{Var}(X) = E(X^2) - E(X)^2$.", f"$E(X) = {L(E)}$, $E(X^2) = {L(E2)}$", f"$= {L(v)}$"], 3)

@ch("probability", 4)
def pr_derangement(r):
    n_ = r.randint(3, 8)
    D = round(math.factorial(n_) * sum((-1) ** k / math.factorial(k) for k in range(n_ + 1)))
    v = R(D, math.factorial(n_))
    return Q(f"${n_}$ letters are put at random into ${n_}$ addressed envelopes, one each. Find P(no letter is in the right envelope).", L(v), num(v), C(v), ["Inclusion–exclusion: $D_n = n!\\sum_{k=0}^n\\dfrac{(-1)^k}{k!}$.", f"$D_{{{n_}}} = {D}$", f"$= {L(v)}$"], 4)

@ch("probability", 4)
def pr_geometric_first(r):
    p_ = r.choice([R(1, 6), R(1, 4), R(1, 3), R(1, 2), R(2, 5)])
    k = r.choice(["first", "atleast"])
    n_ = r.randint(2, 6)
    v = (1 - p_) ** (n_ - 1) * p_ if k == "first" else 1 - (1 - p_) ** n_
    return Q(f"Each trial succeeds with probability ${L(p_)}$, independently. Find P({'the first success is on trial ' + str(n_) if k == 'first' else 'at least one success in ' + str(n_) + ' trials'}).", L(v), num(v), C(v),
             ["Independent trials: multiply.", "P(at least one) $= 1 - $ P(none)." if k != "first" else f"{n_ - 1} failures then a success.", f"$= {L(v)}$"], 3)

@ch("probability", 5)
def pr_birthday(r):
    n_ = r.randint(2, 6)
    d = r.choice([6, 10, 12, 20])
    v = 1 - R(math.perm(d, n_), d ** n_)
    return Q(f"${n_}$ people each choose a number from 1 to ${d}$ at random. Find P(at least two choose the same number).", L(v), num(v), C(v), ["Complement: all different.", f"P(all different) $= \\dfrac{{{d}\\times{d - 1}\\times\\cdots}}{{{d}^{{{n_}}}}}$", f"$= {L(v)}$"], 4)

@ch("probability", 5)
def pr_gamblers(r):
    k, N = r.randint(1, 5), r.randint(6, 10)
    p_ = r.choice([R(1, 2), R(1, 3), R(2, 3), R(2, 5)])
    if p_ == R(1, 2): v = R(k, N)
    else:
        q_ = (1 - p_) / p_
        v = (1 - q_ ** k) / (1 - q_ ** N)
    return Q(f"A player starts with £${k}$ and bets £1 a round, winning with probability ${L(p_)}$. They stop at £0 or £${N}$. Find P(reaching £${N}$).", L(v), num(v), C(v), ["First-step analysis: $h_i = ph_{i+1} + qh_{i-1}$.", "Solve with $h_0 = 0$, $h_N = 1$.", f"$= {L(v)}$"], 5)

# ================================================================ distributions
from scipy import stats as _st

@ch("distributions", 1)
def ds_binom_eq(r):
    n_, p_ = r.randint(5, 20), r.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7])
    k = r.randint(0, n_)
    v = _st.binom.pmf(k, n_, p_)
    if v < 0.001: return None
    return Q(f"$X \\sim B({n_}, {p_})$. Find $P(X = {k})$ to 4 d.p.", f"{v:.4f}", num(v, tol=0.00006), f"{v:.4f}", [f"$\\dbinom{{{n_}}}{{{k}}}({p_})^{{{k}}}({1 - p_:.2g})^{{{n_ - k}}}$", "Evaluate.", f"$= {v:.4f}$"], 2)

@ch("distributions", 1)
def ds_normal_lt(r):
    mu, sd = r.randint(10, 100), r.randint(2, 15)
    a = mu + r.choice([-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5]) * sd
    v = _st.norm.cdf(a, mu, sd)
    return Q(f"$X \\sim N({mu}, {sd}^2)$. Find $P(X < {fmt(a)})$ to 4 d.p.", f"{v:.4f}", num(v, tol=0.00006), f"{v:.4f}", [f"$z = \\dfrac{{{fmt(a)} - {mu}}}{{{sd}}} = {(a - mu) / sd:.2f}$", "Use $\\Phi$.", f"$= {v:.4f}$"], 2)

@ch("distributions", 2)
def ds_poisson(r):
    lam = r.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6])
    k = r.randint(0, 6)
    kind = r.choice(["le", "eq", "ge"])
    v = _st.poisson.cdf(k, lam) if kind == "le" else _st.poisson.pmf(k, lam) if kind == "eq" else 1 - _st.poisson.cdf(k - 1, lam)
    sym = {"le": "\\le", "eq": "=", "ge": "\\ge"}[kind]
    return Q(f"$X \\sim \\text{{Po}}({lam})$. Find $P(X {sym} {k})$ to 4 d.p.", f"{v:.4f}", num(v, tol=0.00006), f"{v:.4f}", ["$P(X = r) = \\dfrac{e^{-\\lambda}\\lambda^r}{r!}$", "Add the probabilities needed (or use the complement).", f"$= {v:.4f}$"], 2)

@ch("distributions", 2)
def ds_normal_between(r):
    mu, sd = r.randint(20, 80), r.randint(2, 10)
    a, b = sorted(mu + sd * c for c in r.sample([-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], 2))
    v = _st.norm.cdf(b, mu, sd) - _st.norm.cdf(a, mu, sd)
    return Q(f"$X \\sim N({mu}, {sd * sd})$. Find $P({fmt(a)} < X < {fmt(b)})$ to 4 d.p.", f"{v:.4f}", num(v, tol=0.00006), f"{v:.4f}", ["Standardise both ends.", "$\\Phi(z_2) - \\Phi(z_1)$", f"$= {v:.4f}$"], 3)

@ch("distributions", 3)
def ds_inverse_normal(r):
    mu, p_ = r.randint(20, 100), r.choice([0.05, 0.1, 0.15, 0.2, 0.025, 0.01])
    a = mu + r.randint(3, 20)
    sd = (a - mu) / _st.norm.ppf(1 - p_)
    return Q(f"$X \\sim N({mu}, \\sigma^2)$ and $P(X > {a}) = {p_}$. Find $\\sigma$ to 3 s.f.", fmt(sd), num(sd, tol=0.005 * sd), fmt(sd), [f"$\\dfrac{{{a} - {mu}}}{{\\sigma}} = z$ with $P(Z > z) = {p_}$.", f"$z = {_st.norm.ppf(1 - p_):.4f}$", f"$\\sigma = {fmt(sd)}$"], 3)

@ch("distributions", 3)
def ds_pdf_k(r):
    n_ = r.randint(1, 4); a = r.randint(1, 3)
    k = R(n_ + 1, a ** (n_ + 1))
    return Q(f"$X$ has pdf $f(x) = kx^{{{n_}}}$ for $0 \\le x \\le {a}$, and $0$ otherwise. Find $k$.", L(k), num(k), C(k), ["The total probability is 1.", f"$k\\int_0^{{{a}}}x^{{{n_}}}\\,dx = k\\dfrac{{{a}^{{{n_ + 1}}}}}{{{n_ + 1}}} = 1$", f"$k = {L(k)}$"], 3)

@ch("distributions", 4)
def ds_pdf_moments(r):
    n_, a = r.randint(1, 3), r.randint(1, 3)
    k = R(n_ + 1, a ** (n_ + 1))
    kind = r.choice(["E", "Var", "median"])
    E = k * sp.integrate(x ** (n_ + 1), (x, 0, a)); E2 = k * sp.integrate(x ** (n_ + 2), (x, 0, a))
    v = {"E": E, "Var": E2 - E * E, "median": a * sp.Rational(1, 2) ** R(1, n_ + 1)}[kind]
    return Q(f"$X$ has pdf $f(x) = {L(k)}x^{{{n_}}}$ on $[0, {a}]$. Find {'$E(X)$' if kind == 'E' else '$\\operatorname{Var}(X)$' if kind == 'Var' else 'the median'} exactly.", L(v), num(v), C(v),
             ["$E(X) = \\int xf(x)\\,dx$; $\\operatorname{Var} = E(X^2) - E(X)^2$; median: $F(m) = \\tfrac12$.", f"$E(X) = {L(E)}$", f"$= {L(v)}$"], 4)

@ch("distributions", 4)
def ds_sum_normals(r):
    m1, s1, m2, s2 = r.randint(10, 50), r.randint(2, 6), r.randint(10, 50), r.randint(2, 6)
    c = r.choice([0, 5, 10, -5])
    mu, sd = m1 - m2, math.hypot(s1, s2)
    v = 1 - _st.norm.cdf(c, mu, sd)
    return Q(f"$X \\sim N({m1}, {s1 * s1})$ and $Y \\sim N({m2}, {s2 * s2})$ are independent. Find $P(X - Y > {c})$ to 4 d.p.", f"{v:.4f}", num(v, tol=0.00006), f"{v:.4f}", [f"$X - Y \\sim N({mu}, {s1 * s1 + s2 * s2})$ (variances add).", "Standardise.", f"$= {v:.4f}$"], 4)

@ch("distributions", 5)
def ds_mgf(r):
    k = r.choice(["poi", "exp", "geo"])
    a = r.randint(2, 6)
    if k == "poi": v = a + a * a; q = f"$X \\sim \\text{{Po}}({a})$ has mgf $M(t) = e^{{{a}(e^t - 1)}}$. Use it to find $E(X^2)$."
    elif k == "exp": v = R(2, a * a); q = f"$X \\sim \\text{{Exp}}({a})$ has mgf $M(t) = \\dfrac{{{a}}}{{{a} - t}}$. Use it to find $E(X^2)$."
    else: p_ = R(1, a); v = (2 - p_) / p_ ** 2; q = f"$X \\sim \\text{{Geo}}\\left(\\tfrac{{1}}{{{a}}}\\right)$ (trials to first success). Find $E(X^2)$."
    return Q(q, L(v), num(v), C(v), ["$E(X^2) = M''(0)$, or $\\operatorname{Var}(X) + E(X)^2$.", "Differentiate twice and put $t = 0$.", f"$= {L(v)}$"], 5)

@ch("distributions", 5)
def ds_min_exp(r):
    a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    k = r.choice(["mean", "first"])
    v = R(1, a + b + c) if k == "mean" else R(a, a + b + c)
    return Q(f"Three components fail independently after $\\text{{Exp}}({a})$, $\\text{{Exp}}({b})$ and $\\text{{Exp}}({c})$ times. Find {'the expected time to the first failure' if k == 'mean' else 'P(the first component fails first)'}.", L(v), num(v), C(v),
             [f"$\\min$ of independent exponentials is $\\text{{Exp}}({a + b + c})$.", "P(component $i$ first) $= \\lambda_i/\\sum\\lambda$.", f"$= {L(v)}$"], 5)

# ================================================================ statistical inference
@ch("statistics", 1)
def st_mean_sd(r):
    data = [r.randint(1, 30) for _ in range(r.randint(5, 9))]
    k = r.choice(["mean", "var"])
    m_ = R(sum(data), len(data)); var = R(sum(d * d for d in data), len(data)) - m_ * m_
    v = m_ if k == "mean" else var
    return Q(f"For the data {', '.join(map(str, data))}, find the {'mean' if k == 'mean' else 'variance (divide by $n$)'}.", L(v), num(v), C(v), [f"$\\sum x = {sum(data)}$, $\\sum x^2 = {sum(d * d for d in data)}$, $n = {len(data)}$.", "Mean $\\sum x/n$; variance $\\sum x^2/n - \\bar x^2$.", f"$= {L(v)}$"], 1)

@ch("statistics", 2)
def st_ci_z(r):
    xbar, sd, n_ = r.randint(20, 80) + r.randint(0, 9) / 10, r.randint(2, 12), r.choice([16, 25, 36, 49, 64, 100])
    c = r.choice([90, 95, 99])
    z_ = _st.norm.ppf(1 - (100 - c) / 200)
    lo, hi = xbar - z_ * sd / math.sqrt(n_), xbar + z_ * sd / math.sqrt(n_)
    return Q(f"A sample of ${n_}$ from a normal population with $\\sigma = {sd}$ has mean ${xbar}$. Find the upper limit of a {c}% confidence interval for $\\mu$, to 3 d.p.", f"{hi:.3f}", num(hi, tol=0.0006), f"{hi:.3f}", [f"$\\bar x \\pm z\\dfrac{{\\sigma}}{{\\sqrt n}}$ with $z = {z_:.4f}$.", f"Interval $({lo:.3f}, {hi:.3f})$", f"Upper limit ${hi:.3f}$"], 3)

@ch("statistics", 2)
def st_binom_test(r):
    n_, p0 = r.choice([10, 12, 15, 20, 25]), r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
    xobs = r.randint(int(n_ * p0) + 2, n_)
    pv = 1 - _st.binom.cdf(xobs - 1, n_, p0)
    return Q(f"$H_0: p = {p0}$, $H_1: p > {p0}$. In ${n_}$ trials there were ${xobs}$ successes. Find the p-value $P(X \\ge {xobs})$ to 4 d.p.", f"{pv:.4f}", num(pv, tol=0.00006), f"{pv:.4f}", [f"Under $H_0$, $X \\sim B({n_}, {p0})$.", f"$P(X \\ge {xobs}) = 1 - P(X \\le {xobs - 1})$", f"$= {pv:.4f}$"], 3)

@ch("statistics", 3)
def st_t_ci(r):
    n_ = r.choice([6, 8, 10, 12, 15])
    xbar, s_ = r.randint(10, 60) + r.randint(0, 9) / 10, r.randint(2, 9) + r.randint(0, 9) / 10
    t_ = _st.t.ppf(0.975, n_ - 1)
    hw = t_ * s_ / math.sqrt(n_)
    return Q(f"A sample of ${n_}$ from a normal population has $\\bar x = {xbar}$ and $s = {s_}$. Find the half-width of the 95% confidence interval for $\\mu$, to 3 d.p.", f"{hw:.3f}", num(hw, tol=0.0006), f"{hw:.3f}", [f"$\\sigma$ unknown: use $t_{{{n_ - 1}}}$, $t = {t_:.3f}$.", f"Half-width $t\\dfrac{{s}}{{\\sqrt n}}$", f"$= {hw:.3f}$"], 3)

@ch("statistics", 3)
def st_mle(r):
    data = [r.randint(0, 8) for _ in range(r.randint(5, 8))]
    k = r.choice(["poi", "exp", "geo"])
    m_ = R(sum(data), len(data))
    if k == "poi": v = m_; d = "Poisson($\\lambda$)"
    elif k == "exp":
        data = [d_ + 1 for d_ in data]; m_ = R(sum(data), len(data)); v = 1 / m_; d = "exponential with rate $\\lambda$"
    else:
        data = [d_ + 1 for d_ in data]; m_ = R(sum(data), len(data)); v = 1 / m_; d = "geometric($p$) on $\\{1, 2, \\ldots\\}$"
    return Q(f"Data {', '.join(map(str, data))} come from a {d}. Find the maximum likelihood estimate of the parameter.", L(v), num(v), C(v), ["Write the log-likelihood, differentiate and set to zero.", f"$\\bar x = {L(m_)}$", f"$\\hat\\theta = {L(v)}$"], 4)

@ch("statistics", 4)
def st_chi2(r):
    obs = [r.randint(10, 40) for _ in range(4)]
    n_ = sum(obs)
    exp_ = n_ / 4
    chi = sum((o - exp_) ** 2 / exp_ for o in obs)
    return Q(f"A four-sided spinner gives frequencies {', '.join(map(str, obs))}. Calculate the $\\chi^2$ statistic for a test that it is fair, to 3 d.p.", f"{chi:.3f}", num(chi, tol=0.0006), f"{chi:.3f}", [f"Expected ${fmt(exp_, 4)}$ each.", "$\\sum\\dfrac{(O - E)^2}{E}$", f"$= {chi:.3f}$ on 3 degrees of freedom"], 3)

@ch("statistics", 4)
def st_correlation(r):
    n_ = r.randint(5, 7)
    xs = r.sample(range(1, 20), n_); ys = [round(2 * xx + r.randint(-6, 6)) for xx in xs]
    rr = float(_st.pearsonr(xs, ys)[0])
    pts = ", ".join(f"({a}, {b})" for a, b in zip(xs, ys))
    return Q(f"Find the product-moment correlation coefficient for {pts}, to 3 d.p.", f"{rr:.3f}", num(rr, tol=0.0006), f"{rr:.3f}", ["$r = \\dfrac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}}$", "Compute the sums carefully.", f"$r = {rr:.3f}$"], 4)

@ch("statistics", 5)
def st_power(r):
    n_, p0, p1 = r.choice([10, 15, 20]), 0.5, r.choice([0.6, 0.7, 0.8])
    # critical region X >= c with size <= 5%
    c = next(k for k in range(n_ + 1) if 1 - _st.binom.cdf(k - 1, n_, p0) <= 0.05)
    pw = 1 - _st.binom.cdf(c - 1, n_, p1)
    return Q(f"Test $H_0: p = 0.5$ against $H_1: p > 0.5$ at the 5% level with ${n_}$ trials. Find the power of the test when $p = {p1}$, to 4 d.p.", f"{pw:.4f}", num(pw, tol=0.00006), f"{pw:.4f}", [f"Critical region $X \\ge {c}$ (size $\\le 5\\%$).", f"Power $= P(X \\ge {c} \\mid p = {p1})$", f"$= {pw:.4f}$"], 5)

@ch("statistics", 5)
def st_bayes_beta(r):
    a, b = r.randint(1, 5), r.randint(1, 5)
    n_ = r.randint(5, 20); k = r.randint(0, n_)
    v = R(a + k, a + b + n_)
    return Q(f"Prior $p \\sim \\text{{Beta}}({a}, {b})$. In ${n_}$ trials there are ${k}$ successes. Find the posterior mean of $p$.", L(v), num(v), C(v), [f"Posterior $\\text{{Beta}}({a + k}, {b + n_ - k})$.", "Mean of Beta$(\\alpha, \\beta)$ is $\\dfrac{\\alpha}{\\alpha + \\beta}$.", f"$= {L(v)}$"], 4)

@ch("statistics", 5)
def st_sample_size(r):
    sd, E = r.randint(3, 20), r.choice([0.5, 1, 1.5, 2])
    c = r.choice([90, 95, 99])
    z_ = _st.norm.ppf(1 - (100 - c) / 200)
    nmin = math.ceil((z_ * sd / E) ** 2)
    return Q(f"With $\\sigma = {sd}$, find the smallest sample size so that a {c}% confidence interval for $\\mu$ has half-width at most ${E}$.", str(nmin), num(nmin), str(nmin), [f"$z\\dfrac{{\\sigma}}{{\\sqrt n}} \\le {E}$ with $z = {z_:.4f}$.", f"$n \\ge ({z_:.4f}\\times{sd}/{E})^2 = {(z_ * sd / E) ** 2:.2f}$", f"$n = {nmin}$"], 4)

# ================================================================ kinematics
G = 9.8

@ch("kinematics", 1)
def ki_suvat(r):
    u_, a, t_ = r.randint(0, 20), r.choice([-3, -2, -1.5, 0.5, 1, 1.5, 2, 3, 4]), r.randint(2, 12)
    k = r.choice(["v", "s"])
    v = u_ + a * t_ if k == "v" else u_ * t_ + 0.5 * a * t_ * t_
    return Q(f"A particle has initial speed ${u_}$ m s⁻¹ and constant acceleration ${a}$ m s⁻². Find its {'velocity' if k == 'v' else 'displacement'} after ${t_}$ s.", fmt(v, 4), num(v), fmt(v, 4), ["$v = u + at$, $s = ut + \\tfrac12at^2$.", "Substitute.", f"$= {fmt(v, 4)}$"], 1)

@ch("kinematics", 2)
def ki_vertical(r):
    u_ = r.randint(5, 30)
    k = r.choice(["h", "t"])
    v = u_ * u_ / (2 * G) if k == "h" else 2 * u_ / G
    return Q(f"A ball is thrown vertically upwards at ${u_}$ m s⁻¹. Find {'its greatest height' if k == 'h' else 'the time until it returns to the start'}, to 3 s.f. ($g = 9.8$)", fmt(v), num(v, tol=0.005 * v), fmt(v), ["$v^2 = u^2 - 2gs$ or $s = ut - \\tfrac12gt^2$.", "At the top $v = 0$." if k == "h" else "Set $s = 0$.", f"$= {fmt(v)}$"], 2)

@ch("kinematics", 2)
def ki_variable(r):
    a, b, c = r.randint(1, 4), r.randint(-6, 6), r.randint(-5, 5)
    t1 = r.randint(1, 4)
    vt = a * t ** 2 + b * t + c
    k = r.choice(["acc", "disp"])
    v = sp.diff(vt, t).subs(t, t1) if k == "acc" else sp.integrate(vt, (t, 0, t1))
    return Q(f"A particle has velocity $v = {L(vt)}$ m s⁻¹. Find {'its acceleration at $t = ' + str(t1) + '$' if k == 'acc' else 'its displacement from $t = 0$ to $t = ' + str(t1) + '$'}.", L(v), num(v), C(v), ["Differentiate $v$ for acceleration; integrate for displacement.", f"{'$a = ' + L(sp.diff(vt, t)) + '$' if k == 'acc' else '$s = ' + L(sp.integrate(vt, t)) + '$'}", f"$= {L(v)}$"], 2)

@ch("kinematics", 3)
def ki_projectile_range(r):
    U, th = r.randint(10, 40), r.choice([15, 20, 30, 40, 45, 50, 60, 70])
    k = r.choice(["range", "height", "time"])
    rad = math.radians(th)
    v = {"range": U * U * math.sin(2 * rad) / G, "height": (U * math.sin(rad)) ** 2 / (2 * G), "time": 2 * U * math.sin(rad) / G}[k]
    return Q(f"A projectile is launched from level ground at ${U}$ m s⁻¹ at ${th}°$ above the horizontal. Find {'its range' if k == 'range' else 'its greatest height' if k == 'height' else 'its time of flight'}, to 3 s.f. ($g = 9.8$)", fmt(v), num(v, tol=0.005 * v), fmt(v),
             [f"Components: ${U}\\cos{th}°$ horizontally, ${U}\\sin{th}°$ vertically.", "Vertical motion has acceleration $-g$.", f"$= {fmt(v)}$"], 3)

@ch("kinematics", 3)
def ki_catch_up(r):
    u1, a1, u2 = r.randint(0, 5), r.choice([1, 2, 3, 0.5]), r.randint(6, 15)
    # car A starts from rest(u1) with accel a1, car B constant u2 starting together: when does A catch B? u1 t + 0.5 a1 t^2 = u2 t
    t_ = 2 * (u2 - u1) / a1
    return Q(f"Car A passes a point at ${u1}$ m s⁻¹, accelerating at ${a1}$ m s⁻². At the same moment car B passes the same point at a steady ${u2}$ m s⁻¹. When does A draw level with B?", fmt(t_, 4), num(t_), fmt(t_, 4), [f"${u1}t + \\tfrac12({a1})t^2 = {u2}t$", "Divide by $t$ (not $0$).", f"$t = {fmt(t_, 4)}$ s"], 3)

@ch("kinematics", 4)
def ki_projectile_cliff(r):
    U, th, h = r.randint(10, 30), r.choice([0, 20, 30, 45]), r.randint(10, 60)
    rad = math.radians(th)
    vy = U * math.sin(rad)
    tt = (vy + math.sqrt(vy * vy + 2 * G * h)) / G
    dist = U * math.cos(rad) * tt
    return Q(f"A stone is thrown from a cliff ${h}$ m above the sea at ${U}$ m s⁻¹ at ${th}°$ above the horizontal. How far from the foot of the cliff does it land? (3 s.f., $g = 9.8$)", fmt(dist), num(dist, tol=0.005 * dist), fmt(dist),
             [f"Vertical: $-{h} = {fmt(vy, 4)}t - 4.9t^2$.", f"$t = {tt:.3f}$ s", f"Horizontal distance $= {fmt(U * math.cos(rad), 4)} \\times {tt:.3f} = {fmt(dist)}$ m"], 4)

@ch("kinematics", 4)
def ki_vector_motion(r):
    p0 = [r.randint(-5, 5), r.randint(-5, 5)]; v0 = [r.randint(-4, 4), r.randint(-4, 4)]; a = [r.randint(-2, 2), r.randint(-2, 2)]
    t1 = r.randint(1, 5)
    P = [p0[i] + v0[i] * t1 + R(a[i] * t1 * t1, 2) for i in range(2)]
    return Q(f"A particle starts at $({p0[0]}, {p0[1]})$ m with velocity $({v0[0]}\\mathbf i {sgn(v0[1])}\\mathbf j)$ m s⁻¹ and constant acceleration $({a[0]}\\mathbf i {sgn(a[1])}\\mathbf j)$ m s⁻². Find its position after ${t1}$ s, as $(x, y)$.", f"({L(P[0])}, {L(P[1])})", tup([float(P[0]), float(P[1])]), f"({C(P[0])}, {C(P[1])})",
             ["$\\mathbf r = \\mathbf r_0 + \\mathbf ut + \\tfrac12\\mathbf at^2$", "Work each component separately.", f"$({L(P[0])}, {L(P[1])})$"], 3)

@ch("kinematics", 5)
def ki_max_range_angle(r):
    U, h = r.randint(10, 25), r.randint(5, 40)
    # maximum range from height h: R = (U/g) sqrt(U^2 + 2 g h)
    v = U / G * math.sqrt(U * U + 2 * G * h)
    return Q(f"A ball is thrown at ${U}$ m s⁻¹ from ${h}$ m above level ground. Find the greatest horizontal distance it can reach, to 3 s.f. ($g = 9.8$)", fmt(v), num(v, tol=0.005 * v), fmt(v),
             ["Maximise range over the launch angle (or use the envelope of trajectories).", "$R_{max} = \\dfrac{U}{g}\\sqrt{U^2 + 2gh}$", f"$= {fmt(v)}$ m"], 5)

@ch("kinematics", 5)
def ki_resisted(r):
    k, u_ = r.choice([0.1, 0.2, 0.5, 1]), r.randint(5, 30)
    # dv/dt = -k v ; distance to stop = u/k ; time to halve = ln2/k
    kind = r.choice(["dist", "half"])
    v = u_ / k if kind == "dist" else math.log(2) / k
    return Q(f"A boat moving at ${u_}$ m s⁻¹ cuts its engine; then $\\dfrac{{dv}}{{dt}} = -{k}v$. Find {'the total distance it travels' if kind == 'dist' else 'the time for its speed to halve'}, to 3 s.f.", fmt(v), num(v, tol=0.005 * v), fmt(v),
             [f"$v = {u_}e^{{-{k}t}}$", "Integrate $v$ from $0$ to $\\infty$ for distance." if kind == "dist" else "Solve $e^{-kt} = \\tfrac12$.", f"$= {fmt(v)}$"], 4)

# ================================================================ forces
@ch("forces", 1)
def fo_newton2(r):
    m_, F1, F2 = r.randint(1, 20), r.randint(5, 60), r.randint(0, 30)
    a = (F1 - F2) / m_
    return Q(f"A ${m_}$ kg box is pulled by a horizontal force of ${F1}$ N against resistance ${F2}$ N. Find its acceleration (3 s.f.).", fmt(a), num(a, tol=0.005 * abs(a) + 1e-9), fmt(a), ["$F = ma$ with the resultant force.", f"${F1} - {F2} = {m_}a$", f"$a = {fmt(a)}$ m s⁻²"], 1)

@ch("forces", 2)
def fo_resolve(r):
    F, th = r.randint(5, 50), r.choice([20, 30, 35, 40, 45, 50, 60, 70])
    k = r.choice(["x", "y", "res"])
    F2 = r.randint(5, 40)
    if k == "res":
        X_, Y_ = F * math.cos(math.radians(th)) + F2, F * math.sin(math.radians(th))
        v = math.hypot(X_, Y_); q = f"Forces of ${F}$ N at ${th}°$ to the $x$-axis and ${F2}$ N along the $x$-axis act on a particle. Find the magnitude of the resultant (3 s.f.)."
    else:
        v = F * (math.cos if k == "x" else math.sin)(math.radians(th)); q = f"Find the {'horizontal' if k == 'x' else 'vertical'} component of a ${F}$ N force at ${th}°$ above the horizontal (3 s.f.)."
    return Q(q, fmt(v), num(v, tol=0.005 * v), fmt(v), ["Resolve: $F\\cos\\theta$ along, $F\\sin\\theta$ perpendicular.", "Combine with Pythagoras if needed.", f"$= {fmt(v)}$ N"], 2)

@ch("forces", 2)
def fo_slope_smooth(r):
    th, m_ = r.choice([10, 15, 20, 25, 30, 35, 40]), r.randint(1, 20)
    a = G * math.sin(math.radians(th))
    return Q(f"A ${m_}$ kg block slides down a smooth slope inclined at ${th}°$. Find its acceleration (3 s.f., $g = 9.8$).", fmt(a), num(a, tol=0.005 * a), fmt(a), ["Resolve weight along the slope: $mg\\sin\\theta$.", "$mg\\sin\\theta = ma$", f"$a = {fmt(a)}$ m s⁻²"], 2)

@ch("forces", 3)
def fo_slope_rough(r):
    th, mu, m_ = r.choice([20, 25, 30, 35, 40, 45]), r.choice([0.1, 0.2, 0.25, 0.3, 0.4]), r.randint(1, 20)
    a = G * (math.sin(math.radians(th)) - mu * math.cos(math.radians(th)))
    if a <= 0: return None
    return Q(f"A ${m_}$ kg block slides down a rough slope at ${th}°$ with $\\mu = {mu}$. Find its acceleration (3 s.f.).", fmt(a), num(a, tol=0.005 * a), fmt(a), ["$R = mg\\cos\\theta$, friction $\\mu R$ up the slope.", "$mg\\sin\\theta - \\mu mg\\cos\\theta = ma$", f"$a = {fmt(a)}$ m s⁻²"], 3)

@ch("forces", 3)
def fo_pulley(r):
    m1, m2 = r.sample(range(1, 12), 2)
    if m1 < m2: m1, m2 = m2, m1
    k = r.choice(["a", "T"])
    a = (m1 - m2) * G / (m1 + m2); T_ = 2 * m1 * m2 * G / (m1 + m2)
    v = a if k == "a" else T_
    return Q(f"Particles of ${m1}$ kg and ${m2}$ kg hang either side of a smooth pulley. Find {'the acceleration' if k == 'a' else 'the tension'} (3 s.f.).", fmt(v), num(v, tol=0.005 * v), fmt(v), [f"${m1}g - T = {m1}a$, $T - {m2}g = {m2}a$", "Add to eliminate $T$.", f"$= {fmt(v)}$"], 3)

@ch("forces", 4)
def fo_moments_beam(r):
    Lb, W = r.randint(4, 12), r.randint(50, 300)
    d = r.randint(1, Lb - 1); w2 = r.randint(20, 200)
    # uniform beam on supports at the ends, extra load at distance d from A
    RB = (W * Lb / 2 + w2 * d) / Lb; RA = W + w2 - RB
    k = r.choice(["A", "B"])
    v = RA if k == "A" else RB
    return Q(f"A uniform ${Lb}$ m beam of weight ${W}$ N rests on supports at its ends $A$ and $B$. A ${w2}$ N load sits ${d}$ m from $A$. Find the reaction at ${k}$ (3 s.f.).", fmt(v), num(v, tol=0.005 * v), fmt(v), ["Take moments about the other support.", f"$R_B \\times {Lb} = {W} \\times {fmt(Lb / 2)} + {w2} \\times {d}$", f"$R_{k} = {fmt(v)}$ N"], 3)

@ch("forces", 4)
def fo_ladder(r):
    th = r.choice([50, 55, 60, 65, 70, 75])
    mu = 1 / (2 * math.tan(math.radians(th)))
    return Q(f"A uniform ladder rests against a smooth wall at ${th}°$ to rough horizontal ground and is about to slip. Find $\\mu$ (3 s.f.).", fmt(mu), num(mu, tol=0.005 * mu), fmt(mu), ["Moments about the foot: $S\\ell\\sin\\theta = W\\tfrac\\ell2\\cos\\theta$.", "Friction $F = S = \\mu R$, $R = W$.", f"$\\mu = \\dfrac{{1}}{{2\\tan\\theta}} = {fmt(mu)}$"], 4)

@ch("forces", 5)
def fo_min_pull(r):
    W, mu = r.randint(50, 400), r.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.75])
    P = mu * W / math.sqrt(1 + mu * mu)
    return Q(f"A crate of weight ${W}$ N rests on rough ground with $\\mu = {mu}$. Find the least force, at any angle, that will just move it (3 s.f.).", fmt(P), num(P, tol=0.005 * P), fmt(P), ["Pull at angle $\\alpha$: $P\\cos\\alpha = \\mu(W - P\\sin\\alpha)$.", "$P$ is least when $\\tan\\alpha = \\mu$.", f"$P_{{min}} = \\dfrac{{\\mu W}}{{\\sqrt{{1 + \\mu^2}}}} = {fmt(P)}$ N"], 5)

@ch("forces", 5)
def fo_centre_mass(r):
    a, b = r.randint(2, 10), r.randint(2, 10)
    # L-shaped lamina: rectangle a x 1 along x, plus 1 x b up y from origin; uniform
    m1, m2 = a, b - 1
    xb = R(m1 * R(a, 2) + m2 * R(1, 2), m1 + m2)
    return Q(f"An L-shaped uniform lamina is made of a ${a}\\times1$ rectangle along the $x$-axis from the origin and a $1\\times{b - 1}$ rectangle on top of it at the origin end. Find $\\bar x$.", L(xb), num(xb), C(xb), ["Treat each rectangle as a point mass at its centre.", f"$\\bar x = \\dfrac{{{a}\\times{L(R(a, 2))} + {b - 1}\\times\\tfrac12}}{{{a + b - 1}}}$", f"$= {L(xb)}$"], 4)

# ================================================================ groups
@ch("groups", 1)
def gr_order_zn(r):
    n_ = r.randint(6, 40); a = r.randint(1, n_ - 1)
    v = n_ // math.gcd(a, n_)
    return Q(f"Find the order of ${a}$ in $(\\mathbb Z_{{{n_}}}, +)$.", str(v), num(v), str(v), ["Smallest $k$ with $ka \\equiv 0$.", f"$k = \\dfrac{{n}}{{\\gcd(a, n)}} = \\dfrac{{{n_}}}{{{math.gcd(a, n_)}}}$", f"$= {v}$"], 1)

@ch("groups", 2)
def gr_order_mult(r):
    p_ = r.choice([7, 11, 13, 17, 19, 23])
    a = r.randint(2, p_ - 1)
    v = sp.n_order(a, p_)
    return Q(f"Find the order of ${a}$ in the multiplicative group $\\mathbb Z_{{{p_}}}^*$.", str(v), num(v), str(v), [f"The order divides ${p_ - 1}$ (Lagrange).", "Test the divisors in increasing order.", f"$= {v}$"], 2)

@ch("groups", 2)
def gr_generators(r):
    n_ = r.randint(5, 60)
    v = sp.totient(n_)
    return Q(f"How many generators does the cyclic group $\\mathbb Z_{{{n_}}}$ have?", str(v), num(v), str(v), ["$a$ generates when $\\gcd(a, n) = 1$.", "Count them: $\\varphi(n)$.", f"$= {v}$"], 3)

@ch("groups", 3)
def gr_perm_order(r):
    n_ = r.randint(5, 9)
    perm = list(range(1, n_ + 1)); r.shuffle(perm)
    from sympy.combinatorics import Permutation
    P = Permutation([p - 1 for p in perm])
    v = P.order()
    return Q(f"Find the order of the permutation $\\begin{{pmatrix}}{' & '.join(map(str, range(1, n_ + 1)))}\\\\ {' & '.join(map(str, perm))}\\end{{pmatrix}}$.", str(v), num(v), str(v), ["Write it as disjoint cycles.", f"Cycle lengths: {', '.join(str(len(c)) for c in P.cyclic_form) or '1'}.", f"Order = lcm $= {v}$"], 3)

@ch("groups", 3)
def gr_perm_sign(r):
    n_ = r.randint(4, 8)
    perm = list(range(1, n_ + 1)); r.shuffle(perm)
    from sympy.combinatorics import Permutation
    P = Permutation([p - 1 for p in perm])
    v = P.signature()
    return Q(f"Find the sign ($1$ or $-1$) of the permutation $\\begin{{pmatrix}}{' & '.join(map(str, range(1, n_ + 1)))}\\\\ {' & '.join(map(str, perm))}\\end{{pmatrix}}$.", str(v), num(v), str(v), ["Write as disjoint cycles; a $k$-cycle has sign $(-1)^{k-1}$.", "Multiply the signs.", f"$= {v}$"], 3)

@ch("groups", 4)
def gr_count_order(r):
    n_ = r.randint(6, 60)
    ds = [d for d in sp.divisors(n_) if 1 < d < n_]
    if not ds: return None
    d = r.choice(ds)
    v = sp.totient(d)
    return Q(f"How many elements of order ${d}$ are there in $\\mathbb Z_{{{n_}}}$?", str(v), num(v), str(v), [f"The unique subgroup of order ${d}$ is cyclic.", f"It has $\\varphi({d})$ generators.", f"$= {v}$"], 4)

@ch("groups", 4)
def gr_cyclic_product(r):
    m_, n_ = r.randint(2, 15), r.randint(2, 15)
    k = r.choice(["order", "cyclic"])
    if k == "order":
        a, b = r.randint(1, m_ - 1), r.randint(1, n_ - 1)
        v = math.lcm(m_ // math.gcd(a, m_), n_ // math.gcd(b, n_))
        return Q(f"Find the order of $({a}, {b})$ in $\\mathbb Z_{{{m_}}}\\times\\mathbb Z_{{{n_}}}$.", str(v), num(v), str(v), ["Order of a pair is the lcm of the orders.", f"Orders ${m_ // math.gcd(a, m_)}$ and ${n_ // math.gcd(b, n_)}$.", f"$= {v}$"], 3)
    v = 1 if math.gcd(m_, n_) == 1 else 0
    return Q(f"Is $\\mathbb Z_{{{m_}}}\\times\\mathbb Z_{{{n_}}}$ cyclic? Answer 1 for yes, 0 for no.", str(v), num(v), str(v), ["It is cyclic exactly when $\\gcd(m, n) = 1$.", f"$\\gcd({m_}, {n_}) = {math.gcd(m_, n_)}$", f"{'Yes' if v else 'No'}: ${v}$"], 4)

@ch("groups", 5)
def gr_abelian_count(r):
    n_ = r.choice([8, 12, 16, 24, 27, 32, 36, 48, 64, 72, 100, 108, 128, 144, 200, 216, 243, 256])
    v = 1
    for p_, e in sp.factorint(n_).items(): v *= sp.functions.combinatorial.numbers.partition(e)
    return Q(f"How many abelian groups of order ${n_}$ are there, up to isomorphism?", str(v), num(v), str(v), [f"${n_} = {' \\times '.join(f'{p}^{{{e}}}' for p, e in sp.factorint(n_).items())}$", "Multiply the number of partitions of each exponent.", f"$= {v}$"], 5)

@ch("groups", 5)
def gr_sylow(r):
    p_, q_ = r.choice([(3, 5), (3, 7), (5, 7), (3, 11), (5, 11), (7, 11), (3, 13), (5, 13), (2, 3), (2, 5), (2, 7), (3, 4)])
    n_ = p_ * q_ * r.choice([1, p_]) if p_ != 2 else p_ * q_
    if q_ == 4: return None
    # number of Sylow q-subgroups possibilities that divide n/q^k and are 1 mod q
    qk = q_ ** sp.factorint(n_).get(q_, 0)
    cands = [d for d in sp.divisors(n_ // qk) if d % q_ == 1]
    v = len(cands)
    return Q(f"By Sylow's theorems, how many values are possible for $n_{{{q_}}}$, the number of Sylow ${q_}$-subgroups of a group of order ${n_}$?", str(v), num(v), str(v), [f"$n_{{{q_}}} \\equiv 1 \\pmod{{{q_}}}$ and $n_{{{q_}}}$ divides ${n_ // qk}$.", f"Possibilities: {', '.join(map(str, cands))}.", f"$= {v}$"], 5)

@ch("groups", 1)
def gr_cayley_zn(r):
    n_ = r.randint(5, 20); a, b = r.randint(0, n_ - 1), r.randint(0, n_ - 1)
    k = r.choice(["+", "inv"])
    v = (a + b) % n_ if k == "+" else (-a) % n_
    return Q(f"In $(\\mathbb Z_{{{n_}}}, +)$, find {'$' + str(a) + ' + ' + str(b) + '$' if k == '+' else 'the inverse of $' + str(a) + '$'}.", str(v), num(v), str(v), ["Work modulo $n$.", "The inverse of $a$ is $n - a$ (or $0$).", f"$= {v}$"], 1)

@ch("groups", 4)
def gr_lagrange_index(r):
    n_ = r.choice([12, 24, 30, 36, 48, 60, 72, 120])
    h = r.choice([d for d in sp.divisors(n_) if 1 < d < n_])
    v = n_ // h
    return Q(f"A group of order ${n_}$ has a subgroup of order ${h}$. How many left cosets does it have?", str(v), num(v), str(v), ["Lagrange: cosets partition the group, each of size $\\lvert H\\rvert$.", f"Index $= {n_}/{h}$", f"$= {v}$"], 2)
