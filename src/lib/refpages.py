"""Reference pages: All Definitions, All Equations (formulae), Proof Index, the Formula Book and the Statistical Tables;
plus _Data/explore.json (chapter mind maps built from the Simple Notes)."""
import re
import texfix
from statistics import NormalDist
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, join, cards
from hubs import SUB


def _ref(title, kind, folder_lede):
    return join(fm(["oc-wide", "oc-site"], [f"oc/{kind.lower()}"]), site("Chapters"),
                back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, title]]), subnav(SUB["Chapters"], kind if kind != "Equations" else "Formulae"),
                f"# {title}", lede(folder_lede), dv("reference", {"kind": kind}), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))


def _sheet(title, lede_txt, body, label, about_txt):
    return join(fm(["oc-wide", "oc-site", "oc-datasheet"], ["oc/datasheet"]), site("Look Up"),
                back([["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [None, title]]), subnav(SUB["Look Up"], label),
                f"# {title}", lede(lede_txt), about(about_txt), body, pagefoot([("Look Up", "← Back to Look Up"), ("00 Home", "⌂ Home")]))


def _tab(groups):
    out = []
    for g, rows in groups:
        out.append(f"## {g}\n| Result | Formula | Chapter |\n|---|---|---|\n" + "\n".join(f"| {n} | ${f.replace('|', chr(92) + 'vert ')}$ | [[{c:02d} Equations\\|{c}]] |" for n, f, c in rows))
    return "\n\n".join(out)


FORMULA_BOOK = [
    ("Pure: algebra and functions", [
        ("Quadratic formula", r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}", 3), ("Laws of logarithms", r"\log_a x + \log_a y = \log_a(xy),\ \ k\log_a x = \log_a x^k", 10),
        ("Change of base", r"\log_a x = \frac{\log_b x}{\log_b a}", 10), ("Exponential", r"a^x = e^{x\ln a}", 10)]),
    ("Pure: series", [
        ("Binomial (n a positive integer)", r"(a+b)^n = a^n + \binom n1 a^{n-1}b + \cdots + \binom nr a^{n-r}b^r + \cdots + b^n", 8),
        ("Binomial (general n, |x| < 1)", r"(1+x)^n = 1 + nx + \frac{n(n-1)}{2!}x^2 + \cdots", 15), ("Arithmetic series", r"S_n = \tfrac12 n(a + l) = \tfrac12 n\{2a + (n-1)d\}", 15),
        ("Geometric series", r"S_n = \frac{a(1-r^n)}{1-r},\quad S_\infty = \frac{a}{1-r}\ (|r| < 1)", 15)]),
    ("Pure: trigonometry", [
        ("Sine rule", r"\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}", 9), ("Cosine rule", r"a^2 = b^2 + c^2 - 2bc\cos A", 9), ("Area of a triangle", r"\tfrac12 ab\sin C", 9),
        ("Compound angles", r"\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B", 16), ("", r"\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B", 16),
        ("", r"\tan(A \pm B) = \frac{\tan A \pm \tan B}{1 \mp \tan A\tan B}", 16), ("Small angles", r"\sin\theta \approx \theta,\ \cos\theta \approx 1 - \tfrac12\theta^2,\ \tan\theta \approx \theta", 16),
        ("Arc and sector", r"s = r\theta,\quad A = \tfrac12 r^2\theta", 16)]),
    ("Pure: calculus", [
        ("Differentiation from first principles", r"f'(x) = \lim_{h\to0}\frac{f(x+h) - f(x)}{h}", 11), ("Product rule", r"\frac{d}{dx}(uv) = u\frac{dv}{dx} + v\frac{du}{dx}", 17),
        ("Quotient rule", r"\frac{d}{dx}\left(\frac uv\right) = \frac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2}", 17), ("Chain rule", r"\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx}", 17),
        ("Integration by parts", r"\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx", 18), ("", r"\int \frac{f'(x)}{f(x)}dx = \ln|f(x)| + c", 18),
        ("Derivatives", r"\tan kx \to k\sec^2 kx,\ \sec x \to \sec x\tan x,\ \cot x \to -\csc^2 x,\ \csc x \to -\csc x\cot x", 17)]),
    ("Pure: numerical methods", [
        ("Trapezium rule", r"\int_a^b y\,dx \approx \tfrac12 h\{(y_0 + y_n) + 2(y_1 + \cdots + y_{n-1})\},\ h = \frac{b-a}{n}", 19),
        ("Newton–Raphson", r"x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}", 19)]),
    ("Statistics", [
        ("Probability", r"P(A \cup B) = P(A) + P(B) - P(A \cap B),\quad P(A \mid B) = \frac{P(A\cap B)}{P(B)}", 21),
        ("Binomial", r"P(X = x) = \binom nx p^x(1-p)^{n-x},\ E(X) = np,\ \mathrm{Var}(X) = np(1-p)", 22),
        ("Standard normal", r"Z = \frac{X - \mu}{\sigma} \sim N(0, 1)", 23), ("Sample mean", r"\bar X \sim N\left(\mu, \frac{\sigma^2}{n}\right)", 23),
        ("Variance", r"\sigma^2 = \frac{\sum x^2}{n} - \bar x^2", 20), ("Product moment correlation", r"r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}", 20)]),
    ("Mechanics", [
        ("Constant acceleration", r"v = u + at,\ s = ut + \tfrac12at^2,\ s = \tfrac12(u+v)t,\ v^2 = u^2 + 2as,\ s = vt - \tfrac12at^2", 24),
        ("Newton's second law", r"F = ma", 25), ("Weight", r"W = mg,\ g = 9.8\ \text{m s}^{-2}", 25), ("Friction", r"F \le \mu R", 27), ("Moments", r"M = Fd", 27),
        ("Variable acceleration", r"v = \frac{dr}{dt},\ a = \frac{dv}{dt},\ r = \int v\,dt", 24)]),
    ("Further Maths", [
        ("Summations", r"\sum_{r=1}^n r^2 = \tfrac16 n(n+1)(2n+1),\quad \sum_{r=1}^n r^3 = \tfrac14 n^2(n+1)^2", 30),
        ("Maclaurin series", r"f(x) = f(0) + xf'(0) + \frac{x^2}{2!}f''(0) + \cdots", 32), ("", r"e^x = \sum \frac{x^r}{r!},\ \ln(1+x) = \sum (-1)^{r+1}\frac{x^r}{r},\ \sin x = \sum (-1)^r\frac{x^{2r+1}}{(2r+1)!}", 32),
        ("De Moivre", r"\{r(\cos\theta + i\sin\theta)\}^n = r^n(\cos n\theta + i\sin n\theta)", 28), ("Roots of unity", r"z^n = 1 \Rightarrow z = e^{2\pi ik/n},\ k = 0, \ldots, n-1", 28),
        ("Polar area", r"A = \tfrac12\int_\alpha^\beta r^2\,d\theta", 33), ("Hyperbolic", r"\cosh^2 x - \sinh^2 x = 1,\ \operatorname{arsinh} x = \ln(x + \sqrt{x^2+1})", 34),
        ("Volumes of revolution", r"V = \pi\int y^2\,dx", 35), ("Standard integrals", r"\int\frac{dx}{a^2+x^2} = \frac1a\arctan\frac xa,\ \int\frac{dx}{\sqrt{a^2-x^2}} = \arcsin\frac xa", 35),
        ("Vector product", r"\mathbf a\times\mathbf b = |\mathbf a||\mathbf b|\sin\theta\,\hat{\mathbf n}", 31), ("Line and plane", r"\mathbf r = \mathbf a + \lambda\mathbf d,\quad \mathbf r\cdot\mathbf n = p", 31)]),
    ("University: analysis and algebra", [
        ("Taylor with remainder", r"f(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k + \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}", 40),
        ("Mean value theorem", r"f'(\xi) = \frac{f(b) - f(a)}{b - a}", 40), ("Ratio test", r"\lim\left|\frac{a_{n+1}}{a_n}\right| < 1 \Rightarrow \sum a_n \text{ converges}", 39),
        ("Characteristic polynomial", r"\det(A - \lambda I) = 0", 43), ("Diagonalisation", r"A = PDP^{-1},\ A^n = PD^nP^{-1}", 43), ("Lagrange's theorem", r"|H| \text{ divides } |G|", 46),
        ("Projection", r"\mathrm{proj}_{\mathbf u}\mathbf v = \frac{\langle\mathbf v, \mathbf u\rangle}{\langle\mathbf u, \mathbf u\rangle}\mathbf u", 50), ("Least squares", r"X^TX\hat{\boldsymbol\beta} = X^T\mathbf y", 61)]),
    ("University: vector calculus and complex analysis", [
        ("Divergence theorem", r"\iiint_V \nabla\cdot\mathbf F\,dV = \oiint_S \mathbf F\cdot d\mathbf S", 48), ("Stokes' theorem", r"\iint_S (\nabla\times\mathbf F)\cdot d\mathbf S = \oint_C \mathbf F\cdot d\mathbf r", 48),
        ("Jacobian (polar)", r"dA = r\,dr\,d\theta", 47), ("Cauchy–Riemann", r"u_x = v_y,\ u_y = -v_x", 49), ("Residue theorem", r"\oint_C f\,dz = 2\pi i\sum \mathrm{Res}", 49),
        ("Simple pole", r"\mathrm{Res}_{z=a}f = \lim_{z\to a}(z - a)f(z)", 49), ("Fourier series", r"a_n = \frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx,\ b_n = \frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx", 54)]),
    ("University: probability and statistics", [
        ("Expectation and variance", r"E[aX + b] = aE[X] + b,\ \mathrm{Var}(X) = E[X^2] - E[X]^2", 45), ("Covariance", r"\mathrm{Cov}(X,Y) = E[XY] - E[X]E[Y]", 52),
        ("MGF", r"M_X(t) = E[e^{tX}],\ E[X^k] = M^{(k)}(0)", 52), ("Chebyshev", r"P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}", 52), ("CLT", r"\frac{\bar X - \mu}{\sigma/\sqrt n} \to N(0,1)", 52),
        ("Fisher information", r"I(\theta) = -E\left[\frac{\partial^2 \ell}{\partial\theta^2}\right]", 59), ("Cramér–Rao", r"\mathrm{Var}(\hat\theta) \ge \frac{1}{nI(\theta)}", 59),
        ("Bayes", r"\pi(\theta\mid x) \propto f(x\mid\theta)\,\pi(\theta)", 60), ("Stationary distribution", r"\boldsymbol\pi P = \boldsymbol\pi,\ \sum\pi_i = 1", 62)]),
]


def tables_page():
    N = NormalDist()
    rows = []
    for i in range(0, 31):
        z = i / 10
        rows.append(f"| {z:.1f} | " + " | ".join(f"{N.cdf(z + k / 100):.4f}" for k in range(10)) + " |")
    norm = "| z | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |\n|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(rows)
    crit = "| p (upper tail) | 0.10 | 0.05 | 0.025 | 0.01 | 0.005 | 0.001 |\n|---|---|---|---|---|---|---|\n| z | " + " | ".join(f"{N.inv_cdf(1 - p):.4f}" for p in (0.10, 0.05, 0.025, 0.01, 0.005, 0.001)) + " |"
    return _sheet("Statistical Tables", "The standard normal distribution function Φ(z) and critical values. Use them when you have no statistical calculator.",
                  f"## The normal distribution function Φ(z) = P(Z ≤ z)\nThe column gives the second decimal place of z.\n\n{norm}\n\n## Critical values of the standard normal\n{crit}",
                  "Tables", "Φ(−z) = 1 − Φ(z). Values computed for this site.")


def pages(CHS, S):
    out = {}
    out["02 Definitions/All Definitions.md"] = _ref("All Definitions", "Definitions", "One chapter of definitions at a time. Pick a chapter chip, or search every chapter at once.")
    out["03 Equations/All Equations.md"] = _ref("All Equations", "Equations", "Every formula in the course with what each symbol means and when to use it. Pick a chapter or search them all.")
    rows = []
    for n, C in sorted(CHS.items()):
        if C["derivs"]:
            rows.append(f"## Chapter {n} · {C['title']}\n" + "\n".join(f"- [[{n:02d} Derivations#{d['name']}|{d['name']}]] → {d['goal']}" for d in C["derivs"]))
    out["04 Derivations/Proof Index.md"] = join(fm(["oc-wide", "oc-site"], ["oc/derivations"]), site("Chapters"), back([["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [None, "Proof Index"]]),
                                                subnav(SUB["Chapters"], "Proofs"), "# Proof Index", lede(f"All {S['derivs']} proofs and derivations, chapter by chapter. Practise them in [[Build the Proof]]."),
                                                "\n\n".join(rows), pagefoot([("Chapters", "← Back to Chapters"), ("00 Home", "⌂ Home")]))
    out["05 Formulae/Formula Book.md"] = _sheet("Formula Book", "The formulae you are given in the exam, plus the key results for Further Maths and each university year, with the chapter that teaches each one.",
                                                _tab(FORMULA_BOOK), "Formula Book", "The A-level part follows the kind of formulae booklet OCR gives in its exams; check the official booklet for your exam. Anything not here (for example the standard derivatives of sin, cos, eˣ and ln x) must be learnt.")
    out["05 Formulae/Statistical Tables.md"] = tables_page()
    return out


def explore_json(CHS):
    mind = {}
    strip = lambda s: re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", s).replace("[[", "").replace("]]", "").replace("**", "")
    for n, C in sorted(CHS.items()):
        br, links = [], []
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            if re.match(r"Common mistakes", h):
                continue
            if re.match(r"Links to related", h):
                for m in re.finditer(r"^- \[\[(\d+) Simple Notes\|[^·]*· ([^\]]+)\]\]:\s*(.+)$", body, flags=re.M):
                    links.append({"n": int(m.group(1)), "t": m.group(2).strip(), "why": m.group(3).strip()})
                continue
            pts = [strip(re.sub(r"^- ", "", x)).strip() for x in body.split("\n") if x.startswith("- ")]
            leaves = [m.group(1) for m in re.finditer(r"\[\[[^|\]]*\|([^\]]+)\]\]", body)][:3] or [texfix.trunc(p, 30) for p in pts[:2]]
            t = re.sub(r"\s*\(\d+\.\d+\)\s*$", "", h)
            br.append({"t": t, "h": h, "leaves": leaves, "pts": pts})
        mind[str(n)] = {"title": C["title"], "page": f"{n:02d} Simple Notes", "branches": br, "links": links}
    return {"mind": mind, "motd": [], "timeline": []}
