---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-11"
marks: 80
type: "paper"
markscheme: "Y2-11 Mark Scheme"
chapters: [47, 48, 49, 50, 51, 52, 54, 55]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-11 · University mathematics, second year
> **University Year 2 examination · Paper 11**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y2-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "code": "Y2-11", "mins": 120, "qs": [[1, 7], [2, 7], [3, 8], [4, 9], [5, 9], [6, 12], [7, 12], [8, 12], [9, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-11", "paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-11", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md", "code": "Y2-11", "marks": 80})
```

<span class="xq">1</span> This question is about **fourier series and pdes**.

<span class="xp">(a)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^4}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $f(x) = x^2$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{4}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **joint distributions and limit theorems**.

<span class="xp">(a)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 2\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $X \sim N(39, 49)$ and $Y \sim N(40, 64)$ are independent. Find $P(X + Y < 71)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $X_1, \ldots, X_{49}$ are iid with mean $54$ and SD $7$. Use the CLT to estimate $P(\bar X < 52)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **numerical analysis**.

<span class="xp">(a)</span> Find the value at $x = -2$ of the quadratic interpolating $(0, 6)$, $(3, 8)$, $(4, 7)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One Jacobi iteration from $(0, 0)$ for $4x  + y = -10$, $-2x + 6y = -7$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use one step of Heun's method (RK2) with $h = 0.1$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **rings and fields**.

<span class="xp">(a)</span> Solve $11x \equiv 12 \pmod{15}$, giving $x$ with $0 \le x < 15$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the smallest non-negative $x$ with $x \equiv 3 \pmod{5}$ and $x \equiv 4 \pmod{11}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Is $x^{2} + 4 x + 4$ irreducible over $\mathbb F_{5}$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many units does $\mathbb Z_{35}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **complex analysis**.

<span class="xp">(a)</span> Evaluate $\displaystyle\oint_{|z| = 3.5} \frac{dz}{(z - 3)(z - 6)}$ (anticlockwise). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $u(x, y) = x^{2} - x - y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write $e^{2 + i\pi}$ in the form $a + bi$ (exact). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **vector calculus**.

<span class="xp">(a)</span> Find $\nabla^2 f$ for $f = x^{2} y + y^{3}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $\mathbf F = (- 4 x y - 3 z, - 2 x^{2} - 3 z^{2}, - 3 x - 6 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (x^{2} y, 3 y z, x z^{2})$ through the surface of the cube $[0, 2]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find $\nabla\times\mathbf F$ at $(1, -1, 0)$ for $\mathbf F = (x y, y z, x z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **multivariable calculus**.

<span class="xp">(a)</span> Spherical coordinates $x = r\sin\phi\cos\theta$, $y = r\sin\phi\sin\theta$, $z = r\cos\phi$. The Jacobian is $r^2\sin\phi$. Use it to find the volume of a ball of radius 2. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the directional derivative of $f = x^{2} - 2 x y + 3 y^{2}$ at $(-1, 1)$ in the direction of $\begin{pmatrix}1 \\ 1\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Evaluate $\displaystyle\iint_D e^{- x^{2} - y^{2}}\,dA$ where $D$ is the disc $x^2 + y^2 \le 16$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find $\dfrac{\partial f}{\partial y}$ for $f(x, y) = x^{2} - 2 x y - 4 y^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **inner product spaces**.

<span class="xp">(a)</span> Find the gradient of the least-squares line through the points $(4, 11)$, $(5, 12)$, $(6, 16)$, $(7, 17)$, $(8, 20)$, $(9, 22)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the orthogonal projection of $\begin{pmatrix}-4 \\ 1 \\ 0\end{pmatrix}$ onto $\begin{pmatrix}3 \\ 2 \\ -1\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (1, -1, 4, -3)$ and $\mathbf v = (0, 2, -2, -1)$ (standard inner product). <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $W$ is a subspace of $\mathbb R^{5}$ with $\dim W = 2$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-1 \\ 1 \\ -2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}0 \\ 2 \\ -1\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain what the Fourier series of the square wave converges to at $x = 0$, and describe the Gibbs phenomenon. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
