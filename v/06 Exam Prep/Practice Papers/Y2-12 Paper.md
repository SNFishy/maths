---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-12"
marks: 80
type: "paper"
markscheme: "Y2-12 Mark Scheme"
chapters: [47, 48, 49, 50, 51, 52, 53, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-12 · University mathematics, second year
> **University Year 2 examination · Paper 12**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-12 Paper.md", "code": "Y2-12", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 9], [5, 9], [6, 9], [7, 10], [8, 11], [9, 13]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-12 Mark Scheme.md", "code": "Y2-12", "marks": 80})
```

<span class="xq">1</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $X$ has MGF $M(t) = e^{4 e^{t} - 4}$. Find $E(X^2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\mathrm{SD}(X) = 1$, $\mathrm{SD}(Y) = 6$ and $\rho(X, Y) = 0.5$. Find $\mathrm{Cov}(X, Y)$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/17$ with weights row $X=0$: [2, 4, 3], row $X=1$: [4, 1, 3]. Find $P(X = 1 \mid Y = 2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Solve $7x \equiv 1 \pmod{11}$, giving $x$ with $0 \le x < 11$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An irreducible polynomial of degree $3$ over $\mathbb F_{5}$ defines a field $\mathbb F_{5}[x]/(f)$. How many elements does it have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the monic gcd of $x^{3} + 4 x^{2} + 3 x$ and $x^{3} - 3 x^{2} - 4 x$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Find the residue of $f(z) = \frac{1}{z^{2} \left(z - 1\right)}$ at $z = 0$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $u(x, y) = x^{3} - 3 x y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> For Euler's method (global error $O(h)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many bisection steps guarantee an interval of width at most $0.01$ starting from $[0, 2]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = y$, $y(0) = 1$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the value at $x = -1$ of the quadratic interpolating $(-2, -2)$, $(1, -2)$, $(4, -4)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **statistical inference**.

<span class="xp">(a)</span> A sample of $15$ has $\bar x = 30.07$ and $s = 1.58$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A sample of $16$ from $N(\mu, 6^2)$ has mean $66.4$. Find a $95\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How large a sample is needed so that a $90\%$ confidence interval for $\mu$ has half-width at most $0.25$, when $\sigma = 6$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> Evaluate $\displaystyle\int_{0}^{3}\int_{0}^{2} x + 2 y\,dx\,dy$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\iint_D 1\,dA$ where $D$ is the disc $x^2 + y^2 \le 16$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\dfrac{\partial f}{\partial x}$ for $f(x, y) = x^{2} + 3 x y + 4 y^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **vector calculus**.

<span class="xp">(a)</span> $\mathbf F = (- 4 x y, - 2 x^{2} - z^{2}, - 2 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (- x^{2}, - 3 y^{2}, 2 z^{2})$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $\nabla\times\mathbf F$ at $(-2, 2, 2)$ for $\mathbf F = (x + y, y - z, - 2 z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find $\nabla^2 f$ for $f = e^{x} \cos{\left(y \right)}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> $W$ is a subspace of $\mathbb R^{5}$ with $\dim W = 3$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the orthogonal projection of $\begin{pmatrix}1 \\ 3 \\ 1\end{pmatrix}$ onto $\begin{pmatrix}-3 \\ -1 \\ 2\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the gradient of the least-squares line through the points $(0, 0)$, $(3, 5)$, $(5, 11)$, $(7, 13)$, $(9, 18)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}1 \\ -2 \\ 1\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}0 \\ 3 \\ -3\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For $u_t = u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{3\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Use d'Alembert's formula for $u_{tt} = 4u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(1, 0.5)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
