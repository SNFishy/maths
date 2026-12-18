---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-06"
marks: 80
type: "paper"
markscheme: "Y2-06 Mark Scheme"
chapters: [47, 48, 49, 50, 51, 52, 53, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-06 · University mathematics, second year
> **University Year 2 examination · Paper 6**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "code": "Y2-06", "mins": 120, "qs": [[1, 7], [2, 8], [3, 9], [4, 9], [5, 10], [6, 11], [7, 11], [8, 11], [9, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-06", "paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-06", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md", "code": "Y2-06", "marks": 80})
```

<span class="xq">1</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> One Jacobi iteration from $(0, 0)$ for $4x  + y = 3$, $-2x + 8y = -8$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = - x^{2} + y$, $y(0) = 1$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many bisection steps guarantee an interval of width at most $0.01$ starting from $[0, 2]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (-4, 1, -4, -4)$ and $\mathbf v = (2, -3, 3, -4)$ (standard inner product). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the gradient of the least-squares line through the points $(0, 2)$, $(1, 1)$, $(3, 5)$, $(4, 4)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-2 \\ 0 \\ 0\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}0 \\ 0 \\ -3\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> $f(x, y) = x^{2} + 4 x + 2 y^{2} + 4$ has one stationary point, at $(-2, 0)$. Is it a minimum, maximum or saddle point? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Spherical coordinates $x = r\sin\phi\cos\theta$, $y = r\sin\phi\sin\theta$, $z = r\cos\phi$. The Jacobian is $r^2\sin\phi$. Use it to find the volume of a ball of radius 2. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the directional derivative of $f = x^{2} + 3 x y - y^{2}$ at $(-3, 3)$ in the direction of $\begin{pmatrix}4 \\ 3\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> $\mathrm{Var}(X) = 25$, $\mathrm{Var}(Y) = 1$, $\mathrm{Cov}(X, Y) = -1.5$. Find $\mathrm{Var}(2 X + 2 Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $X \sim N(43, 9)$ and $Y \sim N(49, 49)$ are independent. Find $P(X + Y < 101)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 4\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $X$ has MGF $M(t) = e^{2 e^{t} - 2}$. Find $E(X^2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **statistical inference**.

<span class="xp">(a)</span> An estimator has bias $0$ and variance $1$. Find its mean squared error. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the maximum likelihood estimate of the Bernoulli parameter $p$ from the data 1, 0, 0, 1, 0, 0, 1. (3 s.f.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A sample of $15$ has $\bar x = 17.57$ and $s = 6.45$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A die-like experiment with $6$ equally likely outcomes gives observed counts 18, 8, 21, 6, 11, 14. Find the $\chi^2$ test statistic (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **vector calculus**.

<span class="xp">(a)</span> Find $\nabla^2 f$ for $f = x^{3} - 3 x y^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $\nabla\times\mathbf F$ at $(2, 0, 1)$ for $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Evaluate $\displaystyle\oint_C - 3 y\,dx + 3 x\,dy$ anticlockwise round the circle $x^2 + y^2 = 4$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $\mathbf F = (- 6 x y + z, - 3 x^{2} - 3 z^{2}, x - 6 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{5}$ and $x \equiv 2 \pmod{11}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Solve $3x \equiv 3 \pmod{11}$, giving $x$ with $0 \le x < 11$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What is the order of the (cyclic) multiplicative group of $\mathbb F_{9}$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many non-zero zero divisors does $\mathbb Z_{35}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find the monic gcd of $x^{3} - x^{2} - 4 x + 4$ and $x^{3} - 3 x^{2} - 6 x + 8$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Evaluate $\displaystyle\oint_{|z| = 1.5} \frac{dz}{(z - 1)(z - 4)}$ (anticlockwise). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the principal value of $i^i$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the coefficient of $z^{-1}$ in the Laurent series of $\frac{\sin{\left(z \right)}}{z^{2}}$ about $z = 0$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the residue of $f(z) = \frac{1}{\left(z - 4\right) \left(z - 2\right)}$ at $z = 2$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why the least squares solution of an inconsistent system $A\mathbf x = \mathbf b$ satisfies $A^TA\hat{\mathbf x} = A^T\mathbf b$, in terms of projection. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
