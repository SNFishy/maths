---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-07"
marks: 80
type: "paper"
markscheme: "Y2-07 Mark Scheme"
chapters: [47, 48, 49, 50, 51, 52, 53, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-07 · University mathematics, second year
> **University Year 2 examination · Paper 7**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-07 Paper.md", "code": "Y2-07", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 7], [5, 9], [6, 9], [7, 12], [8, 12], [9, 12]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-07 Mark Scheme.md", "code": "Y2-07", "marks": 80})
```

<span class="xq">1</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> For the composite trapezium rule (error $O(h^2)$), by what factor does the error shrink when $h$ is divided by $4$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> One Jacobi iteration from $(0, 0)$ for $6x  - y = 2$, $2x + 4y = 7$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = y$, $y(0) = 1$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Find the residue of $f(z) = \frac{1}{z^{2} \left(z - 2\right)}$ at $z = 0$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\oint_{|z| = 2.5} \frac{dz}{(z - 2)(z - 5)}$ (anticlockwise). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> Find $\dfrac{\partial f}{\partial y}$ for $f(x, y) = - 3 x + \sin{\left(x y \right)}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\int_{0}^{2}\int_{0}^{2} x^{2} + y\,dx\,dy$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(r, \theta)}$ for polar coordinates $x = r\cos\theta$, $y = r\sin\theta$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Find the monic gcd of $x^{3} - 6 x^{2} + 8 x$ and $x^{3} - 2 x^{2} - 8 x$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many units does $\mathbb Z_{24}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Solve $2x \equiv 8 \pmod{11}$, giving $x$ with $0 \le x < 11$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **vector calculus**.

<span class="xp">(a)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (x^{2} y, - 2 y z, x z^{2})$ through the surface of the cube $[0, 2]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $\mathbf F = (4 x y + 2 z, 2 x^{2} + 2 z^{2}, 2 x + 4 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $X$ has MGF $M(t) = \frac{1}{1 - t}$. Find $E(X^{2})$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/20$ with weights row $X=0$: [1, 4, 2], row $X=1$: [5, 4, 4]. Find $P(Y = 1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $\mathrm{Var}(X) = 16$, $\mathrm{Var}(Y) = 36$, $\mathrm{Cov}(X, Y) = -7.2$. Find $\mathrm{Var}(- X - 2 Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $X_1, \ldots, X_{100}$ are iid with mean $30$ and SD $6$. Use the CLT to estimate $P(\bar X < 29.1)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> For $u_t = 2u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{1\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $f(x) = x^2$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{1}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use d'Alembert's formula for $u_{tt} = 9u_{xx}$ with $u(x, 0) = e^{- x^{2}}$ and $u_t(x, 0) = 0$ to find $u(1, 1)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For $u_t = 2u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{1\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> $W$ is a subspace of $\mathbb R^{7}$ with $\dim W = 4$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the gradient of the least-squares line through the points $(3, 2)$, $(4, 0)$, $(5, 1)$, $(6, -2)$, $(7, -1)$, $(8, -3)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (-1, 4, -2, 0)$ and $\mathbf v = (-1, -3, -3, -3)$ (standard inner product). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the orthogonal projection of $\begin{pmatrix}-2 \\ 2 \\ -4\end{pmatrix}$ onto $\begin{pmatrix}0 \\ -2 \\ -2\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}1 \\ 1 \\ 2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-2 \\ -2 \\ 1\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **statistical inference**.

<span class="xp">(a)</span> A sample of $6$ has $\bar x = 18.16$ and $s = 1.88$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How large a sample is needed so that a $95\%$ confidence interval for $\mu$ has half-width at most $1$, when $\sigma = 18$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the maximum likelihood estimate of the normal mean $\mu$ from the data 4.1, 2.5, 4.7, 4.3, 1.2, 3.4. (3 s.f.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A die-like experiment with $5$ equally likely outcomes gives observed counts 29, 38, 33, 37, 13. Find the $\chi^2$ test statistic (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
