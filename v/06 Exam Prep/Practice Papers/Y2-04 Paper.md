---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-04"
marks: 80
type: "paper"
markscheme: "Y2-04 Mark Scheme"
chapters: [47, 48, 49, 50, 51, 52, 53, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-04 · University mathematics, second year
> **University Year 2 examination · Paper 4**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "code": "Y2-04", "mins": 120, "qs": [[1, 4], [2, 6], [3, 7], [4, 8], [5, 9], [6, 10], [7, 10], [8, 11], [9, 11], [10, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-04", "paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-04", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md", "code": "Y2-04", "marks": 80})
```

<span class="xq">1</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $X_1, \ldots, X_{36}$ are iid with mean $56$ and SD $9$. Use the CLT to estimate $P(\bar X < 57.5)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 1.5\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> For $f(x) = x^2$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}0 \\ -1 \\ -2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}3 \\ 0 \\ 2\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the gradient of the least-squares line through the points $(0, 6)$, $(1, 6)$, $(2, 10)$, $(5, 14)$, $(7, 20)$, $(9, 24)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 16)^2}$. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> Find the coefficient of $z^{-1}$ in the Laurent series of $\frac{\sin{\left(z \right)}}{z^{6}}$ about $z = 0$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Is $x^{2} + 5 x + 3$ irreducible over $\mathbb F_{7}$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve $7x \equiv 13 \pmod{15}$, giving $x$ with $0 \le x < 15$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{4}$ and $x \equiv 0 \pmod{7}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many units does $\mathbb Z_{9}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> Find the directional derivative of $f = x^{2} - 3 x y + 3 y^{2}$ at $(-1, -2)$ in the direction of $\begin{pmatrix}5 \\ 12\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $f(x, y) = x^{2} + 6 x - y^{2} - 4 y + 3$ has one stationary point, at $(-3, -2)$. Is it a minimum, maximum or saddle point? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the minimum of $x^2 + y^2$ subject to $x + y = 3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **statistical inference**.

<span class="xp">(a)</span> A sample of $20$ has $\bar x = 31.28$ and $s = 2.62$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A sample of $36$ from $N(\mu, 3^2)$ has mean $10.1$. Find a $90\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the maximum likelihood estimate of the normal mean $\mu$ from the data 2.5, 3.8, 4.7, 4.4. (3 s.f.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An estimator has bias $0$ and variance $2$. Find its mean squared error. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> Find the value at $x = 5$ of the quadratic interpolating $(-2, -6)$, $(0, -1)$, $(4, 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> One Jacobi iteration from $(0, 0)$ for $5x  + 2y = 0$, $0x + 6y = 3$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For the composite trapezium rule (error $O(h^2)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> How many bisection steps guarantee an interval of width at most $0.01$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **vector calculus**.

<span class="xp">(a)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x^{2} y, - 3 y z, x z^{2})$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (y z, x z, x y)$ through the surface of the cube $[0, 2]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\nabla^2 f$ for $f = x^{2} y + y^{3}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $\nabla\times\mathbf F$ at $(1, -1, -1)$ for $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why the arc integral vanishes in the residue calculation of $\int_{-\infty}^\infty\frac{dx}{x^2 + 4}$, and why the method would need changing for $\int\frac{\cos x}{x^2 + 4}\,dx$. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
