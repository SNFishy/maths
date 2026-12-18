"""Question pools for the generic trainer engine: _Data/tr/<id>.json {title, mode, about, items}.
The calculation drills are lazy: the trainer file only lists how many questions each chapter has, and the questions
themselves are read from _Data/drill/NN.json when they are needed."""
import random, re
import texfix
import sympy as sp
from registry import DRILL_SETS

COMMAND_WORDS = [
    ("Find / Calculate", "Work out the answer by any valid method. Show enough working to make the method clear."),
    ("Show that", "The answer is given: every step to it must be shown, with no gaps. The method earns the marks."),
    ("Hence", "You must use the result you have just found (or been given) to answer this part."),
    ("Hence or otherwise", "Using the previous result is the quick way, but any correct method earns full marks."),
    ("Exact", "No rounded decimals: leave surds, π, e, ln and fractions in the answer."),
    ("Prove", "A complete logical argument from known facts to the result, covering every case."),
    ("Determine", "Justification is needed: show how you got the answer, not just the value."),
    ("Write down / State", "No working is needed; the answer can be seen or recalled."),
    ("Sketch", "Show the shape, the key features (intercepts, turning points, asymptotes) and label them; not to scale."),
    ("Plot / Draw", "Accurate: use the scale and plot the points carefully."),
    ("Verify", "Substitute the given value(s) and show the condition holds; then make a concluding statement."),
    ("Solve", "Find every value that satisfies the equation or inequality, in the required range."),
    ("Express … in the form …", "Rewrite in exactly the form asked for and state the constants."),
    ("Evaluate", "Work out a numerical value (often of an integral or expression)."),
    ("Deduce", "Draw a conclusion from what has just been shown, usually with little extra working."),
    ("Estimate", "Use an approximation (rounded values, a model or a numerical method) and say it is approximate."),
    ("Explain / Comment", "Give a reason in words, in context, linked to the numbers you found."),
    ("Give your answer to 3 s.f.", "Round only at the end; keep full accuracy in working."),
    ("In terms of", "The answer must contain the stated letters (and usually no others)."),
    ("Justify", "Give the mathematical reason that supports the answer or step."),
    ("Interpret", "Say what the result means in the context of the problem."),
    ("Show detailed reasoning", "Calculator-only answers get no marks: every step must be written out."),
]

METHODS = [
    ("Integrate $x e^{x}$", "Integration by parts", 18), ("Integrate $\\frac{1}{(x+1)(x+2)}$", "Partial fractions", 18), ("Integrate $x(x^2+1)^5$", "Substitution (or reverse chain rule)", 18),
    ("Integrate $\\sin^2 x$", "Use a double-angle identity first", 18), ("Integrate $\\frac{1}{\\sqrt{4 - x^2}}$", "Standard arcsin result / trig substitution", 35),
    ("Differentiate $x^2\\sin x$", "Product rule", 17), ("Differentiate $\\frac{\\ln x}{x}$", "Quotient rule", 17), ("Differentiate $(3x+1)^7$", "Chain rule", 17),
    ("Find $\\frac{dy}{dx}$ for $x^2 + xy + y^2 = 7$", "Implicit differentiation", 17), ("Find $\\frac{dy}{dx}$ for $x = t^2, y = t^3$", "Parametric differentiation", 19),
    ("Solve $\\frac{dy}{dx} = xy$", "Separate the variables", 36), ("Solve $y'' + 4y' + 4y = 0$", "Auxiliary equation (repeated root)", 36), ("Solve $\\frac{dy}{dx} + 2y = e^{x}$", "Integrating factor", 36),
    ("Prove $\\sqrt 2$ is irrational", "Proof by contradiction", 1), ("Prove $\\sum_{r=1}^n r = \\frac12 n(n+1)$ for all $n$", "Proof by induction", 30), ("Show $n^2 - n$ is always even", "Proof by exhaustion (n odd / n even) or factorising", 1),
    ("Disprove: every odd number is prime", "Counter-example", 1), ("Find the root of $x^3 - x - 1 = 0$ to 4 d.p.", "Newton–Raphson (or iteration)", 19), ("Estimate $\\int_0^1 e^{x^2}dx$", "Trapezium rule / Simpson's rule", 19),
    ("Find the remainder when $x^3 + 2x - 5$ is divided by $x - 2$", "Remainder theorem", 5), ("Solve $2^x = 7$", "Take logarithms", 10), ("Fit $y = ab^x$ to data", "Plot $\\log y$ against $x$", 10),
    ("Solve $\\sin x + \\sqrt3\\cos x = 1$", "Write as $R\\sin(x + \\alpha)$", 16), ("Find the distance from a point to a plane", "$|ax_0 + by_0 + cz_0 - d|/|\\mathbf n|$", 31), ("Find the angle between two vectors", "Scalar product", 13),
    ("Find the sum of $\\sum r(r+1)$", "Expand and use standard sums", 30), ("Sum $\\sum \\frac{1}{r(r+1)}$", "Method of differences", 30), ("Decide whether $\\sum \\frac{1}{n^2+1}$ converges", "Comparison test", 39),
    ("Decide whether $\\sum \\frac{n!}{n^n}$ converges", "Ratio test", 39), ("Find $\\lim_{x\\to0}\\frac{\\sin x - x}{x^3}$", "Maclaurin series or L'Hôpital", 40), ("Compute $A^{10}$ for a $2\\times2$ matrix", "Diagonalise $A = PDP^{-1}$", 43),
    ("Solve a $3\\times3$ linear system", "Row reduction (Gaussian elimination)", 42), ("Find the eigenvalues of $A$", "Solve $\\det(A - \\lambda I) = 0$", 43), ("Test $H_0: p = 0.3$ from a sample of 20", "Binomial hypothesis test", 22),
    ("Find $P(X < 52)$ when $X \\sim N(50, 4)$", "Standardise to $Z$", 23), ("Approximate $B(100, 0.4)$", "Normal approximation with continuity correction", 23), ("Find $P(A\\mid B)$ from $P(B\\mid A)$", "Bayes' theorem", 21),
    ("Find the time of flight of a projectile", "Vertical motion: $s = ut + \\frac12at^2$ with $s = 0$", 26), ("Find the reaction on a ladder", "Resolve forces and take moments", 27), ("Find acceleration of connected particles", "Newton's second law for each particle", 25),
    ("Maximise $f(x,y)$ subject to $g(x,y) = c$", "Lagrange multipliers", 47), ("Compute $\\iint_D (x^2 + y^2)\\,dA$ over a disc", "Change to polar coordinates", 47), ("Compute the flux out of a closed surface", "Divergence theorem", 48),
    ("Evaluate $\\int_{-\\infty}^{\\infty}\\frac{dx}{1+x^4}$", "Contour integration and residues", 49), ("Find the closest point of a subspace to $\\mathbf v$", "Orthogonal projection", 50), ("Fit a line to data", "Least squares / normal equations", 50),
    ("Solve $x \\equiv 2 \\pmod 3, x \\equiv 3 \\pmod 5$", "Chinese remainder theorem", 51), ("Approximate the mean of 100 iid values", "Central limit theorem", 52), ("Estimate $\\lambda$ from Poisson data", "Maximum likelihood", 53),
    ("Solve $u_t = k u_{xx}$ with fixed ends", "Separation of variables + Fourier series", 54), ("Solve $u_{tt} = c^2 u_{xx}$ on the real line", "d'Alembert's formula", 54), ("Find a root to 6 d.p. guaranteed", "Bisection", 55),
    ("Show a map has a unique fixed point", "Contraction mapping theorem", 56), ("Find $\\lim \\int f_n$ when $f_n \\to f$ pointwise, $|f_n| \\le g$", "Dominated convergence theorem", 57), ("Show $x^4 + 6x + 3$ is irreducible over $\\mathbb Q$", "Eisenstein at $p = 3$", 58),
    ("Find the variance bound for unbiased estimators", "Cramér–Rao lower bound", 59), ("Update a Beta prior with binomial data", "Conjugacy: add successes and failures", 60), ("Find the long-run proportion of time in each state", "Solve $\\pi P = \\pi$", 62),
    ("Count arrangements of MISSISSIPPI", "Multinomial: $\\frac{11!}{4!4!2!}$", 8), ("Find the coefficient of $x^3$ in $(2 + x)^7$", "Binomial theorem", 8), ("Find all $z$ with $z^5 = 1$", "De Moivre / roots of unity", 28),
    ("Find the area enclosed by $r = 2\\cos\\theta$", "$\\frac12\\int r^2\\,d\\theta$", 33), ("Find the volume when $y = \\sqrt x$ rotates about the $x$-axis", "$\\pi\\int y^2\\,dx$", 35), ("Solve $\\cosh x = 2$", "Use $\\operatorname{arcosh}$ or the exponential definition", 34),
]


# standard results: (group, question latex, answer latex, chapter)
STD = [
    ("d", "\\sin x", "\\cos x", 11), ("d", "\\cos x", "-\\sin x", 11), ("d", "\\tan x", "\\sec^2 x", 17), ("d", "e^{x}", "e^{x}", 11), ("d", "\\ln x", "\\dfrac{1}{x}", 11),
    ("d", "\\sec x", "\\sec x\\tan x", 17), ("d", "\\csc x", "-\\csc x\\cot x", 17), ("d", "\\cot x", "-\\csc^2 x", 17), ("d", "\\arcsin x", "\\dfrac{1}{\\sqrt{1-x^2}}", 35),
    ("d", "\\arccos x", "-\\dfrac{1}{\\sqrt{1-x^2}}", 35), ("d", "\\arctan x", "\\dfrac{1}{1+x^2}", 35), ("d", "\\sinh x", "\\cosh x", 34), ("d", "\\cosh x", "\\sinh x", 34),
    ("d", "\\tanh x", "\\operatorname{sech}^2 x", 34), ("d", "\\operatorname{arsinh} x", "\\dfrac{1}{\\sqrt{x^2+1}}", 34), ("d", "\\operatorname{arcosh} x", "\\dfrac{1}{\\sqrt{x^2-1}}", 34),
    ("d", "\\operatorname{artanh} x", "\\dfrac{1}{1-x^2}", 34), ("d", "e^{kx}", "ke^{kx}", 17), ("d", "a^{x}", "a^{x}\\ln a", 17), ("d", "\\ln(kx)", "\\dfrac{1}{x}", 17), ("d", "\\sqrt{x}", "\\dfrac{1}{2\\sqrt{x}}", 11),
    ("d", "\\dfrac{1}{x}", "-\\dfrac{1}{x^2}", 11), ("d", "x^{n}", "nx^{n-1}", 11), ("d", "\\sin(kx)", "k\\cos(kx)", 17), ("d", "\\ln(f(x))", "\\dfrac{f'(x)}{f(x)}", 17),
    ("i", "\\sin x", "-\\cos x + c", 12), ("i", "\\cos x", "\\sin x + c", 12), ("i", "e^{x}", "e^{x} + c", 12), ("i", "\\dfrac{1}{x}", "\\ln|x| + c", 12), ("i", "\\sec^2 x", "\\tan x + c", 18),
    ("i", "\\tan x", "\\ln|\\sec x| + c", 18), ("i", "\\csc^2 x", "-\\cot x + c", 18), ("i", "\\sec x\\tan x", "\\sec x + c", 18), ("i", "\\dfrac{1}{1+x^2}", "\\arctan x + c", 35),
    ("i", "\\dfrac{1}{\\sqrt{1-x^2}}", "\\arcsin x + c", 35), ("i", "\\sinh x", "\\cosh x + c", 34), ("i", "\\cosh x", "\\sinh x + c", 34), ("i", "\\dfrac{1}{\\sqrt{1+x^2}}", "\\operatorname{arsinh} x + c", 35),
    ("i", "\\dfrac{1}{\\sqrt{x^2-1}}", "\\operatorname{arcosh} x + c", 35), ("i", "e^{kx}", "\\dfrac{1}{k}e^{kx} + c", 18), ("i", "\\ln x", "x\\ln x - x + c", 18), ("i", "xe^{x}", "(x-1)e^{x} + c", 18),
    ("i", "\\dfrac{1}{a^2+x^2}", "\\dfrac{1}{a}\\arctan\\dfrac{x}{a} + c", 35), ("i", "\\cot x", "\\ln|\\sin x| + c", 18), ("i", "\\sec x", "\\ln|\\sec x + \\tan x| + c", 18),
    ("i", "\\dfrac{f'(x)}{f(x)}", "\\ln|f(x)| + c", 18), ("i", "x^{n}\\ (n \\ne -1)", "\\dfrac{x^{n+1}}{n+1} + c", 12), ("i", "\\dfrac{1}{\\sqrt{a^2-x^2}}", "\\arcsin\\dfrac{x}{a} + c", 35),
    ("i", "\\sin^2 x", "\\dfrac{x}{2} - \\dfrac{\\sin 2x}{4} + c", 18), ("i", "\\cos^2 x", "\\dfrac{x}{2} + \\dfrac{\\sin 2x}{4} + c", 18),
    ("s", "e^{x}", "1 + x + \\dfrac{x^2}{2!} + \\dfrac{x^3}{3!} + \\cdots", 32), ("s", "\\sin x", "x - \\dfrac{x^3}{3!} + \\dfrac{x^5}{5!} - \\cdots", 32), ("s", "\\cos x", "1 - \\dfrac{x^2}{2!} + \\dfrac{x^4}{4!} - \\cdots", 32),
    ("s", "\\ln(1+x)", "x - \\dfrac{x^2}{2} + \\dfrac{x^3}{3} - \\cdots", 32), ("s", "\\dfrac{1}{1-x}", "1 + x + x^2 + x^3 + \\cdots", 32), ("s", "\\arctan x", "x - \\dfrac{x^3}{3} + \\dfrac{x^5}{5} - \\cdots", 32),
    ("s", "\\sinh x", "x + \\dfrac{x^3}{3!} + \\dfrac{x^5}{5!} + \\cdots", 34), ("s", "\\cosh x", "1 + \\dfrac{x^2}{2!} + \\dfrac{x^4}{4!} + \\cdots", 34),
    ("s", "(1+x)^n", "1 + nx + \\dfrac{n(n-1)}{2!}x^2 + \\cdots", 8), ("s", "\\dfrac{1}{1+x}", "1 - x + x^2 - x^3 + \\cdots", 32),
    ("r", "\\sum_{r=1}^{n} r", "\\tfrac12 n(n+1)", 30), ("r", "\\sum_{r=1}^{n} r^2", "\\tfrac16 n(n+1)(2n+1)", 30), ("r", "\\sum_{r=1}^{n} r^3", "\\tfrac14 n^2(n+1)^2", 30),
    ("r", "\\sum_{r=0}^{n-1} ar^r", "\\dfrac{a(1-r^n)}{1-r}", 15), ("r", "\\sum_{r=0}^{\\infty} ar^r\\ (|r|<1)", "\\dfrac{a}{1-r}", 15), ("r", "\\sum_{n=1}^{\\infty} \\dfrac{1}{n^2}", "\\dfrac{\\pi^2}{6}", 54),
    ("r", "\\sin^2 x + \\cos^2 x", "1", 9), ("r", "1 + \\tan^2 x", "\\sec^2 x", 16), ("r", "\\sin 2x", "2\\sin x\\cos x", 16), ("r", "\\cos 2x", "\\cos^2 x - \\sin^2 x", 16),
    ("r", "\\cosh^2 x - \\sinh^2 x", "1", 34), ("r", "e^{i\\theta}", "\\cos\\theta + i\\sin\\theta", 28), ("r", "\\Gamma(n+1)", "n!", 57), ("r", "\\int_{-\\infty}^{\\infty} e^{-x^2}dx", "\\sqrt{\\pi}", 47),
]


def _std_results():
    """(question latex, right answer latex, wrong answers, chapter)."""
    out = []
    lead = {"d": "\\dfrac{d}{dx}\\left(@\\right)", "i": "\\displaystyle\\int @\\,dx", "r": "@"}
    for g, q, a, ch in STD:
        wr = [b for g2, _, b, _ in STD if g2 == g and b != a]
        out.append((lead[g].replace("@", q, 1) if g != "s" else q + " \\text{ as a series}", a, wr, ch))
    return out


def _exact():
    """(question, answer latex, chapter) for exact values."""
    out = []
    angs = [0, sp.pi / 6, sp.pi / 4, sp.pi / 3, sp.pi / 2, 2 * sp.pi / 3, 3 * sp.pi / 4, 5 * sp.pi / 6, sp.pi, 7 * sp.pi / 6, 5 * sp.pi / 4, 4 * sp.pi / 3, 3 * sp.pi / 2, 5 * sp.pi / 3, 7 * sp.pi / 4, 11 * sp.pi / 6]
    for th in angs:
        deg = int(th * 180 / sp.pi)
        for fn, nm in ((sp.sin, "sin"), (sp.cos, "cos"), (sp.tan, "tan")):
            v = fn(th)
            if v == sp.zoo or v.has(sp.zoo):
                continue
            out.append((f"$\\{nm} {deg}^\\circ$", v, 9 if deg <= 360 else 16))
            out.append((f"$\\{nm}\\left({sp.latex(th)}\\right)$", v, 16))
    for b in (2, 3, 5, 10):
        for k in (-3, -2, -1, 0, 1, 2, 3, 4):
            out.append((f"$\\log_{{{b}}} {sp.latex(sp.Integer(b) ** k)}$", sp.Integer(k), 10))
    for e_ in (sp.exp(2), sp.exp(-1), sp.sqrt(sp.E), sp.Integer(1)):
        out.append((f"$\\ln\\left({sp.latex(e_)}\\right)$", sp.log(e_), 10))
    for n_ in (8, 12, 18, 20, 27, 32, 45, 48, 50, 72, 75, 98, 200):
        out.append((f"$\\sqrt{{{n_}}}$ in simplest surd form", sp.sqrt(n_), 2))
    for a_, b_ in ((1, 2), (1, 3), (2, 3), (3, 2), (1, 5)):
        out.append((f"$\\dfrac{{{a_}}}{{\\sqrt{{{b_}}}}}$ with a rational denominator", sp.Rational(a_, b_) * sp.sqrt(b_), 2))
    for b, p in ((8, sp.Rational(2, 3)), (27, sp.Rational(-1, 3)), (16, sp.Rational(3, 4)), (4, sp.Rational(-3, 2)), (32, sp.Rational(3, 5)), (9, sp.Rational(5, 2)), (125, sp.Rational(-2, 3))):
        out.append((f"${b}^{{{sp.latex(p)}}}$", sp.Integer(b) ** p, 2))
    for f, nm in ((sp.asin, "\\arcsin"), (sp.acos, "\\arccos"), (sp.atan, "\\arctan")):
        for v in (0, sp.Rational(1, 2), sp.sqrt(2) / 2, sp.sqrt(3) / 2, 1, -sp.Rational(1, 2), sp.sqrt(3), 1 / sp.sqrt(3)):
            r = f(v)
            if r.is_real and not r.has(sp.asin, sp.acos, sp.atan):
                out.append((f"${nm}\\left({sp.latex(v)}\\right)$", r, 16))
    for tx, z, ch in (("i^2", -1, 28), ("i^3", -sp.I, 28), ("|3 + 4i|", 5, 28), ("e^{i\\pi}", -1, 28), ("\\cosh 0", 1, 34), ("5!", 120, 8), ("\\binom{6}{2}", 15, 8), ("\\binom{10}{3}", 120, 8), ("\\sinh(\\ln 2)", sp.Rational(3, 4), 34), ("e^{\\ln 5}", 5, 10)):
        out.append((f"${tx}$", sp.sympify(z), ch))
    return out


def _parse_where(where):
    """'where $T$ = time, $d$ = distance' → [(sym, meaning)]"""
    w = re.sub(r"^where\s*", "", where or "")
    out = []
    for m in re.finditer(r"(\$[^$]+\$(?:\s*(?:and|,)\s*\$[^$]+\$)*)\s*(?:=|is|are)\s*(.+?)(?=,\s*\$|\.\s*$|\.\s+[A-Z]|$)", w):
        meaning = m.group(2).strip().rstrip(".")
        if 3 <= len(meaning) <= 120:
            out.append((m.group(1).strip(), meaning))
    return out


def build(chapters, cards_by_ch, drills):
    R = random.Random(19)
    T = {}
    allc = sorted(chapters)

    def put(k, title, mode, about, items, **extra):
        for i, it in enumerate(items):
            it.setdefault("id", f"{k}-{i}")
        T[k] = {"title": title, "mode": mode, "about": about, "items": items, **extra}

    # ---- Recall
    put("t-flip", "Flashcard Flip", "flip", "Every flashcard in the course. Think of the answer, flip, then rate yourself.",
        [{"c": n, "q": q, "a": a, "tag": deck} for n in allc for deck, q, a in cards_by_ch[n]])
    put("t-define", "Define It", "type", "You get the term; write the definition. It is auto-marked against the key words and you can change the mark.",
        [{"c": n, "q": f"Define: **{t}**", "a": d, "pts": texfix.split_sentences(d, ".;", 8)[:3] or [d], "rows": 3} for n in allc for t, d in chapters[n]["defs"]])
    eqs = [(n, e) for n in allc for e in chapters[n]["eqns"] if e["latex"]]
    items = []
    for n, e in eqs:
        near = [x for m, x in eqs if x["name"] != e["name"] and abs(m - n) <= 3] or [x for m, x in eqs if x["name"] != e["name"]]
        R.shuffle(near)
        if len(near) < 3:
            continue
        items.append({"c": n, "q": f"Which is the formula for **{e['name']}**?", "opts": [f"$${e['latex']}$$"] + [f"$${x['latex']}$$" for x in near[:3]], "ans": 0, "ex": e["use"] or ""})
    put("t-eqrecall", "Formula Recall", "mcq", "Pick the right formula from four. The wrong options are real formulae from nearby chapters.", items)
    pairs = [(n, e, s, m) for n, e in eqs for s, m in _parse_where(e["where"])]
    items = []
    for n, e, s, m in pairs:
        others = list({mm for _, _, ss, mm in pairs if mm != m})
        R.shuffle(others)
        if len(others) >= 3:
            items.append({"c": n, "q": f"In $${e['latex']}$$ what does {s} stand for?", "opts": [m] + others[:3], "ans": 0, "ex": f"From {e['name']}."})
    put("t-symbols", "Notation", "mcq", "Every symbol in every formula: what it means.", items)
    items = []
    SR = _std_results()
    for q, a, wr, ch in SR:
        wr = list(dict.fromkeys(wr))
        R.shuffle(wr)
        if len(wr) >= 3:
            items.append({"c": ch, "q": f"$${q}$$", "opts": [f"$${a}$$"] + [f"$${w}$$" for w in wr[:3]], "ans": 0, "ex": "A standard result: learn it."})
    put("t-results", "Standard Results", "mcq", "Standard derivatives, integrals and Maclaurin series you should know without thinking.", items)
    items = []
    EX = _exact()
    for q, v, ch in EX:
        items.append({"c": ch, "q": f"Write down the exact value of {q}.", "ans": sp.latex(v), "chk": {"t": "num", "v": float(sp.N(v))} if v.is_real else {"t": "cplx", "re": float(sp.re(v)), "im": float(sp.im(v))},
                      "work": [f"$= {sp.latex(v)}$"], "mk": 1, "tag": "Exact values"})
    put("t-exact", "Exact Values", "maths", "Trig values, logs, surds and powers you should be able to write down exactly. Type the exact form (sqrt(3)/2, pi/6, …); a decimal correct to 3 s.f. also counts.", items)
    items = []
    for n in allc:
        for line in chapters[n]["source"].split("\n"):
            for m in re.finditer(r"\*\*([^*$]{3,40})\*\*", line):
                sent = re.sub(r"^[-*>\s]+", "", line).strip()
                if len(sent) < 50 or len(sent) > 320:
                    continue
                q = sent.replace(m.group(0), "_____", 1).replace("**", "")
                items.append({"c": n, "q": q, "a": m.group(1), "alts": [], "ex": sent.replace("**", "")})
    seen = set()
    items = [x for x in items if not (x["q"] in seen or seen.add(x["q"]))]
    put("t-cloze", "Fill the Gap", "cloze", "A sentence from the notes with the key word missing. Type it: spelling slips are forgiven.", items)
    put("t-tf", "True or False", "tf", "Quick-fire statements from every chapter, each with the reason.",
        [{"c": n, "s": t["s"], "t": t["t"], "ex": t["ex"]} for n in allc for t in chapters[n]["tf"]])
    mcqs = [{"c": n, "q": m["q"], "opts": m["opts"], "ans": m["ans"], "ex": m["ex"]} for n in allc for m in chapters[n]["mcq"]]
    gen_mcq = [{"c": n, "q": d["q"], "opts": d["opts"], "ans": d["ans"], "ex": d["ex"], "tag": d["tag"]} for n in allc for d in drills.get(n, []) if d.get("k") == "mcq"]
    put("t-speed", "Speed Round", "speed", "60 seconds. Answer as many multiple-choice questions as you can.", [dict(x) for x in mcqs + gen_mcq])
    # ---- Understanding
    put("t-why", "Explain Why", "type", "Write the explanation. It is auto-marked against the model answer's key points; you can change the mark.",
        [{"c": n, "q": w["q"], "a": w["a"], "pts": texfix.split_sentences(w["a"], ".", 10), "rows": 5} for n in allc for w in chapters[n]["why"]])
    # Proof Gaps: each proof with one step blanked; the other choices are steps from other proofs nearby
    gaps = []
    for n in allc:
        for d in chapters[n]["derivs"]:
            st = d["steps"]
            if len(st) < 3:
                continue
            near = [x for m in (n, n - 1, n + 1, n - 2, n + 2) if m in chapters for dd in chapters[m]["derivs"] if dd is not d for x in dd["steps"]]
            for i, s0 in enumerate(st):
                rr = random.Random(f"gap{n}-{d['name']}-{i}")
                pool = [x for x in dict.fromkeys(near) if x != s0 and x not in st]
                pool.sort(key=lambda x: abs(len(x) - len(s0)) + rr.random() * 25)
                if len(pool) < 3:
                    continue
                shown = "\n".join(f"{j + 1}. " + ("▢ ______" if j == i else x) for j, x in enumerate(st))
                gaps.append({"c": n, "q": f"**{d['name']}**" + (f"\nStart: {d['start']}" if d.get("start") else "") + "\n" + shown + "\nWhich step fills the gap?",
                             "opts": [s0] + pool[:3], "ans": 0, "ex": "The full proof: " + " → ".join(st)})
    put("t-gaps", "Proof Gaps", "mcq", "Each proof is shown with one step missing. Pick the step that fills the gap; the other choices are steps from nearby proofs. Then read the full proof.", gaps)
    put("t-explain", "Explain and Interpret", "type", "Long exam-style questions that ask you to explain, interpret or criticise. Write in full sentences: each mark point is auto-marked and you can change the mark.",
        [{"c": n, "q": e["q"], "a": " ".join(m.replace("✓", "").strip() for m in e["ms"]), "pts": [m.replace("✓", "").strip() for m in e["ms"]], "rows": 8} for n in allc for e in chapters[n].get("explain", [])])
    put("t-concept", "Concept Check", "mcq", "Multiple choice on the ideas in every chapter, with the reason for the right answer.", [dict(x) for x in mcqs + gen_mcq])
    put("t-oddone", "Odd One Out", "mcq", "Which one doesn't belong? Read the reason after you choose.",
        [{"c": n, "q": "Which is the odd one out?", "opts": [o["odd"]] + [x for x in o["items"] if x != o["odd"]], "ans": 0, "ex": o["why"]} for n in allc for o in chapters[n]["oddone"]])
    put("t-classify", "Sort It", "classify", "Put each item into its group, then check. Eight items per round.",
        [{"c": n, "name": cl["name"], "cats": cl["cats"], "items": cl["items"]} for n in allc for cl in chapters[n]["classify"]])
    put("t-order", "Put It in Order", "order", "Click the steps in the right order.",
        [{"c": n, "name": o["name"], "steps": o["steps"]} for n in allc for o in chapters[n]["order"]])
    items = []
    for n in allc:
        cs = chapters[n]["cause"]
        for i, (a, b) in enumerate(cs):
            others = [y for j, (x, y) in enumerate(cs) if j != i]
            R.shuffle(others)
            if len(others) >= 3:
                items.append({"c": n, "q": f"What follows? **{a}**", "opts": [b] + others[:3], "ans": 0, "ex": f"{a} ⇒ {b}."})
    put("t-cause", "If This, Then That", "mcq", "Match each condition to what follows from it. The wrong options are real consequences from the same chapter.", items)
    put("t-mistake", "Spot the Mistake", "type", "Each statement is wrong. Write what is wrong and the correct version.",
        [{"c": n, "q": f"What is wrong with this statement? *\"{w}\"*", "a": r, "pts": [r], "rows": 3} for n in allc for w, r in chapters[n]["mistakes"]])
    items = []
    for q, m, ch in METHODS:
        others = list({mm for _, mm, c2 in METHODS if mm != m and abs(c2 - ch) <= 12} or {mm for _, mm, _ in METHODS if mm != m})
        R.shuffle(others)
        items.append({"c": ch, "q": f"Which method? {q}", "opts": [m] + others[:3], "ans": 0, "ex": m + "."})
    put("t-method", "Pick the Method", "mcq", "Recognise which technique a question needs before you start writing.", items)
    put("t-derive", "Build the Proof", "order", "Click the steps of each proof or derivation in order. Start and result are shown.",
        [{"c": n, "name": d["name"], "steps": d["steps"], "start": d["start"], "goal": d["goal"]} for n in allc for d in chapters[n]["derivs"]])
    items = []
    for n in allc:
        C = chapters[n]
        items.append({"c": n, "q": C["teach"] or f"Explain chapter {n} to a friend.", "a": C["meta"].get("oneline", ""), "pts": [p for x in C["spec"] for p in x["pts"]][:6], "rows": 8})
        for h, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", C["simple"], flags=re.S | re.M):
            bl = [re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", re.sub(r"^- ", "", x)).replace("[[", "").replace("]]", "") for x in body.split("\n") if x.startswith("- ")]
            if len(bl) >= 2 and not re.search(r"mistake|related|links", h, re.I):
                items.append({"c": n, "q": f"Explain in your own words: **{re.sub(r' *\(\d+\.\d+\)', '', h)}** (chapter {n})", "a": " ".join(bl), "pts": bl[:5], "rows": 6})
    put("t-teach", "Teach It Back", "type", "Explain a topic as if teaching a friend. It is auto-marked against the key points from the Simple Notes.", items)
    # ---- Calculation: lazy drills over _Data/drill/NN.json
    counts = {n: len(drills.get(n, [])) for n in allc}
    about = {"t-drill": "Every question type in the course with fresh numbers: {n:,} questions. Type the answer as you would write it (fractions, surds, π, e, ln, expressions, equations, sets, vectors, matrices); it is checked properly, not just as text. A live preview shows how your answer reads.",
             "t-pure": "A-level Pure: proof, algebra, functions, coordinate geometry, sequences, trigonometry, exponentials, calculus, vectors and numerical methods.",
             "t-applied": "A-level Statistics and Mechanics: data, probability, the binomial and normal distributions, hypothesis tests, kinematics, forces, projectiles and moments.",
             "t-further": "A-level Further Maths: complex numbers, matrices, induction, roots, vectors, series, polar coordinates, hyperbolic functions, further calculus and differential equations.",
             "t-y1": "University Year 1: proof, limits, series, analysis, integration, linear algebra, ODEs, probability and groups.",
             "t-y2": "University Year 2: multivariable and vector calculus, complex analysis, inner product spaces, rings and fields, probability, inference, Fourier series, numerical analysis.",
             "t-y3": "University Year 3: metric spaces, measure theory, Galois theory, likelihood, Bayesian statistics, linear models and Markov chains.",
             "t-calculus": "Calculus at every level: differentiation, integration, series, differential equations, multivariable and complex calculus.",
             "t-algebra": "Algebra at every level: equations, polynomials, vectors, matrices, eigenvalues, groups, rings and fields.",
             "t-prob": "Probability and statistics at every level, from A-level to Bayesian statistics and Markov chains."}
    titles = {k: page for k, page, *_ in __import__("registry").TRAINERS}
    for k, chs in DRILL_SETS.items():
        chs = [c for c in (chs or allc) if c in counts]
        lazy = {str(c): counts[c] for c in chs if counts[c]}
        T[k] = {"title": titles[k], "mode": "maths", "about": about[k].format(n=sum(lazy.values())), "items": [], "lazy": lazy, "n": sum(lazy.values())}
    # ---- Exam practice
    items = []
    for w, d in COMMAND_WORDS:
        others = R.sample([x for x in COMMAND_WORDS if x[0] != w], 3)
        items.append({"c": None, "q": f"What does **{w}** ask you to do?", "opts": [d] + [o[1] for o in others], "ans": 0, "ex": f"{w}: {d}"})
        items.append({"c": None, "q": f"Which command word means: *{d}*", "opts": [w] + [o[0] for o in others], "ans": 0, "ex": f"{w}: {d}"})
    put("t-command", "Command Words", "mcq", "What each exam command word is asking for.", items)
    items = []
    for n in allc:
        for s in chapters[n]["short"]:
            ms = [m.replace("✓", "").strip() for m in s["ms"]]
            of = len(ms)
            for got in sorted({0 if of > 1 else 1, max(0, of - 1), of}):
                keep = sorted(R.sample(range(of), got)) if got else []
                if got == 0:
                    ans = "This is a " + chapters[n]["title"].lower() + " question, so you use the usual method from that chapter to get the answer."
                    why = "No mark point is made: the answer repeats the question without the required steps."
                else:
                    ans = " ".join(ms[i][0].upper() + ms[i][1:] + ("" if ms[i].endswith(".") else ".") for i in keep)
                    miss = [ms[i] for i in range(of) if i not in keep]
                    why = "Each point made earns its mark." + (f" Missing: {'; '.join(miss)}." if miss else " Every point is there.")
                items.append({"c": n, "q": re.sub(r"\s*\[\d+\]\s*$", "", s["q"]), "ans": ans, "ms": s["ms"], "of": of, "got": got, "why": why})
    put("t-examiner", "Mark It Yourself", "mark", "Be the examiner: read the student's answer and the mark scheme, then award the mark.", items)
    return T
