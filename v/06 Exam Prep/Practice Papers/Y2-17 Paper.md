---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-17"
marks: 80
type: "paper"
markscheme: "Y2-17 Mark Scheme"
chapters: [47, 48, 50, 51, 52, 53, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-17"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-17 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-17 · University mathematics, second year
> **University Year 2 examination · Paper 17**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-17 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-17 Paper.md", "code": "Y2-17", "mins": 120, "qs": [[1, 6], [2, 7], [3, 8], [4, 8], [5, 10], [6, 12], [7, 12], [8, 13], [9, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-17", "paper": "06 Exam Prep/Practice Papers/Y2-17 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-17", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-17 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-17 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-17 Mark Scheme.md", "code": "Y2-17", "marks": 80})
```

<span class="xq">1</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-2 \\ 2 \\ 1\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-1 \\ 2 \\ 1\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (-2, 0, 2, 2)$ and $\mathbf v = (3, -4, 0, 0)$ (standard inner product). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $W$ is a subspace of $\mathbb R^{5}$ with $\dim W = 1$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $W$ is a subspace of $\mathbb R^{5}$ with $\dim W = 4$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> Evaluate $\displaystyle\iint_D x^{2} + y^{2}\,dA$ where $D$ is the disc $x^2 + y^2 \le 1$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the directional derivative of $f = x^{2} - 2 x y + y^{2}$ at $(0, -2)$ in the direction of $\begin{pmatrix}1 \\ 1\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> How many bisection steps guarantee an interval of width at most $0.001$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> One Jacobi iteration from $(0, 0)$ for $6x  + y = 9$, $0x + 5y = 5$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the value at $x = 1$ of the quadratic interpolating $(-2, 1)$, $(-1, 8)$, $(0, -1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For Euler's method (global error $O(h)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $X \sim N(18, 64)$ and $Y \sim N(43, 4)$ are independent. Find $P(X + Y < 59)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $X$ has MGF $M(t) = e^{5 e^{t} - 5}$. Find $E(X^2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/19$ with weights row $X=0$: [2, 5, 1], row $X=1$: [4, 6, 1]. Find $P(Y = 2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **statistical inference**.

<span class="xp">(a)</span> A sample of $10$ has $\bar x = 41.69$ and $s = 5.66$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An estimator has bias $-2$ and variance $0.5$. Find its mean squared error. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A sample of $50$ from $N(\mu, 5^2)$ has mean $11.8$. Find a $95\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A sample of $12$ has $\bar x = 31.37$ and $s = 5.02$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **vector calculus**.

<span class="xp">(a)</span> $\mathbf F = (- 6 x y + z, - 3 x^{2} + z^{2}, x + 2 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (x + y, y - z, - z)$ through the surface of the cube $[0, 3]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x + y, y - z, - 3 z)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $\nabla\times\mathbf F$ at $(-2, 2, -1)$ for $\mathbf F = (x + y, y - z, 3 z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Is $x^{2} + x + 2$ irreducible over $\mathbb F_{3}$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the smallest non-negative $x$ with $x \equiv 0 \pmod{5}$ and $x \equiv 4 \pmod{11}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the monic gcd of $x^{3} - 3 x^{2} - 4 x$ and $x^{3} - 5 x^{2} + 4 x$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many units does $\mathbb Z_{20}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Solve $6x \equiv 8 \pmod{11}$, giving $x$ with $0 \le x < 11$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> For $f(x) = \operatorname{sgn}(x)$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{4}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^4}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use d'Alembert's formula for $u_{tt} = 16u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(0, 2)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> For a fluid with velocity field $\mathbf v$, interpret $\nabla\cdot\mathbf v$ and $\nabla\times\mathbf v$ physically, and say what $\nabla\cdot\mathbf v = 0$ means. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
