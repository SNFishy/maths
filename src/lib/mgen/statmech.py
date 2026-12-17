"""A-level Statistics (20-23) and Mechanics (24-27) generators."""
import math
import sympy as sp
from scipy import stats as SS
from .core import *

G_ = 9.8


def g4(v):
    return f"{v:.4f}"


# ================================================================== 20 Sampling and data
@gen(20, "Mean and standard deviation from summary statistics")
def g_summary_sd(r):
    n0 = r.randint(8, 40)
    data = [r.randint(5, 60) for _ in range(n0)]
    Sx, Sxx = sum(data), sum(d * d for d in data)
    mean = Sx / n0
    var = Sxx / n0 - mean ** 2
    kind = r.choice(["mean", "sd"])
    if kind == "mean":
        return Q(f"For ${n0}$ values, $\\sum x = {Sx}$ and $\\sum x^2 = {Sxx}$. Find the mean.", fmt(mean, 4), num(mean), fmt(mean, 4), [f"$\\bar x = \\dfrac{{{Sx}}}{{{n0}}} = {fmt(mean, 4)}$"], marks=1)
    sd = math.sqrt(var)
    return Q(f"For ${n0}$ values, $\\sum x = {Sx}$ and $\\sum x^2 = {Sxx}$. Find the standard deviation (divisor $n$), to 3 s.f.", fmt(sd), num(sd), fmt(sd),
             [f"$\\bar x = {fmt(mean, 5)}$", f"$\\sigma^2 = \\dfrac{{{Sxx}}}{{{n0}}} - {fmt(mean, 5)}^2 = {fmt(var, 5)}$", f"$\\sigma = {fmt(sd)}$"], marks=3)


@gen(20, "Median and quartiles")
def g_median(r):
    data = sorted(r.randint(1, 60) for _ in range(r.choice([7, 9, 11, 13, 15])))
    med = data[len(data) // 2]
    kind = r.choice(["median", "iqr"])
    if kind == "median":
        return Q(f"Find the median of: {', '.join(map(str, r.sample(data, len(data))))}.", str(med), num(med), str(med), ["Order the data.", f"Middle value: {med}"], marks=1)
    h_ = len(data) // 2
    lo, hi = data[:h_], data[h_ + 1:]
    q1 = (lo[len(lo) // 2] + lo[(len(lo) - 1) // 2]) / 2
    q3 = (hi[len(hi) // 2] + hi[(len(hi) - 1) // 2]) / 2
    return Q(f"Find the interquartile range of: {', '.join(map(str, data))}. (Use the medians of the lower and upper halves.)", fmt(q3 - q1, 4), num(q3 - q1), fmt(q3 - q1, 4),
             [f"$Q_1 = {fmt(q1, 4)}$, $Q_3 = {fmt(q3, 4)}$", f"IQR $= {fmt(q3 - q1, 4)}$"], marks=2)


@gen(20, "Outliers")
def g_outlier_fence(r):
    q1, q3 = r.randint(10, 40), 0
    q3 = q1 + r.randint(4, 20)
    kind = r.choice(["upper", "lower"])
    iqr = q3 - q1
    v_ = q3 + 1.5 * iqr if kind == "upper" else q1 - 1.5 * iqr
    return Q(f"A data set has $Q_1 = {q1}$ and $Q_3 = {q3}$. Using the rule '1.5 × IQR beyond the quartiles', find the {kind} limit for outliers.", fmt(v_, 4), num(v_), fmt(v_, 4),
             [f"IQR $= {iqr}$", f"${'Q_3 + 1.5' if kind == 'upper' else 'Q_1 - 1.5'}\\times {iqr} = {fmt(v_, 4)}$"], marks=2)


@gen(20, "Linear coding")
def g_coding(r):
    a_, b_ = r.randint(-50, 50), r.choice([2, 5, 10, 0.1])
    my, sy = r.randint(-10, 10), r.randint(1, 9)
    kind = r.choice(["mean", "sd"])
    v_ = a_ + b_ * my if kind == "mean" else b_ * sy
    return Q(f"Data are coded with $y = \\dfrac{{x {sgn(-a_)}}}{{{fmt(b_)}}}$. The coded data have mean ${my}$ and standard deviation ${sy}$. Find the {'mean' if kind == 'mean' else 'standard deviation'} of $x$.", fmt(v_, 4), num(v_), fmt(v_, 4),
             [f"$x = {fmt(b_)}y {sgn(a_)}$", "Adding a constant changes the mean but not the spread; multiplying scales both." if kind == "sd" else "Apply the same change to the mean.", f"$= {fmt(v_, 4)}$"], marks=2)


@gen(20, "Interpolation from grouped data")
def g_interpolate(r):
    w_ = r.choice([5, 10, 20])
    starts = list(range(0, 6 * w_, w_))
    freqs = [r.randint(2, 20) for _ in starts]
    N = sum(freqs)
    target = N / 2
    cum = 0
    for st, fq in zip(starts, freqs):
        if cum + fq >= target:
            med = st + (target - cum) / fq * w_
            break
        cum += fq
    table = ", ".join(f"{st}–{st + w_}: {fq}" for st, fq in zip(starts, freqs))
    return Q(f"Grouped data (class: frequency) — {table}. Estimate the median by linear interpolation, to 3 s.f.", fmt(med), num(med, tol=0.002), fmt(med),
             [f"$n = {N}$, median position ${fmt(target, 4)}$", f"Median class starts at ${st}$ with cumulative frequency before it ${cum}$", f"$= {st} + \\dfrac{{{fmt(target - cum, 4)}}}{{{fq}}}\\times {w_} = {fmt(med)}$"], marks=3)


@gen(20, "Product moment correlation")
def g_pmcc_interp(r):
    rv = r.choice([0.95, 0.82, 0.41, 0.05, -0.12, -0.67, -0.91])
    word = "strong positive" if rv > 0.7 else "weak positive" if rv > 0.3 else "no" if abs(rv) <= 0.3 else "weak negative" if rv > -0.7 else "strong negative"
    it = mcq(f"The product moment correlation coefficient between two variables is ${rv}$. Which description fits best?", f"{word} linear correlation".capitalize(),
             [f"{w_} linear correlation".capitalize() for w_ in ["strong positive", "weak positive", "no", "weak negative", "strong negative"] if w_ != word],
             "Close to ±1 is strong; close to 0 is little or no linear correlation.", r)
    it["kind"] = "mcq"
    return it


# ================================================================== 21 Probability
@gen(21, "Venn diagrams and the addition rule")
def g_addition(r):
    pa, pb = r.choice([0.3, 0.4, 0.5, 0.6, 0.45, 0.35]), r.choice([0.2, 0.3, 0.5, 0.25, 0.55])
    pab = round(r.uniform(0.05, min(pa, pb) - 0.02), 2)
    v_ = pa + pb - pab
    return Q(f"$P(A) = {pa}$, $P(B) = {pb}$ and $P(A \\cap B) = {pab}$. Find $P(A \\cup B)$.", fmt(v_, 4), num(v_), fmt(v_, 4), [f"$P(A\\cup B) = P(A) + P(B) - P(A\\cap B)$", f"$= {fmt(v_, 4)}$"], marks=2)


@gen(21, "Independent events")
def g_independent(r):
    pa, pb = r.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.7]), r.choice([0.1, 0.25, 0.4, 0.5, 0.8])
    kind = r.choice(["both", "neither", "exactly one"])
    v_ = {"both": pa * pb, "neither": (1 - pa) * (1 - pb), "exactly one": pa * (1 - pb) + (1 - pa) * pb}[kind]
    return Q(f"$A$ and $B$ are independent with $P(A) = {pa}$ and $P(B) = {pb}$. Find the probability that {kind} of $A$ and $B$ occur{'s' if kind == 'exactly one' else ''}.", fmt(v_, 4), num(v_), fmt(v_, 4),
             [{"both": "$P(A)P(B)$", "neither": "$P(A')P(B')$", "exactly one": "$P(A)P(B') + P(A')P(B)$"}[kind], f"$= {fmt(v_, 4)}$"], marks=2)


@gen(21, "Conditional probability")
def g_conditional(r):
    pa, pb_a, pb_na = r.choice([0.2, 0.3, 0.4, 0.6]), r.choice([0.1, 0.5, 0.7, 0.9]), r.choice([0.2, 0.3, 0.6])
    pb = pa * pb_a + (1 - pa) * pb_na
    v_ = pa * pb_a / pb
    return Q(f"$P(A) = {pa}$, $P(B \\mid A) = {pb_a}$ and $P(B \\mid A') = {pb_na}$. Find $P(A \\mid B)$ to 3 s.f.", fmt(v_), num(v_), fmt(v_),
             [f"$P(B) = {pa}({pb_a}) + {fmt(1 - pa)}({pb_na}) = {fmt(pb, 4)}$", f"$P(A\\mid B) = \\dfrac{{{fmt(pa * pb_a, 4)}}}{{{fmt(pb, 4)}}} = {fmt(v_)}$"], marks=3)


@gen(21, "Selections without replacement")
def g_without_repl(r):
    R0, B0 = r.randint(2, 9), r.randint(2, 9)
    N = R0 + B0
    kind = r.choice(["both red", "one of each", "both blue"])
    v_ = {"both red": sp.Rational(R0 * (R0 - 1), N * (N - 1)), "both blue": sp.Rational(B0 * (B0 - 1), N * (N - 1)), "one of each": sp.Rational(2 * R0 * B0, N * (N - 1))}[kind]
    return Q(f"A bag holds ${R0}$ red and ${B0}$ blue counters. Two are taken without replacement. Find the probability of getting {kind}.", L(v_), exact_num(v_), C(v_),
             [{"both red": f"$\\dfrac{{{R0}}}{{{N}}}\\times\\dfrac{{{R0 - 1}}}{{{N - 1}}}$", "both blue": f"$\\dfrac{{{B0}}}{{{N}}}\\times\\dfrac{{{B0 - 1}}}{{{N - 1}}}$",
               "one of each": f"$2\\times\\dfrac{{{R0}}}{{{N}}}\\times\\dfrac{{{B0}}}{{{N - 1}}}$"}[kind], f"$= {L(v_)}$"], marks=2)


@gen(21, "Two-way tables")
def g_twoway(r):
    a_, b_, c_, d_ = [r.randint(5, 40) for _ in range(4)]
    tot = a_ + b_ + c_ + d_
    v_ = sp.Rational(a_, a_ + c_)
    return Q(f"Of {tot} students, {a_} are left-handed and study maths, {b_} are left-handed and do not, {c_} are right-handed and study maths, and {d_} are right-handed and do not. A maths student is chosen at random. Find the probability that they are left-handed.",
             L(v_), exact_num(v_), C(v_), [f"Maths students: ${a_ + c_}$", f"$\\dfrac{{{a_}}}{{{a_ + c_}}} = {L(v_)}$"], marks=2)


# ================================================================== 22 Binomial distribution and hypothesis testing
@gen(22, "Binomial probabilities")
def g_binom_pmf(r):
    n0, p0 = r.randint(5, 25), r.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.35, 0.15])
    k0 = r.randint(0, min(n0, int(n0 * p0) + 4))
    kind = r.choice(["eq", "le", "ge"])
    if kind == "eq":
        v_, s_ = SS.binom.pmf(k0, n0, p0), f"P(X = {k0})"
    elif kind == "le":
        v_, s_ = SS.binom.cdf(k0, n0, p0), f"P(X \\le {k0})"
    else:
        v_, s_ = 1 - SS.binom.cdf(k0 - 1, n0, p0), f"P(X \\ge {k0})"
    return Q(f"$X \\sim B({n0}, {p0})$. Find ${s_}$, to 4 decimal places.", g4(v_), num(v_, dpl=4, tol=0.0003 / max(v_, 1e-9)), g4(v_),
             [{"eq": f"$\\dbinom{{{n0}}}{{{k0}}}({p0})^{{{k0}}}({fmt(1 - p0)})^{{{n0 - k0}}}$", "le": "Cumulative binomial (calculator).", "ge": f"$1 - P(X \\le {k0 - 1})$"}[kind], f"$= {g4(v_)}$"], marks=2)


@gen(22, "Mean and variance of a binomial")
def g_binom_mean(r):
    n0, p0 = r.randint(10, 200), r.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.05])
    kind = r.choice(["mean", "var"])
    v_ = n0 * p0 if kind == "mean" else n0 * p0 * (1 - p0)
    return Q(f"$X \\sim B({n0}, {p0})$. Find {'E(X)' if kind == 'mean' else 'Var(X)'}.", fmt(v_, 5), num(v_), fmt(v_, 5), [f"{'$np$' if kind == 'mean' else '$np(1-p)$'} $= {fmt(v_, 5)}$"], marks=1)


@gen(22, "Critical regions")
def g_critical_region(r):
    n0, p0 = r.choice([10, 12, 15, 20, 25, 30]), r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
    alpha = r.choice([0.05, 0.1, 0.01])
    tail = r.choice(["lower", "upper"])
    if tail == "lower":
        c_ = max(k0 for k0 in range(-1, n0 + 1) if k0 < 0 or SS.binom.cdf(k0, n0, p0) <= alpha)
        if c_ < 0:
            return None
        e, ans, sz = f"x <= {c_}", f"X \\le {c_}", SS.binom.cdf(c_, n0, p0)
    else:
        c_ = min(k0 for k0 in range(0, n0 + 2) if k0 > n0 or 1 - SS.binom.cdf(k0 - 1, n0, p0) <= alpha)
        if c_ > n0:
            return None
        e, ans, sz = f"x >= {c_}", f"X \\ge {c_}", 1 - SS.binom.cdf(c_ - 1, n0, p0)
    return Q(f"$X \\sim B({n0}, p)$. Find the critical region for a test of $H_0: p = {p0}$ against $H_1: p {'<' if tail == 'lower' else '>'} {p0}$ at the ${int(alpha * 100)}\\%$ level. (Type it using x, e.g. x <= 3.)",
             ans, {"t": "ineq", "e": e, "pts": [c_, c_ + 0.5, c_ - 0.5], "v": "x"}, e,
             [f"Under $H_0$, $X \\sim B({n0}, {p0})$", f"${'P(X \\le ' + str(c_) + ')' if tail == 'lower' else 'P(X \\ge ' + str(c_) + ')'} = {g4(sz)} \\le {alpha}$, and the next value exceeds it", f"Critical region ${ans}$"], marks=3)


@gen(22, "Binomial hypothesis test")
def g_binom_test(r):
    n0, p0 = r.choice([10, 15, 20, 25]), r.choice([0.2, 0.3, 0.4, 0.5])
    tail = r.choice(["lower", "upper"])
    obs = r.randint(0, int(n0 * p0)) if tail == "lower" else r.randint(int(n0 * p0) + 1, n0)
    pv = SS.binom.cdf(obs, n0, p0) if tail == "lower" else 1 - SS.binom.cdf(obs - 1, n0, p0)
    alpha = 0.05
    res = "reject" if pv < alpha else "do not reject"
    return Q(f"A test of $H_0: p = {p0}$ against $H_1: p {'<' if tail == 'lower' else '>'} {p0}$ uses $n = {n0}$ trials and $5\\%$ significance. ${obs}$ successes are seen. Find the $p$-value to 4 d.p.", g4(pv), num(pv, dpl=4, tol=0.0003 / max(pv, 1e-9)), g4(pv),
             [f"$P(X {'\\le' if tail == 'lower' else '\\ge'} {obs}) = {g4(pv)}$", f"{'$< 0.05$: reject $H_0$' if pv < alpha else '$> 0.05$: do not reject $H_0$'}", "State the conclusion in context."], marks=3)


# ================================================================== 23 Normal distribution
@gen(23, "Normal probabilities")
def g_normal_prob(r):
    mu, sd = r.randint(10, 200), r.randint(2, 30)
    a0 = mu + r.choice([-2, -1.5, -1, -0.5, 0.3, 0.8, 1.2, 2]) * sd
    kind = r.choice(["<", ">", "between"])
    if kind == "<":
        v_, s_ = SS.norm.cdf(a0, mu, sd), f"P(X < {fmt(a0, 5)})"
    elif kind == ">":
        v_, s_ = 1 - SS.norm.cdf(a0, mu, sd), f"P(X > {fmt(a0, 5)})"
    else:
        b0 = a0 + r.choice([0.5, 1, 1.5]) * sd
        v_, s_ = SS.norm.cdf(b0, mu, sd) - SS.norm.cdf(a0, mu, sd), f"P({fmt(a0, 5)} < X < {fmt(b0, 5)})"
    return Q(f"$X \\sim N({mu}, {sd}^2)$. Find ${s_}$ to 4 d.p.", g4(v_), num(v_, dpl=4, tol=0.0003 / max(v_, 1e-9)), g4(v_), [f"Standardise: $z = \\dfrac{{x - {mu}}}{{{sd}}}$", f"$= {g4(v_)}$"], marks=2)


@gen(23, "Inverse normal")
def g_inv_normal(r):
    mu, sd = r.randint(10, 200), r.randint(2, 30)
    pr = r.choice([0.05, 0.1, 0.2, 0.25, 0.75, 0.8, 0.9, 0.95, 0.975, 0.01])
    a0 = SS.norm.ppf(pr, mu, sd)
    return Q(f"$X \\sim N({mu}, {sd}^2)$. Find $a$ such that $P(X < a) = {pr}$. Give 3 s.f.", fmt(a0), num(a0), fmt(a0), [f"$z = \\Phi^{{-1}}({pr}) = {SS.norm.ppf(pr):.4f}$", f"$a = {mu} + {SS.norm.ppf(pr):.4f}\\times{sd} = {fmt(a0)}$"], marks=2)


@gen(23, "Finding an unknown mean or standard deviation")
def g_find_sigma(r):
    mu = r.randint(20, 100)
    a0 = mu + r.randint(3, 25)
    pr = r.choice([0.05, 0.1, 0.2, 0.025, 0.15])
    z = SS.norm.ppf(1 - pr)
    sd = (a0 - mu) / z
    return Q(f"$X \\sim N({mu}, \\sigma^2)$ and $P(X > {a0}) = {pr}$. Find $\\sigma$ to 3 s.f.", fmt(sd), num(sd), fmt(sd),
             [f"$\\dfrac{{{a0} - {mu}}}{{\\sigma}} = \\Phi^{{-1}}({fmt(1 - pr, 4)}) = {z:.4f}$", f"$\\sigma = {fmt(sd)}$"], marks=3)


@gen(23, "Normal approximation to the binomial")
def g_normal_approx(r):
    n0, p0 = r.choice([50, 80, 100, 120, 200]), r.choice([0.3, 0.4, 0.5, 0.6])
    mu, sd = n0 * p0, math.sqrt(n0 * p0 * (1 - p0))
    k0 = int(mu + r.choice([-1.5, -1, -0.5, 0.5, 1, 1.5]) * sd)
    v_ = SS.norm.cdf(k0 + 0.5, mu, sd)
    return Q(f"$X \\sim B({n0}, {p0})$. Use a normal approximation with a continuity correction to estimate $P(X \\le {k0})$, to 3 s.f.", fmt(v_), num(v_, tol=0.003), fmt(v_),
             [f"$Y \\sim N({fmt(mu, 4)}, {fmt(sd * sd, 4)})$", f"$P(Y < {k0}.5)$", f"$= {fmt(v_)}$"], marks=3)


@gen(23, "Test for the mean of a normal distribution")
def g_z_test(r):
    mu0, sd, n0 = r.randint(20, 80), r.randint(3, 15), r.choice([16, 25, 36, 40, 50, 64])
    xbar = mu0 + r.choice([-1, 1]) * r.uniform(0.3, 1.4) * sd / math.sqrt(n0) * 2
    z = (xbar - mu0) / (sd / math.sqrt(n0))
    return Q(f"$H_0: \\mu = {mu0}$, $\\sigma = {sd}$. A sample of ${n0}$ has mean ${xbar:.2f}$. Find the test statistic $z$ to 3 s.f.", fmt(z), num(z, tol=0.003), fmt(z),
             [f"$\\bar X \\sim N\\left({mu0}, \\dfrac{{{sd}^2}}{{{n0}}}\\right)$", f"$z = \\dfrac{{{xbar:.2f} - {mu0}}}{{{sd}/\\sqrt{{{n0}}}}} = {fmt(z)}$"], marks=3)


# ================================================================== 24 Kinematics
@gen(24, "Constant acceleration (suvat)")
def g_suvat(r):
    u0, a0, t0 = r.randint(0, 20), r.choice([0.5, 1, 1.5, 2, 2.5, 3, -2, -1.5, 4]), r.randint(2, 12)
    vv = u0 + a0 * t0
    s0 = u0 * t0 + 0.5 * a0 * t0 * t0
    kind = r.choice(["v", "s", "a", "s2"])
    if kind == "v":
        return Q(f"A particle has initial speed ${u0}$ m s⁻¹ and constant acceleration ${a0}$ m s⁻². Find its speed after ${t0}$ s.", fmt(vv, 4), num(vv), fmt(vv, 4), [f"$v = u + at = {u0} + {a0}({t0})$", f"$= {fmt(vv, 4)}$ m s⁻¹"], marks=2)
    if kind == "s":
        return Q(f"A particle has initial speed ${u0}$ m s⁻¹ and constant acceleration ${a0}$ m s⁻². Find its displacement after ${t0}$ s.", fmt(s0, 4), num(s0), fmt(s0, 4), [f"$s = ut + \\tfrac12at^2$", f"$= {fmt(s0, 4)}$ m"], marks=2)
    if kind == "a":
        return Q(f"A car accelerates uniformly from ${u0}$ m s⁻¹ to ${fmt(vv, 4)}$ m s⁻¹ in ${t0}$ s. Find its acceleration.", fmt(a0, 4), num(a0), fmt(a0, 4), [f"$a = \\dfrac{{v - u}}{{t}} = {fmt(a0, 4)}$ m s⁻²"], marks=2)
    if vv * vv - u0 * u0 == 0:
        return None
    return Q(f"A particle accelerates uniformly at ${a0}$ m s⁻² from ${u0}$ m s⁻¹ to ${fmt(vv, 4)}$ m s⁻¹. Find the distance travelled.", fmt(s0, 4), num(s0), fmt(s0, 4),
             ["$v^2 = u^2 + 2as$", f"$s = \\dfrac{{{fmt(vv, 4)}^2 - {u0}^2}}{{2({a0})}} = {fmt(s0, 4)}$ m"], marks=2)


@gen(24, "Free fall")
def g_freefall(r):
    hgt = r.choice([5, 10, 20, 30, 45, 60, 80])
    u0 = r.choice([0, 0, 2, 5, 10])
    vv = math.sqrt(u0 * u0 + 2 * G_ * hgt)
    return Q(f"A stone is thrown vertically downwards at ${u0}$ m s⁻¹ from a height of ${hgt}$ m. Find its speed when it hits the ground ($g = 9.8$ m s⁻²).", fmt(vv), num(vv), fmt(vv),
             ["$v^2 = u^2 + 2gs$", f"$v = \\sqrt{{{u0}^2 + 2(9.8)({hgt})}} = {fmt(vv)}$ m s⁻¹"], marks=2)


@gen(24, "Variable acceleration")
def g_var_accel(r):
    a_, b_, c_ = r.randint(1, 4), r.randint(-6, 6), r.randint(-5, 5)
    s_t = a_ * t ** 3 + b_ * t ** 2 + c_ * t
    T0 = r.randint(1, 5)
    kind = r.choice(["v", "a"])
    if kind == "v":
        v_ = sp.diff(s_t, t).subs(t, T0)
        return Q(f"A particle's displacement is $s = {L(s_t)}$ m at time $t$ s. Find its velocity when $t = {T0}$.", str(v_), num(v_), str(v_), [f"$v = \\dfrac{{ds}}{{dt}} = {L(sp.diff(s_t, t))}$", f"$= {v_}$ m s⁻¹"], marks=2)
    a0 = sp.diff(s_t, t, 2).subs(t, T0)
    return Q(f"A particle's displacement is $s = {L(s_t)}$ m. Find its acceleration when $t = {T0}$ s.", str(a0), num(a0), str(a0), [f"$a = \\dfrac{{d^2s}}{{dt^2}} = {L(sp.diff(s_t, t, 2))}$", f"$= {a0}$ m s⁻²"], marks=2)


@gen(24, "Displacement from velocity")
def g_disp_from_v(r):
    vt = sp.expand(r.randint(1, 3) * t ** 2 + r.randint(-4, 6) * t + r.randint(0, 6))
    T0 = r.randint(1, 5)
    s_ = sp.integrate(vt, (t, 0, T0))
    return Q(f"A particle moves with velocity $v = {L(vt)}$ m s⁻¹. Find its displacement from $t = 0$ to $t = {T0}$.", L(s_), exact_num(s_), C(s_), [f"$s = \\displaystyle\\int_0^{{{T0}}} ({L(vt)})\\,dt$", f"$= {L(s_)}$ m"], marks=3)


@gen(24, "Velocity-time graphs")
def g_vt_area(r):
    t1, t2, t3, V = r.randint(2, 8), r.randint(5, 20), r.randint(2, 10), r.randint(4, 30)
    d_ = 0.5 * t1 * V + t2 * V + 0.5 * t3 * V
    return Q(f"A train accelerates uniformly from rest to ${V}$ m s⁻¹ in ${t1}$ s, travels at that speed for ${t2}$ s, then decelerates uniformly to rest in ${t3}$ s. Find the total distance.", fmt(d_, 5), num(d_), fmt(d_, 5),
             ["Distance = area under the velocity–time graph (a trapezium).", f"$\\tfrac12({t1})({V}) + {t2}({V}) + \\tfrac12({t3})({V}) = {fmt(d_, 5)}$ m"], marks=2)


# ================================================================== 25 Forces and Newton's laws
@gen(25, "Newton's second law")
def g_f_ma(r):
    m0, a0 = r.randint(2, 50), r.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
    res = r.randint(0, 40)
    F = m0 * a0 + res
    return Q(f"A box of mass ${m0}$ kg is pulled along a horizontal floor by a horizontal force of ${fmt(F, 4)}$ N against a resistance of ${res}$ N. Find its acceleration.", fmt(a0, 4), num(a0), fmt(a0, 4),
             [f"$F - R = ma$: ${fmt(F, 4)} - {res} = {m0}a$", f"$a = {fmt(a0, 4)}$ m s⁻²"], marks=2)


@gen(25, "Lifts and tension")
def g_lift(r):
    m0, a0 = r.randint(40, 900), r.choice([0.5, 1, 1.5, 2, -0.5, -1])
    T = m0 * (G_ + a0)
    return Q(f"A lift of mass ${m0}$ kg accelerates {'upwards' if a0 > 0 else 'downwards'} at ${abs(a0)}$ m s⁻². Find the tension in the cable ($g = 9.8$).", fmt(T, 4), num(T), fmt(T, 4),
             [f"$T - {m0}g = {m0}({a0})$", f"$T = {fmt(T, 4)}$ N"], marks=2)


@gen(25, "Connected particles over a pulley")
def g_pulley(r):
    m1, m2 = r.sample(range(2, 15), 2)
    a0 = (max(m1, m2) - min(m1, m2)) * G_ / (m1 + m2)
    T = 2 * m1 * m2 * G_ / (m1 + m2)
    kind = r.choice(["a", "T"])
    v_ = a0 if kind == "a" else T
    return Q(f"Particles of mass ${m1}$ kg and ${m2}$ kg hang on either side of a smooth pulley and are released from rest. Find the {'acceleration' if kind == 'a' else 'tension in the string'} ($g = 9.8$), to 3 s.f.", fmt(v_), num(v_), fmt(v_),
             [f"Heavier: ${max(m1, m2)}g - T = {max(m1, m2)}a$; lighter: $T - {min(m1, m2)}g = {min(m1, m2)}a$", f"$a = \\dfrac{{{abs(m1 - m2)}g}}{{{m1 + m2}}} = {fmt(a0)}$", f"$T = {fmt(T)}$ N"], marks=4)


@gen(25, "Resolving forces")
def g_resolve(r):
    F, ang = r.randint(5, 60), r.choice([20, 25, 30, 35, 40, 45, 50, 60])
    kind = r.choice(["h", "v"])
    v_ = F * (math.cos(math.radians(ang)) if kind == "h" else math.sin(math.radians(ang)))
    return Q(f"A force of ${F}$ N acts at ${ang}°$ above the horizontal. Find its {'horizontal' if kind == 'h' else 'vertical'} component (3 s.f.).", fmt(v_), num(v_), fmt(v_),
             [f"${F}\\{'cos' if kind == 'h' else 'sin'} {ang}° = {fmt(v_)}$ N"], marks=1)


@gen(25, "Equilibrium")
def g_equilibrium(r):
    W, a1 = r.randint(10, 100), r.choice([30, 40, 45, 50, 60])
    # particle hanging from two strings symmetric at angle a1 to vertical
    T = W / (2 * math.cos(math.radians(a1)))
    return Q(f"A weight of ${W}$ N hangs from two strings, each making ${a1}°$ with the vertical. Find the tension in each string (3 s.f.).", fmt(T), num(T), fmt(T),
             [f"Resolve vertically: $2T\\cos {a1}° = {W}$", f"$T = {fmt(T)}$ N"], marks=2)


# ================================================================== 26 Projectiles
@gen(26, "Range and time of flight")
def g_projectile(r):
    U, ang = r.randint(8, 40), r.choice([15, 20, 30, 35, 40, 45, 50, 60, 70])
    T = 2 * U * math.sin(math.radians(ang)) / G_
    R = U * math.cos(math.radians(ang)) * T
    H = (U * math.sin(math.radians(ang))) ** 2 / (2 * G_)
    kind = r.choice(["T", "R", "H"])
    v_ = {"T": T, "R": R, "H": H}[kind]
    lab = {"T": "time of flight", "R": "range on horizontal ground", "H": "greatest height"}[kind]
    return Q(f"A ball is projected from ground level at ${U}$ m s⁻¹ at ${ang}°$ above the horizontal. Find the {lab} ($g = 9.8$), to 3 s.f.", fmt(v_), num(v_), fmt(v_),
             [f"Components: $u_x = {U}\\cos {ang}° = {fmt(U * math.cos(math.radians(ang)), 4)}$, $u_y = {U}\\sin {ang}° = {fmt(U * math.sin(math.radians(ang)), 4)}$",
              {"T": "$y = 0$: $t = \\dfrac{2u_y}{g}$", "R": "$R = u_x \\times T$", "H": "$v_y = 0$: $H = \\dfrac{u_y^2}{2g}$"}[kind], f"$= {fmt(v_)}$"], marks=3)


@gen(26, "Projectile from a height")
def g_proj_cliff(r):
    U, hgt = r.randint(5, 25), r.choice([10, 20, 30, 45, 60, 80])
    T = math.sqrt(2 * hgt / G_)
    d_ = U * T
    return Q(f"A stone is thrown horizontally at ${U}$ m s⁻¹ from a cliff ${hgt}$ m high. How far from the foot of the cliff does it land ($g = 9.8$)? Give 3 s.f.", fmt(d_), num(d_), fmt(d_),
             [f"Vertically: ${hgt} = \\tfrac12(9.8)t^2$, $t = {fmt(T, 4)}$ s", f"Horizontally: $x = {U}\\times{fmt(T, 4)} = {fmt(d_)}$ m"], marks=3)


@gen(26, "Velocity of a projectile")
def g_proj_speed(r):
    U, ang, T0 = r.randint(10, 30), r.choice([30, 40, 45, 60]), r.choice([0.5, 1, 1.5, 2])
    vx, vy = U * math.cos(math.radians(ang)), U * math.sin(math.radians(ang)) - G_ * T0
    sp_ = math.hypot(vx, vy)
    return Q(f"A projectile is launched at ${U}$ m s⁻¹ at ${ang}°$ above the horizontal. Find its speed after ${T0}$ s ($g = 9.8$), to 3 s.f.", fmt(sp_), num(sp_), fmt(sp_),
             [f"$v_x = {fmt(vx, 4)}$, $v_y = {fmt(U * math.sin(math.radians(ang)), 4)} - 9.8({T0}) = {fmt(vy, 4)}$", f"speed $= \\sqrt{{v_x^2 + v_y^2}} = {fmt(sp_)}$ m s⁻¹"], marks=3)


# ================================================================== 27 Moments and friction
@gen(27, "Moments on a beam")
def g_moments(r):
    Lb = r.choice([4, 5, 6, 8, 10])
    W = r.randint(20, 200)
    m_ = r.randint(10, 100)
    pos = r.randint(1, Lb - 1)
    # uniform beam on two supports at the ends; mass m at distance pos from left; find reaction at right
    RB = (W * Lb / 2 + m_ * pos) / Lb
    return Q(f"A uniform beam of length ${Lb}$ m and weight ${W}$ N rests on supports at its ends $A$ and $B$. A load of ${m_}$ N sits ${pos}$ m from $A$. Find the reaction at $B$.", fmt(RB, 4), num(RB), fmt(RB, 4),
             [f"Moments about $A$: $R_B({Lb}) = {W}({fmt(Lb / 2)}) + {m_}({pos})$", f"$R_B = {fmt(RB, 4)}$ N"], marks=3)


@gen(27, "Friction on a horizontal plane")
def g_friction(r):
    m0, mu = r.randint(2, 30), r.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
    P = round(m0 * G_ * mu + r.randint(2, 30), 1)
    a0 = (P - mu * m0 * G_) / m0
    return Q(f"A ${m0}$ kg block is pulled across rough horizontal ground ($\\mu = {mu}$) by a horizontal force of ${P}$ N. Find its acceleration ($g = 9.8$), to 3 s.f.", fmt(a0), num(a0), fmt(a0),
             [f"$R = {m0}g = {fmt(m0 * G_, 4)}$ N, $F = \\mu R = {fmt(mu * m0 * G_, 4)}$ N", f"$a = \\dfrac{{{P} - {fmt(mu * m0 * G_, 4)}}}{{{m0}}} = {fmt(a0)}$ m s⁻²"], marks=3)


@gen(27, "Inclined planes")
def g_incline(r):
    ang, mu = r.choice([10, 15, 20, 25, 30, 35, 40]), r.choice([0, 0.1, 0.2, 0.3])
    a0 = G_ * (math.sin(math.radians(ang)) - mu * math.cos(math.radians(ang)))
    if a0 <= 0:
        return None
    return Q(f"A particle slides down a {'smooth' if mu == 0 else 'rough'} slope inclined at ${ang}°$ to the horizontal{'' if mu == 0 else f' with $\\mu = {mu}$'}. Find its acceleration ($g = 9.8$), to 3 s.f.", fmt(a0), num(a0), fmt(a0),
             [f"Down the slope: $mg\\sin {ang}°{' - \\mu mg\\cos ' + str(ang) + '°' if mu else ''} = ma$", f"$a = {fmt(a0)}$ m s⁻²"], marks=3)


@gen(27, "Limiting equilibrium")
def g_limiting(r):
    ang = r.choice([15, 20, 25, 30, 35])
    mu = math.tan(math.radians(ang))
    return Q(f"A block is on the point of slipping down a rough slope inclined at ${ang}°$. Find the coefficient of friction (3 s.f.).", fmt(mu), num(mu), fmt(mu),
             [f"$mg\\sin\\theta = \\mu mg\\cos\\theta$", f"$\\mu = \\tan {ang}° = {fmt(mu)}$"], marks=2)


@gen(27, "Centre of mass of point masses")
def g_com(r):
    ms = [r.randint(1, 9) for _ in range(3)]
    xs = [r.randint(-5, 10) for _ in range(3)]
    xb = sp.Rational(sum(m0 * x0 for m0, x0 in zip(ms, xs)), sum(ms))
    pts = ", ".join(f"{m0} kg at $x = {x0}$" for m0, x0 in zip(ms, xs))
    return Q(f"Find the centre of mass of: {pts}.", L(xb), exact_num(xb), C(xb), [f"$\\bar x = \\dfrac{{\\sum mx}}{{\\sum m}} = \\dfrac{{{sum(m0 * x0 for m0, x0 in zip(ms, xs))}}}{{{sum(ms)}}}$", f"$= {L(xb)}$"], marks=2)
