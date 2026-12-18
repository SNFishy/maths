---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-14"
marks: 81
type: "paper"
markscheme: "Y3-14 Mark Scheme"
chapters: [56, 57, 58, 59, 60, 61, 62]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-14 · University mathematics, third year
> **University Year 3 examination · Paper 14**
> Time allowed: **2 hours** · Total: **81 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[Y3-14 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "code": "Y3-14", "mins": 120, "qs": [[1, 6], [2, 7], [3, 8], [4, 8], [5, 10], [6, 11], [7, 13], [8, 13], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-14", "paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "marks": 81, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-14", "where": "paper", "marks": 81, "ms": "06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md", "code": "Y3-14", "marks": 81})
```

<span class="xq">1</span> This question is about **measure and integration**.

<span class="xp">(a)</span> After $4$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the Lebesgue measure of $[-7, -4] \cup (-2, -1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **likelihood theory**.

<span class="xp">(a)</span> Find the Fisher information $I_n$ in a sample of $n = 50$ from Bernoulli($p$) at $p = \frac{1}{5}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Geometric data (number of trials to first success, parameter $p$): 4, 4, 6, 1, 1, 3. Find the MLE $\hat p$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $n = 10$ Poisson observations have $\sum x_i = 33$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **linear models**.

<span class="xp">(a)</span> For a full-rank design matrix $X$ ($n = 19$, $3$ columns), find $\mathrm{tr}(H)$ where $H = X(X^TX)^{-1}X^T$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & 2\\1 & 4\\1 & 5\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}-4\\5\\4\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A regression has total sum of squares $65$ and residual sum of squares $59$. Find $R^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **markov chains and stochastic processes**.

<span class="xp">(a)</span> A gambler starts with £$2$ and bets £1 at a time, winning each bet with probability $\frac{2}{5}$. Find the probability of reaching £$5$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For the irreducible chain with $P = \left(\begin{matrix}\frac{3}{10} & \frac{7}{10}\\\frac{2}{5} & \frac{3}{5}\end{matrix}\right)$, find the mean return time to state $1$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Events occur as a Poisson process of rate $2$ per hour. Find the probability that the first event happens after time $3$ hours (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **galois theory**.

<span class="xp">(a)</span> Does Eisenstein's criterion at $p = 3$ apply directly to $x^{4} - 9 x^{3} + 3 x^{2} + 3 x - 6$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the order of the Galois group of the splitting field of $x^3 - 2$ over $\mathbb Q$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $[\mathbb Q(\zeta_{15}) : \mathbb Q]$, where $\zeta_{15}$ is a primitive 15th root of unity. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the minimal polynomial of $\sqrt{2} + 2$ over $\mathbb Q$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **metric spaces and topology**.

<span class="xp">(a)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = 3 x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $T(x) = \frac{x}{5} - 5$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $d_1(\mathbf p, \mathbf q)$ (the taxicab metric) for $\mathbf p = (-3, -3, 0)$ and $\mathbf q = (0, 2, 3)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The interior of $S = [0, 5)$ is an open interval $(p, q)$. Find $p + q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> The interior of $S = (5, 6]$ is an open interval $(p, q)$. Find $p + q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **markov chains and stochastic processes**.

<span class="xp">(a)</span> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{1}{2} & \frac{1}{2}\\\frac{7}{10} & \frac{3}{10}\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A gambler starts with £$8$ and bets £1 at a time, winning each bet with probability $\frac{2}{5}$. Find the probability of reaching £$10$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Events occur as a Poisson process of rate $2$ per hour. Find $P(N(1) = 3)$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For $P = \left(\begin{matrix}\frac{9}{10} & \frac{1}{10}\\\frac{9}{10} & \frac{1}{10}\end{matrix}\right)$, find $P(X_{3} = 2 \mid X_0 = 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{1}{5}$, to absorbing state 2 with probability $\frac{2}{5}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **bayesian statistics**.

<span class="xp">(a)</span> Prior $p \sim \mathrm{Beta}(4, 1)$. You observe $5$ successes in $18$ trials. The posterior is $\mathrm{Beta}(\alpha, \beta)$. Find $(\alpha, \beta)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Data: $6$ successes in $11$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{2}{3}$ against $H_0: p = \frac{1}{3}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\mu \sim N(7, 4)$; data: $n = 4$ observations from $N(\mu, 16)$ with $\bar x = 12$. Find the posterior variance of $\mu$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A condition has prevalence $\frac{1}{1000}$. A test has sensitivity $\frac{9}{10}$ and specificity $\frac{99}{100}$. Find $P(\text{condition} \mid +)$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Prior $\lambda \sim \mathrm{Gamma}(4, 2)$ (shape, rate). Poisson data: $n = 9$, $\sum x_i = 4$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why the ancient problem of trisecting a $60°$ angle with ruler and compass is impossible. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
