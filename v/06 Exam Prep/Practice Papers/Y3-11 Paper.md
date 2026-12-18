---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-11"
marks: 80
type: "paper"
markscheme: "Y3-11 Mark Scheme"
chapters: [56, 57, 58, 59, 60, 61, 62]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-11 · University mathematics, third year
> **University Year 3 examination · Paper 11**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y3-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "code": "Y3-11", "mins": 120, "qs": [[1, 7], [2, 7], [3, 7], [4, 9], [5, 10], [6, 11], [7, 11], [8, 13], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-11", "paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-11", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md", "code": "Y3-11", "marks": 80})
```

<span class="xq">1</span> This question is about **linear models**.

<span class="xp">(a)</span> A linear model with $5$ parameters (including the intercept) is fitted to $n = 41$ observations. How many residual degrees of freedom are there? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The fitted line is $\hat y = 9 + 0.5x$. Find the residual for the point $(4, 10.0)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & -3\\1 & 2\\1 & 3\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}6\\-4\\-1\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **metric spaces and topology**.

<span class="xp">(a)</span> Find $d_\infty(\mathbf p, \mathbf q)$ (the sup metric) for $\mathbf p = (-1, 1)$ and $\mathbf q = (-4, -5)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(x) = \frac{3 x}{4} + 6$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **markov chains and stochastic processes**.

<span class="xp">(a)</span> For $P = \left(\begin{matrix}\frac{3}{10} & \frac{7}{10}\\\frac{7}{10} & \frac{3}{10}\end{matrix}\right)$, find $P(X_{2} = 2 \mid X_0 = 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Events occur as a Poisson process of rate $0.5$ per hour. Find the expected time until the 5th event (hours). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{3}{10}$, to absorbing state 2 with probability $\frac{3}{10}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **bayesian statistics**.

<span class="xp">(a)</span> Data: $2$ successes in $5$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{2}$ against $H_0: p = \frac{1}{3}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Prior $\lambda \sim \mathrm{Gamma}(1, 1)$ (shape, rate). Poisson data: $n = 7$, $\sum x_i = 28$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\mu \sim N(16, 16)$; data: $n = 10$ observations from $N(\mu, 1)$ with $\bar x = 19$. Find the posterior mean of $\mu$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **linear models**.

<span class="xp">(a)</span> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & 0\\1 & 2\\1 & 5\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}-2\\-2\\-1\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The fitted line is $\hat y = 1 - x$. Find the fitted value at $x = 2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A regression has total sum of squares $402$ and residual sum of squares $397$. Find $R^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In simple linear regression, $\hat\beta_1 = 0.37$, $s = 1.17$ and $S_{xx} = 202$. Find the $t$-statistic for $H_0: \beta_1 = 0$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **measure and integration**.

<span class="xp">(a)</span> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 0\,\mathbf 1_{[0, 1)} + 4\,\mathbf 1_{[1, 8)}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{3}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the Lebesgue measure of $[-7, -5] \cup (-3, -1) \setminus \mathbb Q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> After $3$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find $\displaystyle\lim_{n \to \infty} \int_0^1 \frac{n x}{1 + n x}\,dx$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **galois theory**.

<span class="xp">(a)</span> Find $[\mathbb Q(\sqrt{5}, \sqrt{20}) : \mathbb Q]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Does Eisenstein's criterion at $p = 2$ apply directly to $x^{4} - 2 x^{3} - 6 x^{2} - 4 x + 6$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $[\mathbb Q(\zeta_{15}) : \mathbb Q]$, where $\zeta_{15}$ is a primitive 15th root of unity. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the minimal polynomial of $\sqrt{3} + 2$ over $\mathbb Q$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many subfields does $\mathbb F_{2^{8}}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **likelihood theory**.

<span class="xp">(a)</span> $n = 20$ Poisson observations have $\sum x_i = 109$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $n = 30$ Poisson observations have $\bar x = 2.6$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 4$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Fisher information $I_n$ in a sample of $n = 20$ from Bernoulli($p$) at $p = \frac{1}{10}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = 20$ Bernoulli trials with $p = \frac{3}{10}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> In $n = 200$ trials there are $89$ successes. Find an approximate $95\%$ Wald interval for $p$ (3 s.f.). Type lower, upper. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> A website's visitors move between pages as a Markov chain with stationary distribution $\boldsymbol\pi$. Interpret $\pi_i$ in two ways, and explain why irreducibility and aperiodicity matter. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
