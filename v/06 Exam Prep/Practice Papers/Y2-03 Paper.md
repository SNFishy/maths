---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-03"
marks: 80
type: "paper"
markscheme: "Y2-03 Mark Scheme"
chapters: [47, 48, 49, 52, 53, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-03 · University mathematics, second year
> **University Year 2 examination · Paper 3**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "code": "Y2-03", "mins": 120, "qs": [[1, 8], [2, 9], [3, 9], [4, 9], [5, 13], [6, 13], [7, 15], [8, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-03", "paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-03", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md", "code": "Y2-03", "marks": 80})
```

<span class="xq">1</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $X$ has MGF $M(t) = e^{6 e^{t} - 6}$. Find $E(X^2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/27$ with weights row $X=0$: [6, 3, 6], row $X=1$: [6, 1, 5]. Find $P(X = 1 \mid Y = 2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $X_1, \ldots, X_{49}$ are iid with mean $19$ and SD $9$. Use the CLT to estimate $P(\bar X < 19.643)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **statistical inference**.

<span class="xp">(a)</span> A sample of $15$ has $\bar x = 11.85$ and $s = 5.82$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the maximum likelihood estimate of the Bernoulli parameter $p$ from the data 1, 1, 1, 1, 0, 0. (3 s.f.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A die-like experiment with $5$ equally likely outcomes gives observed counts 13, 20, 18, 8, 16. Find the $\chi^2$ test statistic (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> $f(x, y) = - x^{2} - 3 y^{2} + 6 y - 7$ has one stationary point, at $(0, 1)$. Is it a minimum, maximum or saddle point? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\iint_D \sqrt{x^{2} + y^{2}}\,dA$ where $D$ is the disc $x^2 + y^2 \le 4$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(u, v)}$ for $x = - u - 4 v$, $y = - 2 u - 3 v$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the value at $x = 2$ of the quadratic interpolating $(0, 1)$, $(1, -5)$, $(3, 7)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For the composite trapezium rule (error $O(h^2)$), by what factor does the error shrink when $h$ is divided by $4$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many bisection steps guarantee an interval of width at most $0.0001$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use d'Alembert's formula for $u_{tt} = 9u_{xx}$ with $u(x, 0) = \frac{1}{x^{2} + 1}$ and $u_t(x, 0) = 0$ to find $u(2, 2)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{1}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For $u_t = u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{3\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **vector calculus**.

<span class="xp">(a)</span> Find $\nabla\times\mathbf F$ at $(0, 0, 1)$ for $\mathbf F = (- x^{2}, 3 y^{2}, - 3 z^{2})$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\int_C - 3 y\,dx + x\,dy$ along the straight line from $(-1, -1)$ to $(-2, 0)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (x + y, y - z, - 3 z)$ through the surface of the cube $[0, 1]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $\mathbf F = (- 2 x y + 2 z, - x^{2} - 3 z^{2}, 2 x - 6 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)^2}$. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> Write $e^{2 + i\frac{\pi}{6}}$ in the form $a + bi$ (exact). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $u(x, y) = 3 x^{2} + 2 x - 3 y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $u(x, y) = x^{3} - 3 x y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain the difference between truncation error and rounding error in a numerical method, and why making $h$ extremely small can make results worse. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
