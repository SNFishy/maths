---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-13"
marks: 80
type: "paper"
markscheme: "Y3-13 Mark Scheme"
chapters: [56, 57, 58, 59, 60, 61, 62]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-13 · University mathematics, third year
> **University Year 3 examination · Paper 13**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y3-13 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "code": "Y3-13", "mins": 120, "qs": [[1, 2], [2, 6], [3, 6], [4, 7], [5, 10], [6, 11], [7, 11], [8, 11], [9, 12], [10, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-13", "paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-13", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md", "code": "Y3-13", "marks": 80})
```

<span class="xq">1</span> This question is about **bayesian statistics**.

<span class="xp">(a)</span> Prior $\mu \sim N(12, 1)$; data: $n = 10$ observations from $N(\mu, 25)$ with $\bar x = 9$. Find the posterior variance of $\mu$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **linear models**.

<span class="xp">(a)</span> For a full-rank design matrix $X$ ($n = 54$, $5$ columns), find $\mathrm{tr}(H)$ where $H = X(X^TX)^{-1}X^T$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In simple linear regression, $\hat\beta_1 = 2.37$, $s = 0.55$ and $S_{xx} = 113$. Find the standard error of $\hat\beta_1$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A regression has total sum of squares $251$ and residual sum of squares $127$. Find $R^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **likelihood theory**.

<span class="xp">(a)</span> Find the Fisher information $I_n$ in a sample of $n = 100$ from Exponential($\lambda$) at $\lambda = 4$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $n = 5$ Poisson observations have $\sum x_i = 12$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 5$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = 20$ Bernoulli trials with $p = \frac{1}{4}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **metric spaces and topology**.

<span class="xp">(a)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = 4 x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The interior of $S = (-6, -3) \cup \{-1\}$ is an open interval $(p, q)$. Find $p + q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $d_2(\mathbf p, \mathbf q)$ (the Euclidean metric) for $\mathbf p = (4, 4)$ and $\mathbf q = (-5, -5)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **markov chains and stochastic processes**.

<span class="xp">(a)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{2}{5}$, to absorbing state 2 with probability $\frac{1}{2}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Events occur as a Poisson process of rate $0.5$ per hour. Find the probability that the first event happens after time $1$ hours (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{1}{10} & \frac{9}{10}\\\frac{7}{10} & \frac{3}{10}\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For $P = \left(\begin{matrix}\frac{3}{5} & \frac{2}{5}\\\frac{7}{10} & \frac{3}{10}\end{matrix}\right)$, find $P(X_{2} = 1 \mid X_0 = 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **galois theory**.

<span class="xp">(a)</span> Does Eisenstein's criterion at $p = 7$ apply directly to $x^{5} - 21 x^{4} - 14 x^{3} + 21 x^{2} + 14 x + 49$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many subfields does $\mathbb F_{3^{3}}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $[\mathbb Q(\sqrt[3]{5}) : \mathbb Q]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the order of the Galois group of the splitting field of $(x^2 - 2)(x^2 - 3)$ over $\mathbb Q$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Find $[\mathbb Q(\zeta_{6}) : \mathbb Q]$, where $\zeta_{6}$ is a primitive 6th root of unity. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **measure and integration**.

<span class="xp">(a)</span> Find $\|f\|_{2}$ on $[0, 1]$ for $f(x) = x^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 5\,\mathbf 1_{[0, 4)} + 1\,\mathbf 1_{[4, 8)}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $\displaystyle\lim_{n \to \infty} \int_0^\infty e^{-x}\cos(x/n)\,dx$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the Lebesgue measure of $[-4, 2] \cup (4, 6) \setminus \mathbb Q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> After $2$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **bayesian statistics**.

<span class="xp">(a)</span> Prior $\lambda \sim \mathrm{Gamma}(5, 2)$ (shape, rate). Poisson data: $n = 9$, $\sum x_i = 37$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Prior $p \sim \mathrm{Beta}(3, 3)$, data $10$ successes in $25$ trials. Find the posterior predictive probability that the next trial is a success. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Data: $10$ successes in $10$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{4}$ against $H_0: p = \frac{1}{2}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Prior $\mu \sim N(16, 1)$; data: $n = 10$ observations from $N(\mu, 4)$ with $\bar x = 13$. Find the posterior variance of $\mu$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **bayesian statistics**.

<span class="xp">(a)</span> Prior $\mu \sim N(19, 1)$; data: $n = 1$ observations from $N(\mu, 4)$ with $\bar x = 25$. Find the posterior mean of $\mu$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Prior $p \sim \mathrm{Beta}(4, 4)$. You observe $12$ successes in $26$ trials. Find the posterior mean of $p$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\lambda \sim \mathrm{Gamma}(2, 2)$ (shape, rate). Poisson data: $n = 9$, $\sum x_i = 40$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A condition has prevalence $\frac{1}{50}$. A test has sensitivity $\frac{19}{20}$ and specificity $\frac{19}{20}$. Find $P(\text{condition} \mid +)$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why $[0, 1]$ is compact but $(0, 1)$ is not, using open covers. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
